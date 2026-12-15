# Layout (full page read; updated 2026-09-09)

Source: Apple Human Interface Guidelines (paraphrased).

- Hierarchy, grouping, progressive disclosure, controls vs content, background extension — see earlier notes.
- Adaptability: handle size classes, screen sizes, orientations/aspect ratios, Dynamic Island, external displays, Display Zoom, resizable windows on iPad and Mac, text size, locale (direction, formats, font variation, text length). Use SwiftUI or Auto Layout; respect safe areas, margins, layout guides. Orientation-locked games still need to resize well.
- Dynamic Type layouts: stack side-by-side views vertically, grow rows, allow multi-line rows.
- Preview on many devices, size classes, localizations, text sizes — start with the largest and smallest layouts; use Device Hub simulated devices (e.g., iPad resizing, iPhone Mirroring on Mac).
- Background artwork: when aspect ratio changes, scale to fill (never distort aspect ratio, avoid letter/pillarboxing); very wide or tall windows mean art must extend beyond the usual visible area.
- Size classes (iOS/iPadOS): horizontal compact (narrow) vs regular (wide); vertical compact (short) vs regular (tall). Set by device, window configuration and multitasking (full screen, Slide Over, iPhone Mirroring on Mac); apps can be in any of the four combinations. Decide layout by size class, not by device type (idiom) or orientation. Design for every combination. Keep functionality the same as size classes change — only change how much is visible (e.g., tab bar → sidebar, overflow items exposed); keep layouts recognizable for the platform (idiom doesn't change when resized).
- Layout guides: predefined guides for standard margins and readable text width; custom guides possible (UILayoutGuide, NSLayoutGuide). Safe area = region not covered by hardware features or bars (toolbar, tab bar, status bar, Dynamic Island) — keep content and controls inside.
- macOS: no controls/critical info at the bottom of a window (often pushed off-screen); nothing behind the camera housing at the top (NSPrefersDisplaySafeAreaCompatibilityMode).
- tvOS: safe area insets 60 pt top/bottom, 80 pt sides (overscan); padding between focusable items since focus enlarges them; grids — use enough spacing so focused items don't overlap (UICollectionViewFlowLayout sets column count). Example two-column grid: unfocused item width 860 pt, horizontal spacing 40 pt, min vertical spacing 100 pt (tables exist for 2–9 columns). Titled rows need extra vertical space above and below the title; consistent spacing; partially visible off-screen items equally wide on both sides.
- (visionOS and watchOS layout specifics skipped per user.)
