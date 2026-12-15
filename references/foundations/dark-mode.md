# Dark Mode

Source: Apple Human Interface Guidelines (paraphrased).

- People expect apps to follow the system setting (iOS, iPadOS, macOS, tvOS). Don't add an in-app appearance switch. Auto mode can flip appearance while the app runs.
- Test both modes with Increase Contrast and Reduce Transparency, separately and together (dark text on dark backgrounds can fail).
- Dark-only UI only in rare cases, e.g., immersive media (Stocks is dark-only).
- Dark palette = dimmer backgrounds, brighter foregrounds; not simple inversion.
- Use semantic colors; custom colors as Color Set assets with light and dark variants; never hard-code.
- Contrast at least 4.5:1; aim for 7:1 for custom colors, especially small text.
- Slightly darken content images with white backgrounds so they don't glow.
- Use SF Symbols (adapt automatically with dynamic colors or vibrancy). Make separate light/dark versions of custom icons if needed (e.g., add a subtle outline to a light object only on one background). Full-color images: one asset if fine in both, otherwise separate assets combined in the asset catalog.
- Text: use system label colors (primary → quaternary) and system text fields/views (handle vibrancy) rather than drawing text yourself.
- Not supported on visionOS or watchOS.
- iOS/iPadOS: base (dimmer, recedes) vs elevated (brighter, advances) background sets; system switches to elevated for foreground UI (popovers, sheets) and for separating apps/windows in multitasking — prefer system backgrounds so this works.
- macOS: with graphite accent, window backgrounds pick up desktop picture color (desktop tinting). Give custom components with visible backgrounds/bezels some transparency only in their neutral (uncolored) state so they harmonize.
