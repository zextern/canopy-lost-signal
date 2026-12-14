"""Package a signed Android App Bundle for closed testing. No upload is performed."""
from pathlib import Path
import hashlib
import os
import secrets
import shutil
import subprocess
import sys
import tempfile
import zipfile
import xml.etree.ElementTree as ET
from build import ROOT, JDK, TOOLS, KEY, compile_game, java_tool, run

OUT = ROOT.parent / "Play"
BUILD = ROOT / "build"
BT = BUILD / "bundletool.jar"
PRIVATE = ROOT / "private"
STORE = PRIVATE / "canopy-upload.p12"
PASS = PRIVATE / "upload-password.txt"
ALIAS = "canopy-upload"
MANIFEST = ET.parse(ROOT / "AndroidManifest.xml").getroot()
VERSION = MANIFEST.attrib["{http://schemas.android.com/apk/res/android}versionName"]
FILE = OUT / ("Canopy-" + VERSION + ".aab")


def bundletool(*args):
    run(JDK / "bin/java.exe", "-jar", BT, *args)


def upload_identity(create):
    if not STORE.exists() and create and not PASS.exists():
        PRIVATE.mkdir(exist_ok=True)
        # Limit access to the current account. Never copy these files to Play.
        account = subprocess.check_output(["whoami"], text=True).strip()
        run("icacls.exe", PRIVATE, "/inheritance:r", "/grant:r", account + ":(OI)(CI)F")
        with PASS.open("x", encoding="ascii") as password:
            password.write(secrets.token_urlsafe(36))
        run(JDK / "bin/keytool.exe", "-genkeypair", "-alias", ALIAS,
            "-keystore", STORE, "-storetype", "PKCS12", "-storepass:file", PASS,
            "-keyalg", "RSA", "-keysize", "3072", "-validity", "12000",
            "-dname", "CN=Canopy Upload,O=Canopy")
    if not STORE.is_file() or not PASS.is_file():
        raise SystemExit("Restore both upload files in android/private. Use --first-upload only for a brand new app.")
    run(JDK / "bin/keytool.exe", "-exportcert", "-rfc", "-alias", ALIAS,
        "-keystore", STORE, "-storepass:file", PASS, "-file", OUT / "upload-certificate.pem")


def package(tmp):
    compile_game(tmp, proto=True)
    module = tmp / "base.zip"
    with zipfile.ZipFile(tmp / "app.apk") as data, zipfile.ZipFile(module, "w", zipfile.ZIP_DEFLATED) as base:
        for name in data.namelist():
            target = "manifest/AndroidManifest.xml" if name == "AndroidManifest.xml" else name
            base.writestr(target, data.read(name))
        base.write(tmp / "classes.dex", "dex/classes.dex")
    bundletool("build-bundle", "--modules=" + str(module), "--output=" + str(tmp / "unsigned.aab"))
    signed = tmp / "signed.aab"
    run(JDK / "bin/jarsigner.exe", "-keystore", STORE, "-storepass:file", PASS,
        "-digestalg", "SHA-256", "-sigalg", "SHA256withRSA", "-signedjar", signed, tmp / "unsigned.aab", ALIAS)
    run(JDK / "bin/jarsigner.exe", "-verify", "-strict", "-keystore", STORE,
        "-storepass:file", PASS, signed, ALIAS)
    bundletool("validate", "--bundle=" + str(signed))
    with zipfile.ZipFile(signed) as src:
        assert src.testzip() is None
        page = src.read("base/assets/index.html")
        assert b"gamePrivacy" in page and b"localStorage.setItem" in page
        assert "base/assets/THREE-LICENSE.txt" in src.namelist()
        assert not any(n.endswith((".so", ".p12", ".jks")) or "password" in n for n in src.namelist())
    # Test the installable split generation using a disposable local APK identity.
    test_set = tmp / "check.apks"
    bundletool("build-apks", "--bundle=" + str(signed), "--output=" + str(test_set), "--mode=universal",
               "--ks=" + str(KEY), "--ks-pass=pass:android", "--ks-key-alias=canopy", "--key-pass=pass:android")
    with zipfile.ZipFile(test_set) as apks:
        apk = Path(apks.extract("universal.apk", tmp))
    java_tool("apksigner", "verify", "--verbose", apk)
    info = subprocess.check_output([str(TOOLS / "aapt2.exe"), "dump", "badging", str(apk)], encoding="utf8")
    assert "targetSdkVersion:'36'" in info and "uses-permission:" not in info
    print(info[:650])
    shutil.copyfile(signed, FILE)
    digest = hashlib.sha256(FILE.read_bytes()).hexdigest()
    (OUT / "SHA256.txt").write_text(digest + "  " + FILE.name + "\n", encoding="ascii")
    print(FILE, FILE.stat().st_size, "bytes", digest)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    if hashlib.sha256(BT.read_bytes()).hexdigest() != "675786493983787ffa11550bdb7c0715679a44e1643f3ff980a529e9c822595c":
        raise SystemExit("Use the official bundletool-all-1.18.1.jar in android/build/bundletool.jar")
    upload_identity("--first-upload" in sys.argv)
    with tempfile.TemporaryDirectory(dir=BUILD) as folder:
        package(Path(folder))
