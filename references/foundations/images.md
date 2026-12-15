# Images

Source: Apple Human Interface Guidelines (paraphrased).

- Point = abstract unit; in 2D maps to pixels by scale factor; in visionOS a point is angular (scales with distance).
- Scale factors to supply: iPadOS & watchOS @2x; iOS @2x and @3x; visionOS @2x or higher; macOS & tvOS @1x and @2x. Name assets with @1x/@2x/@3x suffix in the asset catalog.
- Design at lowest resolution and scale up; put vector control points on whole values so they stay pixel-aligned.
- Formats: raster → de-interlaced PNG; PNG not needing 24-bit → 8-bit palette; photos → JPEG (optimized) or HEIC; stereo/spatial photos → stereo HEIC; flat icons/interface art needing scaling → PDF or SVG.
- Embed color profiles; test on real devices.
- tvOS: focus shows parallax (lift, sway, shine); unfocused content dims after inactivity. Layered images 2–5 layers; app icon must be layered, other focusable images (incl. Top Shelf) strongly encouraged. Runtime layered images from a server = .lcr generated with layerutil (don't embed). Use standard views/focus APIs (FocusState) to get parallax automatically. Foreground = prominent elements and text; middle = secondary content/shadows; background = opaque (required). Keep depth subtle; keep a safe zone; preview in Xcode, Parallax Previewer, Parallax Exporter, and on a real TV.
- visionOS: system scales image resolution with viewing size; pixels don't map 1:1. Layered app icon (2–3 layers). Prefer vector 2D art. Raster: @2x is fine at normal distance but not close up; higher resolutions cost size/performance (especially above @6x) — use high-quality filtering above @2x.
- Spatial photos (stereo + spatial metadata; iPhone 15 Pro+, Vision Pro, compatible cameras) and spatial scenes (3D parallax generated from a 2D image) via RealityKit (ImagePresentationComponent). Use stereo HEIC with spatial metadata so visionOS applies comfort treatments; text over spatial photos → feathered glass background effect (GlassBackgroundEffect); careful with disparity adjustments; show spatial photos/scenes in their own view (sheet/window), not inline — if inline, leave generous spacing; spatial scenes take seconds to generate → use for specific moments, explicit action, don't show many at once; minimal UI when immersive (e.g., caption + Back, swipe to navigate); prefer large, centered spatial scenes.
- watchOS: avoid transparency to keep files small (bake in a solid background), except template images (complications, menu icons, interface icons) where transparency defines where color goes.
