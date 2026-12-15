# Playing video

Source: Apple Human Interface Guidelines (paraphrased).

- Use the system video players (iOS, iPadOS, macOS, tvOS, visionOS); offer content through the TV app. Default modes: aspect-fill full screen for wide video (2:1–2.40:1); aspect fit for standard (4:3, 16:9, up to 2:1) and ultrawide (>2.40:1). PiP on most platforms. tvOS/visionOS players include transport controls (subtitles, audio language, add to library, favorite) and content tabs (info, episodes, chapters).
- Custom players should mimic system behavior closely (small divergences frustrate habits).
- Never bake letterbox/pillarbox bars into the video — keep original aspect ratio so scaling, edge-to-edge and PiP work.
- Optional metadata (image, title, description) that doesn't obscure playback (externalMetadata).
- Support expected inputs: Space toggles play/pause with keyboards on all platforms; familiar Siri Remote gestures.
- tvOS: transport control for playback actions (e.g., favorite), custom content tab for supplemental info/recommendations; one or two steps max, concise.
- Prevent audio from mixing when switching modes (handle secondary audio; silenceSecondaryAudioHintNotification).
- TV app integration: show your own black screen right away (TV app fades to black, no launch screen); start/resume content immediately — no splash/detail/intro barriers (unavoidable interstitials: Select steps through, Play skips); resume automatically without asking; Space play/pause; switch to the profile the TV app specifies, or ask once if none; resume long clips at the previous end time.
- Loading: avoid loading screens; if > 2 s, black screen with centered spinner only; start playback as soon as enough is buffered; minimal branding on black.
- Exiting: show the relevant detail view with a resume option (or a list/main menu); prepare it early in case people exit immediately.
- tvOS: small, unobtrusive logos/timers only; beware image retention — short, translucent SDR overlays rather than bright opaque ones; interactive overlays (quizzes, surveys) appear after pausing with at least a 0.5 s delay and are clearly dismissible.
- (visionOS/watchOS video specifics skipped per user.)
