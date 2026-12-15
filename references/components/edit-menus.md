# Edit menus (iOS, iPadOS, macOS, visionOS; not tvOS/watchOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Commands for selected content (text, images, files, objects such as contacts, charts, locations) plus related actions (copy, select, translate, look up); the system adds data-detected actions (e.g., directions for an address).
- iOS: compact horizontal bar on touch-and-hold or double-tap, chevron expands to a context menu. iPadOS: compact bar for touch, context-menu style for keyboard/pointer. macOS: contextual menu during editing plus the menu bar Edit menu. visionOS: pinch-and-hold bar or context menu.
- Use the system edit menu (standard actions: UIResponderStandardEditActions); reveal it with standard interactions only.
- Show only relevant commands (no Copy/Cut without selection, no Paste with empty pasteboard).
- Custom commands go near related system ones (e.g., after system format items), and few of them; short verb labels.
- Let people select/copy noneditable content text (captions, statuses) but not control labels.
- No confirmation needed — support undo/redo instead. Don't duplicate edit actions with separate controls.
- Distinguish deletion types (Delete removes; Cut copies to pasteboard then removes).
- iOS/iPadOS: design for both compact and vertical styles; you may reposition the menu (not reshape it) so it doesn't cover important content.
