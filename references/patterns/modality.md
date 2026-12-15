# Modality

Source: Apple Human Interface Guidelines (paraphrased).

- Modal = separate mode blocking the parent until explicitly dismissed. Good for critical info, confirming/modifying a recent action, short scoped tasks without losing context, immersion/concentration.
- Components: alerts (all platforms), activity views, sheets, confirmation dialogs/action sheets, popovers; separate windows on iPadOS, macOS, visionOS; full-screen modal for media or multistep tasks (editing, markup, camera).
- Use only when there's a clear benefit; keep tasks short and simple; avoid an "app within the app" — if subviews are needed, one path through them and no buttons that look like the dismiss button.
- Always an obvious dismissal following platform convention (iOS/iPadOS/watchOS: top toolbar button or swipe down; macOS/tvOS: button in the main content).
- Confirm before closing if user content could be lost (e.g., action sheet offering to save).
- Title the modal with its task (plus guidance if useful).
- One modal at a time; dismiss before presenting another; never two alerts at once (alerts can sit above other modals).
