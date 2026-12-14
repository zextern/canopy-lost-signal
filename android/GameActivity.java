package com.canopy.lostsignal;

import android.app.Activity;
import android.content.ActivityNotFoundException;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.view.View;
import android.view.WindowManager;
import android.webkit.*;
import android.widget.Toast;
import java.io.IOException;
import java.io.OutputStream;
import java.nio.charset.StandardCharsets;

/** Fullscreen host for the bundled game. All web requests are served from the APK. */
public final class GameActivity extends Activity {
    private static final String BASE = "https://appassets.androidplatform.net/";
    private static final int READ_SAVE = 11, WRITE_SAVE = 12;
    private WebView game;
    private ValueCallback<Uri[]> importResult;
    private String pendingExport;

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        game = new WebView(this);
        game.setBackgroundColor(0xff103b32);
        setContentView(game);
        WebSettings options = game.getSettings();
        options.setJavaScriptEnabled(true);
        options.setDomStorageEnabled(true);
        options.setAllowFileAccess(false);
        options.setAllowContentAccess(false);
        options.setTextZoom(100);
        options.setSupportZoom(false);
        options.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        game.setOverScrollMode(View.OVER_SCROLL_NEVER);
        game.setOnLongClickListener(v -> true);

        game.setWebViewClient(new WebViewClient() {
            @Override public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) {
                return true;
            }
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) {
                String url = r.getUrl().toString();
                try {
                    if (url.equals(BASE+"index.html")) return asset("index.html","text/html");
                    if (url.equals(BASE+"three.module.min.js")) return asset("three.module.min.js","application/javascript");
                } catch (IOException ignored) {}
                return new WebResourceResponse("text/plain","UTF-8",404,"Not Found",null,null);
            }
        });
        game.setWebChromeClient(new WebChromeClient() {
            @Override public boolean onShowFileChooser(WebView v, ValueCallback<Uri[]> cb, FileChooserParams params) {
                if (importResult != null) importResult.onReceiveValue(null);
                importResult = cb;
                try {
                    startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT)
                        .addCategory(Intent.CATEGORY_OPENABLE).setType("application/json"), READ_SAVE);
                } catch (ActivityNotFoundException e) {
                    importResult = null;
                    cb.onReceiveValue(null);
                    notifyPlayer("File picker unavailable");
                }
                return true;
            }
        });
        game.addJavascriptInterface(new SavePicker(), "CanopyFiles");
        game.loadUrl(BASE+"index.html");
    }

    private WebResourceResponse asset(String name, String mime) throws IOException {
        return new WebResourceResponse(mime,"UTF-8",getAssets().open(name));
    }

    // Users choose the destination with Android's document picker. No storage permission.
    public final class SavePicker {
        @JavascriptInterface public void exportSave(String json) {
            if (json == null || json.length() > 2000000) return;
            runOnUiThread(() -> {
                if (pendingExport != null || isFinishing()) return;
                pendingExport = json;
                try {
                    startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT)
                        .addCategory(Intent.CATEGORY_OPENABLE).setType("application/json")
                        .putExtra(Intent.EXTRA_TITLE, "Canopy-save.json"), WRITE_SAVE);
                } catch (ActivityNotFoundException e) {
                    pendingExport = null;
                    notifyPlayer("File picker unavailable");
                }
            });
        }
    }

    @Override protected void onActivityResult(int code, int result, Intent data) {
        super.onActivityResult(code,result,data);
        Uri file = result == RESULT_OK && data != null ? data.getData() : null;
        if (file != null && !"content".equals(file.getScheme())) file = null;
        if (code == READ_SAVE && importResult != null) {
            importResult.onReceiveValue(file == null ? null : new Uri[]{file});
            importResult = null;
        } else if (code == WRITE_SAVE) {
            final String json = pendingExport;
            pendingExport = null;
            if (file == null || json == null) return;
            final Uri destination = file;
            new Thread(() -> {
                try (OutputStream out = getContentResolver().openOutputStream(destination,"wt")) {
                    if (out == null) throw new IOException();
                    out.write(json.getBytes(StandardCharsets.UTF_8));
                } catch (IOException | RuntimeException e) {
                    notifyPlayer("Could not export save");
                    return;
                }
                notifyPlayer("Save exported");
            }).start();
        }
    }

    private void notifyPlayer(String message) {
        runOnUiThread(() -> Toast.makeText(this,message,Toast.LENGTH_SHORT).show());
    }

    @Override public void onWindowFocusChanged(boolean focus) {
        super.onWindowFocusChanged(focus);
        if (focus) getWindow().getDecorView().setSystemUiVisibility(
            View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION |
            View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_LAYOUT_STABLE |
            View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }

    @Override public void onBackPressed() {
        game.evaluateJavascript("window.dispatchEvent(new Event('canopy-back'))",null);
    }
    @Override protected void onPause() {
        game.evaluateJavascript("window.dispatchEvent(new Event('canopy-pause'))",null);
        game.onPause();
        super.onPause();
    }
    @Override protected void onResume() {
        super.onResume();
        game.onResume();
    }
    @Override protected void onDestroy() {
        game.removeJavascriptInterface("CanopyFiles");
        game.destroy();
        super.onDestroy();
    }
}
