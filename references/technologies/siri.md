# Siri (revised June 2026 for Siri AI)

Source: Apple Human Interface Guidelines (paraphrased).

- Siri (voice, Dynamic Island swipe, Siri app); Siri AI uses Apple Intelligence to run app actions from anywhere, act on onscreen content, and jump deep into features (follow-ups chain naturally).
- Integration: expose actions (intents) and content (entities) via App Intents → available to Siri, Spotlight, Shortcuts. Adopt app schemas (preset domains like email, music, photos) for richer natural language handling.
- Context: annotate onscreen views with entities so Siri resolves references; donate entities to the on-device Spotlight index; donate performed actions as intents so the system can anticipate them.
- Best practices: identify most popular actions and their contexts (hands-free, device); use familiar terms for content and actions; index personally relevant content (recent, favorites, wishlists) rather than everything (except email/messaging-like catalogs); no ads, marketing, or upsell in Siri content; custom responses only if built-in ones fall short.
- Customizing: functionality outside schema domains → App Shortcuts; optional intent/entity properties can enrich responses (e.g., playback snippet) but may not always appear (non-visual contexts).
- Response dialogue: clear about what happened, specific follow-up questions ("which soup?" not "which one?"); succinct, no filler or jokes; work both spoken and visual, with voice standing alone; inclusive (avoid unnecessary gendered pronouns); open-ended question when options are too many to read; device-independent wording; omit app name (system attributes); no offensive language, respect parental controls, remember others may hear; specific error messages.
- Editorial: call it "Siri" — never she/him/her; never impersonate Siri, replicate its functions, appear to speak for Apple, or use reserved phrases (emergency calls, "Hey Siri"); localize only "Hey" in "Hey Siri" — Siri is never translated (Apple lists per-locale forms, e.g., Oye Siri, Dis Siri, Hej Siri, Ehi Siri).
