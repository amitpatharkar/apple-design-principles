# Privacy

Source: Apple Human Interface Guidelines (paraphrased).

- App Store product page shows your privacy details (managed in App Store Connect) — people read them before downloading.
- Ask only for data you need, as narrowly as possible; be transparent about collection/use; respect Hide My Email, Mail Privacy Protection, tracking obligations; process on device where possible (Neural Engine, Create ML); use system protections (e.g., CloudKit encryption for more data types from iOS 15).
- Needs permission: personal data (location, health, financial, contacts, identifying info), user content (email, messages, calendar, contacts, gameplay, Apple Music activity, HomeKit data, audio/video/photos), protected resources (Bluetooth, home automation, Wi-Fi, local network), camera, microphone, visionOS ARKit data in a Full Space, advertising identifier (tracking).
- Ask at the moment of need (e.g., location button); at launch only if the app can't work without it and the reason is obvious (navigation needs location).
- Purpose string: one short, complete, specific, active-voice sentence in sentence case ending with a period, explaining how and why the data is used. Bad: vague passive ("needed for a better experience") or bare commands ("Turn on microphone access").
- Optional pre-alert screen: exactly one button, labeled like "Continue" or "Next" (never "Allow"), that opens the system alert; no cancel/close or other actions (unless legally required consent).
- Tracking: show the system App Tracking Transparency alert before collecting tracking data; never precede it with misleading screens; banned: incentives, fake request screens, images of the alert, annotations pointing at the alert; can't withhold features for refusal. Legal consent screens before/after are allowed.
- Location button (iOS, iPadOS, watchOS): one-time location access at the moment of a task; first tap shows an explanatory alert once. Customizable: system title (e.g., "Current Location", "Share My Current Location"), filled or outlined glyph, background/title/glyph colors, corner radius — nothing else; must stay legible and untruncated at all text sizes and languages or the system won't grant location.
- Protecting data: passkeys over passwords; else two-factor; Face ID/Touch ID/Optic ID for kept-signed-in apps; keychain for secrets, never plain-text files; no custom auth schemes — use passkeys, Sign in with Apple, Password AutoFill.
- macOS: sign with Developer ID when distributing outside the store; sandbox (required on Mac App Store); don't assume who's signed in (fast user switching).
