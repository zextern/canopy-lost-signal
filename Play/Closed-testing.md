# Canopy — Lost Signal | Closed testing

Prepared 14 December 2026 for Android phones. This is a local build and policy review. No account terms were accepted, tester lists sent, or releases submitted. Open Start.html in a browser to prepare your privacy page and copy the store fields.

## 1. Before uploading

- [ ] Verify the developer identity and any device or business verification tasks shown in [Play Console](https://play.google.com/console/). Confirm the country, developer name, support email and any account-specific information. Check the [Developer Distribution Agreement](https://play.google.com/about/developer-distribution-agreement.html) and [Developer Program Policies](https://play.google.com/about/developer-content-policy/). The publisher must have distribution rights for the game, name and listing materials, provide support and review the export and local-law declarations.
- [ ] Confirm this is the first Play upload for `com.canopy.lostsignal`. Play determines whether the identifier is available and whether you can register it. [Package registration](https://support.google.com/googleplay/android-developer/answer/16984799)
- [ ] Keep the key backup described below. If Play already has this app, check the SHA-256 fingerprint under App integrity → App signing → Upload key certificate against the public `upload-certificate.pem` in this folder. An existing app needs the matching upload identity and an unused version code higher than the previous release. Resolve any mismatch before uploading.
- [ ] Edit `privacy.html` in a text editor. Replace both bracketed fields. Review the wording against your real support and retention practices. Publish only that page at a stable, publicly readable HTTPS URL with no login, geographic block or viewer editing. Test it in a private browser window. Paste that URL under App content → Privacy policy. The AAB includes the policy under Pause → Privacy policy and directs parents to your Play support email. [User Data policy](https://support.google.com/googleplay/android-developer/answer/10144311)

## 2. Create the listing

| Play field | Suggested entry |
| --- | --- |
| Default language | English (United States), en-US |
| Name | Canopy — Lost Signal |
| Type and category | Game → Adventure |
| Price | Proposed free. Confirm your pricing plan before committing. A game already offered free cannot switch to paid under the same package. [Price rules](https://support.google.com/googleplay/android-developer/answer/6334373) |
| Tags | Choose the closest available adventure, offline and single-player tags that describe actual play. |
| Contact | Your monitored public support email. Complete the website, phone and developer details as appropriate for your account. |
| Text | Paste just the indicated sections of Listing-en-US.txt. |
| Preview assets | Use graphics/icon.png (512 × 512), graphics/feature.jpg (1024 × 500) and the four numbered 1920 × 1080 landscape JPEGs under Phone screenshots. |
| Video | Leave blank unless you have a suitable public or unlisted trailer. |
| Countries | Choose locations where you have testers, support and distribution rights. Confirm phone targeting and any additional device-specific listing prompts. |

The numbered images show the game's bundled content with mobile controls rendered in a browser. Compare with a real Play install before submission and replace any materially different image. No tablet, TV, wearable or foldable screenshots are claimed. [Store setup](https://support.google.com/googleplay/android-developer/answer/9859152) · [Asset requirements](https://support.google.com/googleplay/android-developer/answer/9866151)

## 3. App content and review

Use these as draft answers for this version. Check the live questions and all active versions before submitting.

| Declaration | Basis for the answer |
| --- | --- |
| App access | All features available without special access. Normal story progression unlocks missions. No login. See the walkthrough in Listing-en-US.txt. |
| Ads and Advertising ID | No ads, ad SDKs, advertising ID use or AD_ID permission. |
| Data safety | Proposed answer is no user data collected or shared by this app. No account creation, automatic cloud upload, analytics or tracking. Game state stays local. File import and export use the Android picker at the player's request. Review the actual destination and any other versions or SDKs before certifying. |
| Target audience | Ages 9–12 are the strongest fit based on reading, navigation, puzzles and simultaneous gestures. The initial concept also mentioned younger children. If ages 6–8 or 5 and under remain genuinely targeted, declare those groups too and test or adapt for their abilities. Do not claim toddler suitability based on the graphics alone. |
| Children and Families | Child-directed. No ads, public sharing, in-game communication, purchases, account, microphone, camera, user location or analytics. Review child-directed use of all dependencies and applicable rules in your distribution countries. Verify the manual file picker, storm sequence, survival consequences and reading demands with parents. |
| Content rating | Provide the rating contact email and choose Game. Answer the complete [IARC questionnaire](https://support.google.com/googleplay/android-developer/answer/9859655). Disclose the plane accident, storm, missing people, animal distress and loss of health with recovery wherever relevant to fear, peril or injury. No player combat, graphic gore, sexual content, gambling, drugs, paid random items, online interaction or user-generated content identified. Use the assigned rating. |
| Financial features | No financial products or services. In-game supplies are fictional and cannot be cashed out. |
| Health | No real-world health functionality, medical claims or health data. Hunger, thirst and health bars belong to the character. |
| Other declarations | No news service, government affiliation, external payments, real-money contests or account deletion flow. Complete any country-specific or new prompts according to your actual business. Review app signing and export declarations yourself. |

**Review risks.** The Android host uses WebView to run a complete local Three.js game. Google disallows apps for children that merely display a website. This build packages its own game, story, graphics and library, blocks navigation, and requests no permissions. It also provides native lifecycle handling and save file pickers. This supports the distinction from a website wrapper. Google makes the final assessment. The Three.js 0.160.0 MIT notice ships in the bundle. Reassess policy if network access, AI features, ads or analytics are added.

[Families](https://support.google.com/googleplay/android-developer/answer/9893335) · [Age groups](https://support.google.com/googleplay/android-developer/answer/9867159) · [Data safety](https://support.google.com/googleplay/android-developer/answer/10787469) · [Health declaration](https://support.google.com/googleplay/android-developer/answer/14738291) · [Financial declaration](https://support.google.com/googleplay/android-developer/answer/13849271) · [App content](https://support.google.com/googleplay/android-developer/answer/9859455)

## 4. Create the closed test

1. Under Test and release → Testing → Closed testing, create or manage a track. Suggested name is Canopy Alpha. Pick tester countries and regions.
2. Add consenting testers through a Google Group or email list. For CSV import, put one Google account email per row without a heading. Use a separate private file, away from public listing files. Prefer adult testers and parents. Supply the monitored feedback email or URL. Save the changes.
3. Create a release. For a new app, use Play App Signing and let Google generate the app signing key if appropriate. Upload **Canopy-0.1.1.aab**. The ZIP, private files, local APK and public certificate are not release uploads. Suggested release name is 0.1.1 (2) – Canopy Alpha. Paste Release-notes.txt into the language-tagged release notes field.
4. Inspect the bundle, devices, automated checks, signing status and warnings. Resolve errors. Review the release and roll it out to the closed track only. Check Publishing overview for changes awaiting review or manual publication.
5. When the track is published, copy its opt-in link into Tester-invitation.txt and supply your feedback address. Invite the selected testers. They must join with the correct account, opt in and install from Google Play. A tester in the internal track needs to opt out of it first.
6. If your personal developer account was created after 13 November 2023, plan for at least 12 testers continuously opted in for the previous 14 days when you apply for production access. That is a production-access condition, not a prerequisite for starting the closed test. Track actual participation, issues and fixes. Apply from Dashboard when eligible and answer the production questions truthfully. Google can ask for further testing.

[Closed testing setup](https://support.google.com/googleplay/android-developer/answer/9845334) · [Personal account testing rules](https://support.google.com/googleplay/android-developer/answer/14151465)

## 5. Device checks and progress

- [ ] Use a clean Play install on a low-memory phone and a recent device. Check the pre-launch report, Android System WebView version, WebGL startup, screen cutouts, gesture navigation, font scaling, battery and frame rate. Try a large display and rotation on Android 16.
- [ ] Old sideloaded APK users should export saves before uninstalling. The local APK and Play-distributed app may have different signatures. Uninstalling removes private saves. Install from Play and import the separately saved JSON. An imported portable copy can restart an unfinished puzzle.
- [ ] With airplane mode enabled, start the story, move, use the recorder, gather, craft, open the journal, complete the shelter and try the bike. Confirm that steering and Pedal work simultaneously. Check progress after a normal exit, app switching and a restart at a bike checkpoint.
- [ ] Verify export, import, invalid file handling, storage errors and New game on a disposable test save. Read the privacy policy in Pause and check the support contact from Play. Continue through the ending and check every quest for blockers.
- [ ] Use Test-log.csv to record reproducible findings, device model, version, fix and retest results. Avoid names, emails and children's personal details in that log.

The app uses one local autosave. Active play saves about every 10 seconds and important actions, checkpoint crossings and pausing also trigger saves. Abrupt termination can lose recent changes. Clearing app storage or uninstalling removes the save. There is no automatic cross-device recovery.

## 6. Verification and key backup

The bundle is version **0.1.1**, code **2**, minimum Android 8.0 (API 26), target Android 16 (API 36). It requires multitouch and WebGL support in an up-to-date Android System WebView. No native .so libraries are bundled. The AAB passed bundletool 1.18.1 validation and strict signature verification. A generated universal APK passed v2/v3 signature verification. Its manifest showed no requested permissions. Both the original APK and this AAB passed isolated JavaScript autosave and reload tests using simulated storage. Real Android installation, performance, full campaign completion, Play account status and approval remain unverified.

The private key proves who uploaded the bundle. Back up **android/private/canopy-upload.p12** and **android/private/upload-password.txt** from the original project securely. Put the password in a password manager and the key in a separate encrypted backup. Never publish either. Both are excluded from this kit. The public upload-certificate.pem can be used to compare certificates. For future uploads increment versionCode in android/AndroidManifest.xml and run `python android/play.py` from the original workspace with the same credentials. If the upload key is lost, use Play's upload key reset process.

[Target API requirements](https://support.google.com/googleplay/android-developer/answer/11926878) · [Android app signing](https://developer.android.com/studio/publish/app-signing)
