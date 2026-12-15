# CarPlay (iOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Driver-focused tasks with minimal interaction; built from system templates by app type (audio, communication, navigation, etc.); system handles rendering and input hardware. Audio/video CarPlay apps also run on Apple HomeView.
- No iPhone interaction while CarPlay is active (setup before driving); never block CarPlay waiting for iPhone input; work while iPhone is locked.
- Audio: start playback only when people choose (except single-source apps or resuming an interruption); don't open an audio session until ready (it silences the radio); start as soon as buffered (system shows a spinner meanwhile); show Now Playing as soon as audio is ready, loading metadata afterward; resume only after resumable interruptions if it was playing; adjust relative levels, never overall volume.
- Layout: common screens 800×480 (5:3), 960×540 (16:9), 1280×720 (16:9), 1920×720 (8:3), auto-scaled; clean, scannable, high-value content; consistent look; important, large, actionable items in the upper half.
- Color: limited palette tied to the logo; never same color for interactive and non-interactive; test in a real car in varied lighting (night glare, sun washout); support light and dark (may switch automatically); inclusive color.
- Images @2x and @3x; mirror the iPhone app icon (no black background — lighten or add a border); icon 120×120 px @2x, 180×180 px @3x.
- Report errors only when essential, in CarPlay itself — never ask people to pick up the iPhone.
