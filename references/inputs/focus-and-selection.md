# Focus and selection (iPadOS, macOS, tvOS, visionOS; not iOS/watchOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Focus shows what an input (remote, controller, keyboard) targets; focusing often selects, except where it would cause a disruptive context change (tvOS requires a separate press to activate).
- Platform styles: ring or highlight (iPadOS/macOS), parallax lift (tvOS). Use system focus effects; custom only if essential.
- Never move focus without user action — except when using directional inputs and the focused item disappears (move to a nearby item); otherwise hide the indicator.
- iPadOS/macOS: Full Keyboard Access reaches controls, so support focus mainly for content (list items, text/search fields). tvOS: every element must be focusable.
- Focused list items: white text on accent-colored highlight; unfocused: standard text on gray highlight. Focus ring for text/search fields; whole-row highlight for lists/collections (ring OK for cell-filling items like photos).
- iPadOS (15+): focus groups (sidebar, grid, list); Tab moves between groups in reading order, arrows move within a group. Halo effect (focus ring) customizable in shape (rounded corners, Bézier) and position (keep badges above, avoid clipping); highlighted appearance (accent text) for selected configured cells. Group custom views correctly (focusGroupIdentifier); set a primary item per group via priority.
- tvOS: full-screen content uses gestures for content, not focus; avoid pointers (except gameplay; if needed, highly visible); design for five focus states — unfocused, focused (elevated, lit, animated), highlighted/pressed (instant feedback), selected (e.g., filled heart), unavailable — with assets sharp at the enlarged focused size and spacing for growth.
- (visionOS uses hover effects for gaze, not focus.)
