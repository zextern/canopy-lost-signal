"""Build a sideloadable offline test APK using JDK 17 and Android SDK 36."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parent
SDK = Path(os.getenv("ANDROID_HOME") or os.getenv("ANDROID_SDK_ROOT")
           or Path.home() / "AppData/Local/Android/Sdk")
TOOLS = SDK / "build-tools/36.1.0"
PLATFORM = SDK / "platforms/android-36/android.jar"
JDK = Path(os.getenv("JAVA_HOME") or next(
    (Path.home() / ".gradle/jdks").glob("*17*/jdk-17*/bin/java.exe"), Path("bin/java.exe")).parents[1])
OUT = ROOT.parent / "Canopy-Lost-Signal.apk"
KEY = ROOT / "canopy-local.p12"


def run(*args):
    print("Running", Path(args[0]).name, flush=True)
    subprocess.run([str(s) for s in args], check=True)


def java_tool(tool, *args):
    main = {"d8": "com.android.tools.r8.D8", "apksigner": "com.android.apksigner.ApkSignerTool"}
    run(JDK / "bin/java.exe", "-cp", TOOLS / "lib" / (tool + ".jar"), main[tool], *args)


def bundle(dest):
    dest.mkdir()
    for name, digest in [
        ("three.module.min.js", "3e690ac7d180b0aadf0891bea39eec643e29e2d3e75c99b18689518665f69ba6"),
        ("THREE-LICENSE.txt", "852e0e8699169bf9f6fdc6bda3e682d078dcbc738b5d33e74df594721bff271d"),
    ]:
        source = ROOT / "vendor" / name
        if hashlib.sha256(source.read_bytes()).hexdigest() != digest:
            raise ValueError("Unexpected dependency content: " + name)
        shutil.copyfile(source, dest / name)
    page = (ROOT.parent / "index.html").read_text(encoding="utf8")
    manifest = ET.parse(ROOT / "AndroidManifest.xml").getroot()
    version = manifest.get("{http://schemas.android.com/apk/res/android}versionName")
    code = manifest.get("{http://schemas.android.com/apk/res/android}versionCode")
    page = page.replace("<small>Game paused</small>",
                        f"<small>Game paused · v{version} ({code})</small>")
    start = page.index("const THREE = await import(")
    end = page.index("  .catch(error =>", start)
    page = page[:start] + "const THREE = await import('./three.module.min.js')\n" + page[end:]
    page = page.replace("Check your connection and reload.", "Reinstall the app and try again.")
    assert "https://" not in page and "http://" not in page
    (dest / "index.html").write_text(page, encoding="utf8", newline="\n")


def compile_game(tmp, proto=False):
    bundle(tmp / "assets")
    aapt = TOOLS / "aapt2.exe"
    run(aapt, "compile", "--dir", ROOT / "res", "-o", tmp / "res.zip")
    run(aapt, "link", *(["--proto-format"] if proto else []),
        "-I", PLATFORM, "--manifest", ROOT / "AndroidManifest.xml",
        "-A", tmp / "assets", "-o", tmp / "app.apk", tmp / "res.zip")
    classes = tmp / "classes"
    classes.mkdir()
    run(JDK / "bin/javac.exe", "-encoding", "UTF-8", "--release", "8", "-classpath", PLATFORM,
        "-d", classes, ROOT / "GameActivity.java")
    java_tool("d8", "--release", "--min-api", "26", "--lib", PLATFORM,
              "--output", tmp, *classes.rglob("*.class"))


def assemble(tmp):
    compile_game(tmp)
    with zipfile.ZipFile(tmp / "app.apk", "a") as apk:
        apk.write(tmp / "classes.dex", "classes.dex")
    run(TOOLS / "zipalign.exe", "-f", "4", tmp / "app.apk", tmp / "aligned.apk")
    # Keep a project-specific development key for future local updates.
    if not KEY.exists():
        run(JDK / "bin/keytool.exe", "-genkeypair", "-keystore", KEY, "-storetype", "PKCS12",
            "-storepass", "android", "-keypass", "android", "-alias", "canopy",
            "-keyalg", "RSA", "-keysize", "3072", "-validity", "10000",
            "-dname", "CN=Canopy Local Test,O=Canopy")
    apk = tmp / "signed.apk"
    java_tool("apksigner", "sign", "--ks", KEY, "--ks-pass", "pass:android",
              "--v4-signing-enabled", "false", "--out", apk, tmp / "aligned.apk")
    java_tool("apksigner", "verify", "--verbose", apk)
    run(TOOLS / "zipalign.exe", "-c", "4", apk)
    with zipfile.ZipFile(apk) as archive:
        assert archive.testzip() is None
        assert {"AndroidManifest.xml", "classes.dex", "assets/index.html",
                "assets/three.module.min.js", "assets/THREE-LICENSE.txt"} <= set(archive.namelist())
    shutil.copyfile(apk, OUT)
    print(OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    build = ROOT / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=build) as folder:
        assemble(Path(folder))
