# Playing haptics

Source: Apple Human Interface Guidelines (paraphrased).

- System controls already play haptics (iPhone switches/sliders/pickers; Force Touch trackpad on Mac). External devices: game controllers (iPadOS, macOS, tvOS, visionOS), Apple Pencil Pro and some trackpads on certain iPads.
- Use system patterns only for their documented meaning; otherwise a generic or custom pattern.
- Consistent cause → effect (don't reuse a "failure" pattern for success).
- Complement visuals/sound: match haptic intensity/sharpness to the animation; sync with audio.
- Don't overuse — the best haptics are barely noticed but missed when off; in apps prefer short haptics for discrete events (long ones dilute meaning; unpleasant on Pencil).
- Always optional (mute/off) and the experience works without them; don't disturb camera, gyroscope, microphone use.
- Custom haptics (Core Haptics): transient events (tap/impulse) and continuous events (sustained vibration), each with intensity (strength) and sharpness (soft/organic ↔ crisp/mechanical), optionally with audio; can vary dynamically with input (bigger jump → bigger impact).
- iOS feedback generators (UIFeedbackGenerator): notification (success, warning, error), impact (light, medium, heavy, rigid, soft), selection (values changing).
- macOS Magic Trackpad (NSHapticFeedbackPerformer): alignment (snapping/limits), level change (discrete pressure levels, e.g., fast-forward speeds), generic.
- (watchOS haptic set skipped per user.)
