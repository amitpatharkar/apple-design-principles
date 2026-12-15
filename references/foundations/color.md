# Color (updated 2025-12-16)

Source: Apple Human Interface Guidelines (paraphrased).

- One color = one meaning across the app (don't use the interactive tint on non-interactive text).
- Every color must work in light, dark, and increased contrast; custom colors need light + dark + an increased-contrast version of each. Even single-appearance apps should define light and dark so Liquid Glass can adapt.
- Test in bright and dim light (bright → muted/darker look; dark → saturated); in visionOS real-world surfaces tint perception. Test on True Tone devices (reading/photo/video/game apps can set white point adaptivity), many TV brands, and Mac color profiles (P3 vs sRGB).
- Artwork and translucency affect nearby colors (Maps switches to dark scheme in satellite mode).
- Let people pick colors with the system color picker.
- Inclusive color: never the only cue; keep contrast; cultural meaning varies (Stocks: green up in English, red up in Chinese).
- System colors: never hard-code their values — they change between releases; use the APIs (Color, UIColor, NSColor). Apple publishes swatches only for reference. visionOS uses the dark values.
- Dynamic system colors are semantic (backgrounds by hierarchy, labels, links, separators); don't repurpose them (no separator color as text, no secondary label as background).
- System accent colors: red, orange, yellow, green, mint, teal, cyan, blue, indigo, purple, pink, brown; iOS grays systemGray…systemGray6 (SwiftUI gray = systemGray).
- Liquid Glass color: glass is colorless by default and picks up content behind it. You can tint glass (stained-glass look) for emphasis, e.g. prominent buttons use the accent color in the background; symbols/text on glass can be colored (e.g., selected tab). Small bars (toolbars, tab bars) flip between light/dark glass based on content and use monochrome symbols/text; large elements like sidebars are more opaque.
  - Color sparingly on glass: only status indicators and primary actions; emphasize primary actions via background color, not colored text; never tint many controls.
  - Colorful app backgrounds → monochrome toolbars/tab bars or a clearly different accent; monochrome content → brand color as accent works well.
  - Avoid similar colors overlapping between content and controls; resting state (top of scroll) must be legible.
- Color management: embed color profiles; sRGB is accurate on most displays; wide color = Display P3 at 16 bits per channel, export PNG, design on a wide-color display; provide per-color-space variants in the asset catalog if similar P3 colors blur together or gradients clip on sRGB.
- iOS/iPadOS backgrounds: two sets — system (systemBackground, secondary…, tertiary…) and grouped (systemGroupedBackground, secondarySystemGroupedBackground, tertiarySystemGroupedBackground for grouped tables). Primary = overall view, secondary = groups inside it, tertiary = groups inside secondary.
- iOS foreground colors: label, secondaryLabel, tertiaryLabel, quaternaryLabel, placeholderText, separator (lets content show through), opaqueSeparator, link.
- macOS dynamic colors (AppKit): alternateSelectedControlTextColor, alternatingContentBackgroundColors, controlAccentColor, controlBackgroundColor, controlColor, controlTextColor, currentControlTint, disabledControlTextColor, findHighlightColor, gridColor, headerTextColor, highlightColor, keyboardFocusIndicatorColor, labelColor, linkColor, placeholderTextColor, quaternary/secondary/tertiaryLabelColor, selectedContentBackgroundColor, selectedControlColor, selectedControlTextColor, selectedMenuItemTextColor, selectedTextBackgroundColor, selectedTextColor, separatorColor, shadowColor, textBackgroundColor, textColor, underPageBackgroundColor, unemphasizedSelectedContentBackgroundColor, unemphasizedSelectedTextBackgroundColor, unemphasizedSelectedTextColor, windowBackgroundColor, windowFrameTextColor.
- macOS app accent color (macOS 11+) tints buttons, selection, sidebar icons only when the person's accent setting is multicolor; otherwise their choice wins, except fixed-color sidebar icons.
- tvOS: limited palette matching your logo; focus shown by scaling/animation, not color alone.
- visionOS: color sparingly on glass windows (surroundings show through); color in bold text and large areas; in full immersion balance brightness — no bright (especially flashing/moving) objects on black when eyes are dark-adapted.
- watchOS: background color only when it communicates (Activity ring screens match ring color); avoid full-screen background color on long-lived screens (workouts, audio); graphic complications may render tinted from the wearer's color.
