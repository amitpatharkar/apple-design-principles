# Going full screen (iPhone, iPad, Mac only)

Source: Apple Human Interface Guidelines (paraphrased).

- Offer full screen for games, media viewing (video, slideshows), and deep focused tasks.
- Adjust proportions to use the space but don't change which items appear, and don't resize the window programmatically; keep transitions smooth.
- Keep essential controls reachable (e.g., playback controls persistent or easy to reveal).
- Keep the Dock revealable on iPadOS/macOS except in games (defer the first swipe on iPadOS or hide the Dock on macOS: preferredScreenEdgesDeferringSystemGestures, hideDock).
- Pause and resume where people left off when they switch away; never exit full screen automatically.
- You may hide toolbars/navigation while content is the focus, restoring them with a familiar gesture (tap, swipe down, pointer to top) — but keep essential controls visible.
- iOS/iPadOS: Home indicator auto-hides; keep single-swipe exit unless accidental exits happen, then require two swipes.
- macOS: use the system full-screen implementation (handles camera housing; toggleFullScreen); games mustn't change display mode; entry via the window's full-screen button, View menu item, or Control-Command-F — no custom window-mode menus (games may add a toggle).
