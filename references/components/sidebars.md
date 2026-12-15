# Sidebars (updated 2026-06-08)

Source: Apple Human Interface Guidelines (paraphrased).

- Leading-side navigation between app areas or top-level collections (folders, playlists); needs lots of space — tab bars are more compact, and an adaptable tab bar can offer both.
- Sidebars float on Liquid Glass (iOS, iPadOS, macOS): extend rich content beneath (horizontal scrolling or background extension effect).
- Let people customize sidebar contents/order; group large hierarchies with disclosure controls; familiar SF Symbols (custom symbols over bitmaps).
- Allow hiding with familiar interactions (iPadOS edge swipe; macOS button or View menu show/hide commands) but don't hide by default.
- Max two hierarchy levels; deeper → split view with a content list; group titles short and descriptive.
- Icons use the accent color by default; on macOS they must follow the person's chosen accent color; fixed colors only sparingly to signal meaning (e.g., a special category in a distinct color).
- Not on watchOS.
- iOS/iPadOS: sidebarAdaptable tab view lets you start as sidebar or tab bar, with a switch button; adapts to rotation/resizing. Sidebar-only → NavigationSplitView/UISplitViewController. Prefer a tab bar first; convert to sidebar for less-used areas. Non-SwiftUI: use the sidebar list appearance.
- macOS: row height/text/glyph size small/medium/large (people can change in General settings); consider auto-collapsing the sidebar when the window narrows; nothing critical at the sidebar bottom.
