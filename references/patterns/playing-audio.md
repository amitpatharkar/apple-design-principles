# Playing audio

Source: Apple Human Interface Guidelines (paraphrased).

- Expectations: silent mode mutes everything not explicitly started (keyboard clicks, effects, game music) but keeps media playback, alarms, A/V messaging; volume controls affect all sound (iPhone ringer is separate); plugging in headphones reroutes seamlessly, unplugging pauses immediately.
- Mix relative levels but never change system volume; allow output rerouting (AirPlay, car, etc.); use the system volume view (slider + route picker; MPVolumeView).
- Pick the right audio session category:
  - Solo ambient — nonessential, silences others; obeys silent switch; no mixing; no background (e.g., game with soundtrack).
  - Ambient — nonessential, mixes with others; obeys silent switch; no background (e.g., game allowing your own music).
  - Playback — essential; ignores silent switch; may mix; background OK (audiobooks, language learning).
  - Record — ignores silent switch; no mixing; can record in background.
  - Play and record — simultaneous, ignores silent switch; may mix; background record/play (voice messaging, video calls).
- Respond to remote/Control Center/headphone controls only when actively playing, in an audio context, or connected via Bluetooth/AirPlay — otherwise don't stop other apps' audio. Never repurpose audio controls; ignore unsupported ones.
- Custom player controls only for commands the system lacks (custom skip intervals, related live info).
- After temporary audio, notify others so they can resume (notifyOthersOnDeactivation).
- Interruptions: customize when needed (e.g., don't interrupt recording for a call unless accepted; VoIP must not silently re-enable a mic muted by closing an iPad Smart Folio). On interruption end, media apps resume only if the interruption is resumable (call yes, new playlist no); games can auto-resume.
- iOS/iPadOS: system sound services for short sounds/vibrations. macOS: notification sounds mix by default. tvOS: audio only when people initiate it (no sounds for alerts/notifications).
- (visionOS/watchOS specifics skipped per user.)
