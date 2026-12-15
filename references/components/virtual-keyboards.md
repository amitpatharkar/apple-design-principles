# Virtual keyboards (not macOS)

Source: Apple Human Interface Guidelines (paraphrased).

- System keyboards tuned per task (e.g., email keyboard with @ and period); no keyboard shortcuts on virtual keyboards.
- Pick the keyboard matching the content and set semantic content types (keyboardType, textContentType) so the system tunes keys and corrections. Types include ASCII capable, ASCII number pad, decimal pad, default, email, name/phone pad, number pad, numbers and punctuation, phone pad, social, URL, web search.
- Customize the Return key label when it clarifies (e.g., search) — submitLabel / UIReturnKeyType.
- Custom input views (app-only replacement, e.g., numeric entry for spreadsheets): must clearly make sense so people don't wonder why the system keyboard is gone; play the standard input click sound (respecting the system setting).
- Custom keyboard extensions (iOS, iPadOS, tvOS; systemwide except secure and phone fields): only for systemwide value (novel input, unsupported languages); obvious keyboard switching like the Globe key; don't duplicate the system Globe/Emoji and Dictation keys; teach usage in the app (not inside the keyboard).
- iOS/iPadOS: keyboard layout guide keeps important UI visible and integrated; input accessory controls above the keyboard must be relevant to the task, use Liquid Glass (standard toolbars adopt it automatically) and standard padding.
- tvOS: linear keyboard with Siri Remote; grid keyboard with other devices; digit keyboard for digit entry views.
- watchOS: keyboard only on large enough screens, otherwise dictation or Scribble; can't change keyboard type but set content type; iPhone can enter text. (visionOS: keyboard is a movable window — no layout accommodation needed.)
