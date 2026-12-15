# Action sheets (confirmation dialogs; not visionOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Modal choices tied to an action the person just started (e.g., discarding an edited draft → delete or save). Alerts are for unexpected problems; action sheets add related choices.
- Use sparingly; single-line title; message only if needed; Cancel to back out of potentially destructive actions (bottom of the sheet; SwiftUI adds it automatically); destructive buttons styled destructive and placed at the top.
- iOS/iPadOS: action sheet (not a menu) for choices triggered by an action; avoid scrolling sheets.
- watchOS: title, optional message, Cancel (top-left) and other buttons; styles default/destructive/cancel; max four buttons including Cancel.
