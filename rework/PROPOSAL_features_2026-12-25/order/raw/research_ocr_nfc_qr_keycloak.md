# Raw: web research for points 5, 6 and 9 (subagent report, read 2026-12-24)

"Not confirmed" means no primary page states it. Nothing here was re-read by the design session; where a decision
rests on a line, DESIGN.md says what the building batch must measure or prove.

## 1. ML Kit text recognition v2 (Android)
- Bundled `com.google.mlkit:text-recognition:16.0.1`; unbundled `com.google.android.gms:play-services-mlkit-text-recognition:19.0.2`. https://developers.google.com/ml-kit/vision/text-recognition/v2/android
- Size: bundled "About 4 MB size increase per script per architecture"; unbundled about 260 KB, "Model is dynamically downloaded via Google Play Services."
- API 23 or above.
- Bundled models work offline after install. https://developers.google.com/ml-kit/tips/installation-paths
- Without Play services on the device: not confirmed. The bundled artifact's POM depends on `play-services-base:18.5.0`, `play-services-basement:18.4.0`, `play-services-mlkit-text-recognition:19.0.1`.
- German and English are in the Latin script table. Result: blocks, lines, elements, symbols with boxes, rotation, confidence.

## 2. ML Kit licence and terms
- Not open source: "ML Kit Terms of Service" (https://developers.google.com/ml-kit/terms, last modified 2025-05-14).
- "processing of the input data … fully happens on-device"; "ML Kit does not send that data and the resultant outputs to Google servers".
- Telemetry: "The ML Kit APIs also send metrics about the performance and utilization of the APIs in your app to Google." Collected (https://developers.google.com/ml-kit/android-data-disclosure): device information, app package name and versions, per-installation identifiers, latency, API configuration, event type, error codes.
- No documented opt-out (https://github.com/googlesamples/mlkit/issues/1083, 2026-11-05, unanswered).
- "You are responsible for informing users of your app about Google's processing of ML Kit metrics data".
- No fee mentioned.

## 3. Tesseract on Android
- `cz.adaptech.tesseract4android:tesseract4android:4.9.0` (also `-openmp`), Apache-2.0, bundles Tesseract 5.5.1 and Leptonica 1.85.0, minSdk 21. https://github.com/adaptech-cz/Tesseract4Android. Last release 2025-06-11. 4.8.0 added 16 KB page sizes.
- Tesseract Apache-2.0; Leptonica BSD 2-clause.
- tessdata_fast: `deu.traineddata` 1,525,436 bytes, `eng.traineddata` 4,113,088 bytes. tessdata_best: `deu` 8,628,461, `eng` 15,400,601.
- The app ships the traineddata itself in a `tessdata` folder under an app-private directory.
- No Google services mentioned. Native library size per ABI: not confirmed.

## 4. Other on-device OCR
- PaddleOCR Apache-2.0, 3.7.0 (2026-06-11). Mobile models: detection 4.7 MB; Latin recognition 14 MB; English 7.5 MB. Android path for PP-OCRv5: not confirmed (old C++ demo only).
- RapidOCR Android repo: last changelog 2023-02-16.
- ONNX Runtime MIT, `com.microsoft.onnxruntime:onnxruntime-android`. This route means writing detection, cropping, recognition and decoding by hand.

## 5. Barcode scanning
- ML Kit bundled `barcode-scanning:17.3.0` about 2.4 MB; POM depends on Play-services libraries.
- Google code scanner `play-services-code-scanner:16.1.0`: lives entirely in Play services.
- ZXing core Apache-2.0, maintenance mode, 3.6.0 (2026-12-19), jar 630,132 bytes.
- zxing-cpp Apache-2.0, v3.2.2 (2026-12-10); Android wrapper `io.github.zxing-cpp:android:3.2.2`, AAR 1,949,827 bytes in total; reads QR, EAN-13, Data Matrix; `barcodeReader.read(imageProxy)` on a CameraX `ImageProxy`. minSdk not stated.
- `com.journeyapps:zxing-android-embedded:4.3.0`: last release 2021.

## 6. CameraX
- Stable 1.7.0 (2026-11-18).
- "Multiple calls to takePicture will take pictures sequentially starting after the previous picture is captured." The use case stays bound. https://developer.android.com/reference/androidx/camera/core/ImageCapture
- `MlKitAnalyzer` (`camera-mlkit-vision`) ties the analyzer to ML Kit.
- Emulator: `-camera-back imagefile:filename` uses an image file for the camera output; virtual scene images: "import custom images such as QR codes". https://developer.android.com/studio/run/emulator-commandline, https://developer.android.com/studio/run/emulator-use-camera
- Fakes: `FakeImageProxy` into the analyzer; `camera-testing` only as 1.8.0-alpha01. "Tests on emulators often default to 640x480."

## 7. Android NFC (https://developer.android.com/develop/connectivity/nfc/nfc)
- Dispatch order `ACTION_NDEF_DISCOVERED`, `ACTION_TECH_DISCOVERED`, `ACTION_TAG_DISCOVERED`. A first record of `RTD_URI` is matched by scheme, host and pathPrefix.
- "Starting in Android 16, scanning NFC tags that store web links (http:// or https://) triggers the `ACTION_VIEW` intent instead of the `ACTION_NDEF_DISCOVERED` intent. Beginning with Android 17, scanning such a tag surfaces an "open link" notification, requiring explicit user interaction". "Use Android app links to open your app for the URL."
- Android 17: an app targeting above `BAKLAVA` must protect the activity with `android.permission.DISPATCH_NFC_MESSAGE`; "the system won't dispatch NFC intents to applications that are in a stopped state". Android 16: the user is notified on an app's first NFC intent and can block it (`NfcAdapter.isTagIntentAllowed()`).
- AAR: "If it finds an AAR, it starts the application based on the package name inside the AAR. If the application is not present on the device, Google Play is launched". Put it after the first record.
- Foreground dispatch and reader mode give the foreground activity priority. Reader mode flags include `FLAG_READER_SKIP_NDEF_CHECK`, `FLAG_READER_NO_PLATFORM_SOUNDS`.
- Write: `Ndef.writeNdefMessage()`; `NdefFormatable.format()` for an unformatted tag. `Ndef.makeReadOnly()`: "one-way process and cannot be reverted".
- `Tag.getId()`: "Most tags have a stable unique identifier (UID), but some tags will generate a random ID every time they are discovered (RID), and there are some tags with no ID at all".

## 8. NTAG213 / 215 / 216 (https://www.nxp.com/products/NTAG213_215_216)
- 144 / 504 / 888 bytes of user memory. 32-bit password protection. 7-byte UID. Data retention 10 years, 100,000 write cycles.
- Longest URL on NTAG213: not confirmed on a primary page; arithmetic gives about 132 characters after `https://`.

## 9. Android App Links
- Needs `android:autoVerify="true"` and `https://<host>/.well-known/assetlinks.json` (package name, certificate fingerprint), served as `application/json` over HTTPS without redirects.
- **The host is static in the manifest.** A host that differs per installation cannot be a verified App Link.
- "Don't publish your app with test URLs in the manifest file that may not be accessible to the public".
- Unverified on Android 12+: "the web intent resolves to the user's default browser app instead."
- Manual: the user can associate the app with a domain (Settings, Open by default, Add link). Whether limited to manifest hosts: not stated.
- adb: `pm get-app-links`, `pm verify-app-links --re-verify`, `pm set-app-links --package PACKAGE 0 all`.
- Custom scheme: needs no verification; "can still trigger the disambiguation dialog if another app registers the same custom scheme". Whether a stock camera app opens a custom-scheme link from a QR code: not confirmed.

## 10. NFC and QR on the emulator
- "The Android Emulator doesn't include virtual hardware for the following: Bluetooth, NFC, …" https://developer.android.com/studio/run/advanced-emulator-usage
- `adb shell am start -a android.nfc.action.NDEF_DISCOVERED -d <uri>` as a stand-in: not a documented test method. On Android 16+ an https tag arrives as `ACTION_VIEW`, so that case is an ordinary VIEW deep link.
- A real tag scan needs a physical phone.
- QR: a camera image can simulate it (virtual scene images or `-camera-back imagefile:`).

## 11. QR generation
- `segno` 1.6.6, BSD, pure Python, no dependencies; SVG, PNG, EPS, PDF; Micro QR. https://pypi.org/pypi/segno/json
- `qrcode` (Python) 8.3.1, BSD-3-Clause; PNG needs pillow or pypng.
- npm `qrcode` 1.5.4 MIT (three dependencies, browser build); `qrcode-generator` 2.0.4 MIT, no dependencies.
- DENSO WAVE: level M (15 %) is the usual; Q or H where codes get dirty. "each module is made up of 4 or more dots"; print as large as possible. A minimum module size in mm for phone cameras: not confirmed.

## 12. Keycloak (current 26.8.4; docs and source at that tag)
- Create user: `UsersResource.createUser` (`POST`), needs `manage-users`; credentials in the body allowed; `PUT …/reset-password` takes a credential, `temporary` adds `UPDATE_PASSWORD`.
- Registration: "User Registration ON" shows a Register link; no mail needed. Forgot password and verify e-mail need mail.
- No invitation without e-mail. No endpoint returns an action link; `execute-actions-email` only mails it.
- Account console at `/realms/{realm}/account`. Application-initiated action: parameter `kc_action` on the OIDC login address (e.g. `UPDATE_PASSWORD`); re-authentication if the last active sign-in is older than five minutes.
- Disable: `TokenManager.validateToken` refuses a disabled user at refresh. `POST …/users/{id}/logout` removes all sessions.
- `prompt=create` opens the registration form directly (26.1+).

## 13. Printed plant labels, EU plant passport
- Commission Implementing Regulation (EU) 2017/2313: the words "Plant Passport", the botanical name, the two-letter country code, the operator's registration number, where applicable the traceability code and the country of origin; "Where applicable, the unique barcode, QR-code, hologram, chip or other data carrier, supplementing the traceability code." No content format is given.
- The letters A to D on the passport: seen in a search snippet only ('A' botanical name, 'B' country code and registration number).
- EAN-13 on pot labels: no plant-label standard confirmed.

## Bottom line of the report (no Google Play services, nothing leaves the phone)
1. OCR: Tesseract4Android 4.9.0, with `deu` + `eng` of tessdata_fast (about 5.6 MB). Native size per ABI to be measured in the build.
2. ML Kit bundled does not meet the bar: proprietary, usage metrics to Google with no opt-out, Play-services client libraries.
3. Fallback if Tesseract disappoints on labels: PaddleOCR mobile models on ONNX Runtime, pipeline by hand.
4. Barcode: `io.github.zxing-cpp:android:3.2.2`; alternative ZXing core 3.6.0 (pure Java).
