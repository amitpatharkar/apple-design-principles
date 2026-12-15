# Alerts

Source: Apple Human Interface Guidelines (paraphrased).

- Critical info needed right now (problems, data-destroying warnings, confirming purchases/important actions). Use sparingly; never purely informational (show inline indicators instead); no alerts for common undoable actions even if destructive (deleting an email) — do alert for rare, irreversible destructive actions; never at app launch (show cached/placeholder data and an unobtrusive status label instead).
- Content: title + optional message + up to three buttons; text field possible on iOS, iPadOS, macOS, visionOS; macOS/visionOS add icon and accessory view; macOS suppression checkbox and Help button.
- Tone direct, neutral, approachable; don't hide severity or accuse.
- Title: specific about what happened, context, why — no bare "error"/codes; ≤ 2 lines; full sentence → sentence case with punctuation; fragment → title case, no punctuation.
- Message only if it adds value; short complete sentences. Don't explain the buttons (if needed, refer to a button by its exact title using "choose", no quotes).
- Text field only if input resolves the situation (e.g., secure password).
- Buttons: 1–2 words describing the result, verbs tied to the alert text, title case, no punctuation; "OK" only in purely informational alerts (never Yes/No); cancel button always titled "Cancel".
- Placement: likely/default button trailing in a row or top in a stack; Cancel leading or bottom. Destructive style only for destructive results the person didn't deliberately choose (not for confirming a deliberately chosen destructive command, so Return can confirm). Include Cancel whenever there's a destructive option; never make Cancel the default; to force reading, have no default; a single default button should be "Done", not "Cancel".
- Other ways to cancel: going Home (iOS/iPadOS), Esc or Command-Period with a keyboard (iOS, iPadOS, macOS, visionOS), Menu on the remote (tvOS).
- iOS/iPadOS: action sheets for choices about an intended action; avoid scrolling alerts (short titles, brief messages).
- macOS: app icon shown automatically (can substitute icon/symbol); suppression option for repeating alerts; accessory view; Help button; caution symbol (exclamationmark.triangle) only when unexpected data loss is possible — not for routine overwrite/remove tasks.
