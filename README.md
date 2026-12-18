# Kiyanagi Miko

A 3D companion for Android and Windows by Ananth. Tap Miko to wave, pat her head, or try one of her Japanese voice reactions.

[**Android 1.5 APK**](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/download/v1.5.0/Kiyangi-Miko-1.5.apk) · [Android ZIP](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/download/v1.5.0/Kiyangi-Miko-Android-1.5.zip) · [Windows x64 ZIP](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/download/v1.4.0/Miko-Voice-Windows.zip) · [All releases](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases)

<img src="phone390.png" alt="Talk controls in portrait" width="235"> <img src="seat.png" alt="Miko sitting with a lavender blanket" width="230"> <img src="stand.png" alt="Miko standing" width="230">

**This is the public download repository.** The latest stable Android version is **1.5**. Older installer labels, filenames and repository links retain their original spelling. The Windows ZIP above is the existing portable build, without the new updater.

**Support the developer:** Follow [@kiyanagi.miko on Instagram](https://www.instagram.com/kiyanagi.miko/) for new Miko posts.

## Voice preview 1.7

[**1.7 preview downloads**](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/tag/v1.7.0-voice-preview) · [Android APK](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/download/v1.7.0-voice-preview/Kiyanagi-Miko-1.7-Preview.apk) · [Android ZIP](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/download/v1.7.0-voice-preview/Kiyanagi-Miko-Android-1.7-Preview.zip) · [Windows x64 ZIP](https://github.com/AnanthKrishnaJ/Kiyangi-Miko/releases/download/v1.7.0-voice-preview/Kiyanagi-Miko-Windows-1.7-Preview.zip)

[Listen to 108 new Japanese replies](VOICES.md) with English captions. Miko now has 159 prerecorded clips. Choose **Talk → More replies** on Android or **Voice topics** in the Windows right-click menu. Try each topic six times. The Android overlay also cycles through eight lines per supported app for Discord, Instagram, YouTube and X.

The preview installs separately from stable and shares the Motion preview package. Automatic updates are disabled for this preview.

## Android 1.5

**Talk** has six conversations and three different replies per topic. Try **Miss me?**, **You’re cute**, **Tea time**, **Study with me**, **Let’s play** and **I’m tired**. Try three quick taps for a pout, hold still for a shy response, or pat Miko’s head for one of four reactions. This version includes 51 prerecorded clips in Japanese.

[Listen to five of the new replies](Miko-Tsundere.mp3) · VOICEVOX:四国めたん

On 1.4, open **Controls → Updates → Check now**. Phone layout changes separate dialogue from the controls, reserve space for Android system bars, and let the name editor scroll when the keyboard is open.

### Getting started

Install the APK on Android 8 or newer with WebGL 2 and an up-to-date Android System WebView. If you use the ZIP, extract it first. Existing users can install over the previous signed build.

- Tap **Sit** or **Stand** to change pose. Try the mood buttons, a head pat or a close-up.
- Choose **Float over apps** and grant overlay access to move Miko above other apps. Drag to place her. **Size** cycles through three sizes. Your size and manual placement are saved. Tap **−** to minimize, then tap the portrait to restore. Opening the main app ends floating mode.
- **Pin** places Miko on the top edge of a compatible split-screen or freeform window. First choose **Controls → Window docking** to review the optional Android Accessibility permission. Miko checks window rectangles while pinned. She does not read screen text, take screenshots or interact with other apps. If there is no room above a window or docking is unavailable, she sits in the lower corner. Dragging unpins her. Some apps hide overlays.
- **My name** supports a typed name, phonetic spelling or a short recording. The recording plays in your own voice. Typed names use a local English phone voice, with a dedicated Metan greeting for Ananth. Use **Delete clip** to remove a saved recording.

## Updates and privacy

- By default, Android schedules a daily update check on unmetered networks. Android may defer it. Only stable GitHub releases are checked. **Controls → Updates** lets you turn this off or check immediately using the current connection.
- A newer APK is downloaded to private storage. Miko checks its release SHA-256, package ID, version code and signing certificate. Open Miko to review the update. Android asks for permission and confirmation before installation. The first update from 1.3 requires a manual download.
- GitHub receives normal release requests including the network address. Miko does not upload names, voice recordings or app activity. Offline interactions work without a network connection.
- **App reactions** optionally use Usage access while floating to react to Discord, Instagram, YouTube and X. The permission covers all apps. Miko keeps no activity log.
- **Enable microphone** optionally listens for “Milo bye” or “Miko bye” while floating, including when minimized. Audio is processed locally and discarded. Microphone use can affect battery life or calls. Recording your name is a separate feature.
- You can skip all optional permissions and use Miko in the main screen.

## Windows

Extract the entire ZIP, then start Miko.exe. Drag to move, scroll to resize, click to wave and right-click for actions or Quit. This is the earlier Windows release with 12 clips. Window docking, the new seated pose and automatic update downloads are Android features.

## Preview and release updates

Android 1.6 is still a separate test build. It does not replace the Android 1.5 installation and is not part of the automatic update feed. Source changes are not app updates. Android begins offering a new version only when a compatible signed stable release is published. The Windows updater is not included in the currently downloadable Windows ZIP.

## Credits and verification

- Model by Ananth. The app uses the original Kiyanagi Miko VRM. The model is included for in-app use. No separate redistribution license is granted for extracted assets.
- **VOICEVOX:四国めたん** — Shikoku Metan, ツンツン, style 6.
- Three.js, @pixiv/three-vrm, Vosk, JNA and Electron. See the notices included with each build.
- [SHA-256 checksums](checksums.txt). Android signing certificate SHA-256 is `e8f308d95ef37f38c7c87bdb9ff12c4237bb3a1a1ccacd71843d9285034a31e4`.
- The renderer was tested in Chromium. The native Android and Windows features still need real-device testing.
