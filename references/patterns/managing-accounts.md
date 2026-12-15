# Managing accounts

Source: Apple Human Interface Guidelines (paraphrased).

- Require an account only if core functionality needs it; consider Sign in with Apple.
- Explain briefly why an account is needed and its benefits on the sign-in screen; delay sign-in as long as possible (browse freely, sign in at purchase).
- Without Sign in with Apple (iOS, iPadOS, macOS, visionOS), prefer passkeys (just a user name); if passwords remain, add two-factor.
- Name the specific method on buttons (sign in with the named biometric, not a generic "Sign In"); only mention methods the device has (LABiometryType); no in-app toggle for biometrics (system setting); don't call your credential a "passcode" (that's the device passcode).
- Account deletion: if you create accounts in-app, you must offer real deletion (not just deactivation), easy to find in the app or via a direct, discoverable web link (not buried in legal pages); comply with local law; explain any data legally retained; same effort in app and on web; optionally schedule future deletion but also allow immediate; say when deletion completes and notify when done; revoke Sign in with Apple tokens; explain that auto-renewing subscriptions bill through Apple until canceled even after deletion, and how to cancel/refund/manage — required even if the subscription wasn't bought in your app.
- TV provider accounts: use TV Provider Authentication (system-level sign-in); don't show sign-out when signed in at system level (if required, direct to Settings > TV Provider); never tell people to sign out via privacy settings.
- tvOS: ask for minimal info; prefer sign-up/sign-in on another device (associated domains, Sign in with Apple suggestions); shared accounts (tvOS 16+) keep per-person profiles without re-prompting; send long data entry to a website on another device; email keyboard screen shows recent addresses.
- watchOS: iCloud Keychain sync for autofill and settings.
