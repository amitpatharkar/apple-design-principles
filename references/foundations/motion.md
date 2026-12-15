# Motion (updated 2025-09-09)

Source: Apple Human Interface Guidelines (paraphrased).

- System components animate already and adapt to accessibility settings and input (Liquid Glass reacts more strongly to direct touch than to trackpad).
- Custom motion: only with a purpose; never the only carrier of meaning — back it up with haptics/audio.
- Feedback motion should follow the gesture realistically (something pulled down from the top shouldn't dismiss sideways); keep it short and precise; don't add custom motion to very frequent interactions; let people interrupt/cancel animations instead of waiting; use animated SF Symbols (SF Symbols 5+) where it fits.
- Games: steady 30–60 fps by default per platform; let players trade visuals for performance/battery (e.g., switch power modes when external power is detected).
- visionOS: avoid motion at the edges of vision (if needed in immersion, match brightness to surroundings); large moving objects → raise translucency or lower contrast (also keep moved windows fairly small); relocate objects with fade out/in when the path isn't meaningful; don't rotate the virtual world — use instant direction changes during a quick fade; give a stationary frame of reference; avoid sustained oscillation, especially around 0.2 Hz — keep amplitude low, add translucency.
- watchOS: SwiftUI for motion (WKInterfaceImage for WatchKit image sequences); layout/appearance animations have built-in easing you can't change.
