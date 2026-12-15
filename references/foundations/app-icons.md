# App icons (updated 2026-10-28)

Source: Apple Human Interface Guidelines (paraphrased).

- Icons appear on Home Screen, search, notifications, Settings, share sheets — must read at a glance and match across platforms.
- Layered icons: iOS/iPadOS/macOS/watchOS = background + 1+ foreground layers; system adds Liquid Glass traits (specular highlights, refraction, translucency) that vary by size and OS version. tvOS = 2–5 layers with parallax when focused. visionOS = background + 1–2 layers, 3D, expands on gaze, system shadows/embossing.
- Tools: Icon Composer (Xcode) for iOS/iPadOS/macOS/watchOS — set background, place layers, effects, default/dark/mono annotations, preview, export. tvOS/visionOS: image stacks in Xcode; Parallax Previewer/Exporter.
- Layer craft: crisp edges (no feathering); vary opacity in foreground pieces for depth; background solid or gradient (Icon Composer provides them) — custom background must be full-bleed and opaque; vector layers (SVG/PDF), text converted to outlines; PNG for mesh gradients/raster.
- Formats: plain bitmap or layered Icon Composer file. With a bitmap the system tries to split foreground from background into two layers; it applies glass only to large simple shapes, not text or thin lines. Use Icon Composer for full control.
- Shape: square layers, system masks to rounded rectangle (iOS/iPadOS/macOS), rounded rectangle landscape (tvOS), circle (visionOS/watchOS). Don't pre-mask. Keep primary content centered (especially for circular masks); use template grids.
- Design: one simple core idea, few shapes, simple background; consistent across platforms; filled overlapping shapes with transparency/blur add depth; text only if essential (no "Watch", "Play", "New", "For visionOS"; tvOS text on top layer); illustrations over photos; no copied UI components or screenshots; avoid hairlines and sharp corners; never depict Apple hardware.
- Effects: let the system add highlights, shadows, bevels, blur, glow; custom effects only deliberately and tested (Icon Composer, Device Hub, device). Group layers to apply effects together and tune glass per group.
- Appearances (iOS/iPadOS/macOS): default, dark, clear, tinted (clear and tinted each light/dark); system generates any you skip. Keep the same features in every variant; dark/clear/tinted are more subdued; base dark on light, avoid very bright imagery, colored backgrounds give contrast in dark.
- Alternate icons (iOS, iPadOS, tvOS, compatible visionOS apps): chosen in app settings; stay related to your app; iOS/iPadOS alternates need their own dark/clear/tinted variants; all go through App Review.
- tvOS: keep a safe zone (focus scaling crops edges; foreground cropped more). visionOS: no fake holes/concave shapes in background. watchOS: don't use black background — lighten it.
- Specs: iOS/iPadOS/macOS square 1024×1024 px, layered, appearances default/dark/clear light/clear dark/tinted light/tinted dark; tvOS 800×480 px landscape, layered parallax; visionOS 1024×1024 px, circular, 3D layered; watchOS 1088×1088 px, circular. Color spaces: sRGB, Gray Gamma 2.2, Display P3 (not visionOS). System makes small sizes.
