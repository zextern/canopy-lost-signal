# Canopy — Lost Signal

![Flight 612 over the jungle](Play/graphics/feature.jpg)

A single-player Three.js adventure about finding a missing pilot and signaling for rescue. Follow the flight recorder, build a shelter, ride the ranger trail and solve field puzzles across six story chapters.

## Play in a browser

Open [index.html](index.html) in a modern browser with WebGL enabled. The browser version loads Three.js 0.160.0 from a CDN. For a local HTTP preview, run the following command from the project folder and open [the game](http://127.0.0.1:8000/index.html).

```sh
python -m http.server 8000 --bind 127.0.0.1
```

| Action | Keyboard and mouse | Touch |
| --- | --- | --- |
| Move | WASD, Shift to run | Drag on the left, farther to run |
| Look | Drag or click for mouse look | Swipe on the right |
| Interact | E | Use or Ride |
| Find and gather | B, then F | Find, then Gather |
| Pack, crafting, journal, map | I, C, J, M | Menu icons and Craft |
| Bike | W to pedal, A/D to steer, S to brake | Hold Pedal and slide the left thumb |
| Pause | P | Pause button |

The journal offers a practice ride. Progress saves locally during play, when pausing and at checkpoints. Use **Pause → Export save** before clearing storage, switching devices or replacing a sideloaded installation.

![Bicycle crossing a wooden bridge](Play/graphics/02-bike.jpg)

## Build for Android

The Windows build scripts need Python 3.12, JDK 17, Android SDK Platform 36 and Build Tools 36.1.0. Set `JAVA_HOME` and `ANDROID_HOME` to your local installations. The Android app loads the game and [its bundled Three.js library](android/vendor/THREE-LICENSE.txt) offline.

```powershell
python android/build.py
```

This creates a local development keystore and `Canopy-Lost-Signal.apk`. Build the APK first, since the bundle verification step uses its development key for the test APK.

### Google Play bundle

1. Place [bundletool 1.18.1](https://github.com/google/bundletool/releases/tag/1.18.1) in `android/build/bundletool.jar`.
2. For this project, restore the original upload keystore and password file from the separate private backup to `android/private/`. Keep signing credentials outside version control.
3. For an update, increment the version code and set the release version in [AndroidManifest.xml](android/AndroidManifest.xml). Run `python android/play.py`. The script validates the signed bundle and creates the AAB in `Play/`.

The [closed-testing guide](Play/Closed-testing.md) and [listing materials](Play/) describe version 0.1.1. The publishing assistant's bundle link requires that local build. Generated packages, signing keys and individual tester details are excluded from this repository.
