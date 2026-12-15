# Sliders (not tvOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Track with a thumb between min and max; filled portion shows value; optional min/max icons.
- Customize (track color, thumb image/tint, end icons) only when it communicates (e.g., small and large image icons for an image-size slider).
- Conventional directions: min leading / max trailing (horizontal), min bottom / max top (vertical).
- Pair with a text field (exact values) and stepper (whole increments) for wide ranges.
- iOS/iPadOS: never for audio volume — use the system volume view.
- macOS: linear (narrow lozenge thumb; optional tick marks) and circular (small circle thumb; dots around) sliders. Live feedback while dragging; linear for fixed start/end ranges (opacity 0–100%), circular for repeating/continuous values (rotation, spins). Optional introductory label (sentence case, ending colon); tick marks for accuracy; label ticks sparingly (often just min/max; periodic labels for nonlinear scales); tooltip showing the thumb value on hover.
- visionOS: prefer horizontal. watchOS: discrete steps or continuous bar with side buttons; custom glyphs instead of default plus/minus if helpful.
