# Materials (full page read; updated 2025-09-09)

Source: Apple Human Interface Guidelines (paraphrased).

- (Liquid Glass rules as noted earlier.) People's system choices (preferred glass look, Reduce Transparency, Increase Contrast) change how regular/clear variants render.
- Standard materials: blur, vibrancy, blending modes give structure inside the content layer beneath glass.
- iOS/iPadOS: four standard materials — ultraThin, thin, regular (default), thick. Vibrant colors per material: labels (label default, secondaryLabel, tertiaryLabel, quaternaryLabel — avoid quaternary on thin/ultraThin), fills (fill default, secondaryFill, tertiaryFill), one separator vibrancy. Default level = highest contrast.
- macOS: purpose-specific standard materials and vibrant versions of all system colors (NSVisualEffectView.Material); decide where vibrancy helps custom views; blending modes behind-window vs within-window.
- tvOS: glass in navigation, Top Shelf, Control Center; image views and buttons become glass when focused. Standard materials: ultraThin = full-screen views needing light scheme; thin = overlays needing light scheme; regular = overlays; thick = overlays needing dark scheme.
- (visionOS/watchOS specifics skipped per user, except: watchOS keep default material backgrounds on modal sheets.)
- APIs: glassEffect(_:in:) and Material (SwiftUI), UIVisualEffectView (UIKit), NSVisualEffectView (AppKit); "Adopting Liquid Glass" developer guide.
