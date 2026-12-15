# Windows (iPadOS, macOS, visionOS; not iOS/tvOS/watchOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Primary windows (main navigation + content) vs auxiliary windows (one task/area, no navigation elsewhere, usually a close button).
- Adapt fluidly to any size (multitasking). Open new windows at the right moments (e.g., composing alongside reading) but not by default everywhere; offer "open in new window" via context menu or File menu (OpenWindowAction).
- No custom window frames/controls or imitations of system ones. Call them "windows" in UI text (not "scenes").
- iPadOS: full-screen mode (app switcher) or windowed mode (free resizing, overlapping, system remembers size/position). Window controls sit at the leading edge of the toolbar — shift leading toolbar buttons inward when controls appear. Gesture to open content in a new window (e.g., pinch to expand an item). Must support multiple windows (single file previews can use QLPreviewSceneActivationConfiguration).
- macOS anatomy: frame (window controls, toolbar, rarely a bottom bar) + body; drag frame to move, edges to resize. States: main (frontmost of the app, one per app), key (receives input; one on screen; colored close/minimize/zoom buttons), inactive (gray controls, no vibrancy, appears recessed). Some panels become key only when clicking their title bar or a text input. Custom windows must reproduce state appearances (system components do it automatically). Bottom bars only for small, window-related info (item counts, free space) — nothing critical; larger info → inspector in a split view.
- (visionOS windows/volumes skipped.)
