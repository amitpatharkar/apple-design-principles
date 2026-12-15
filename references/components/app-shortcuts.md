# App Shortcuts (updated 2026-06-08; not tvOS; macOS has App Intents actions but not App Shortcuts)

Source: Apple Human Interface Guidelines (paraphrased).

- Expose key functions/content system-wide (Siri, Spotlight, Shortcuts app, Action button, Apple Pencil squeeze); available right after install; can reflect usage (e.g., recent contacts). Built on App Intents; each can chain several actions; up to 10 per app. People can also build their own shortcuts from your actions.
- For common domains, adopt app schemas so Apple Intelligence/Siri can surface features contextually; use App Shortcuts for unique features/content not covered by schemas.
- Offer the most common, important tasks; best when completable without leaving context (can open the app for multistep tasks).
- At most one optional parameter with predictable, familiar values (people can't see the list); if missing, ask — suggest most recent or time-appropriate default plus a short list.
- Phrases simple to say; ask for extra info in a follow-up step instead of multi-parameter phrases.
- Make shortcuts discoverable with occasional in-app tips (SiriTipUIView).
- Responses: spoken dialogue, snippets (static info or options, e.g., confirmations), Live Activities (ongoing, changing info like timers). Full dialogue text must carry all critical info for audio-only devices (AirPods, HomePod).
- Editorial: short memorable activation phrases plus natural variants; must include the app name (can be used creatively). Write "App Shortcuts" and "Shortcuts" (the app) in title case with plural "Shortcuts"; individual "shortcuts" lowercase.
- iOS/iPadOS: appear in Spotlight Top Hit and Shortcuts areas with an SF Symbol or item preview image; order by general usefulness (system later reorders by usage).
