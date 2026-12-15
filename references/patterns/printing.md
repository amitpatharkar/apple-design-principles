# Printing (iOS, iPadOS, macOS, visionOS; not tvOS/watchOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Put Print where people look: macOS File menu (optionally a customizable toolbar button); iOS/iPadOS toolbar button opening an action sheet.
- Only offer printing when possible (dim the menu item / remove the action / hide custom buttons when nothing printable or no printer).
- Use the system print view for options like page range, copies, two-sided.
- macOS: custom print-panel category (named e.g. after your app) for app-specific options; page setup dialog only for document-specific page settings — don't duplicate system options (orientation, reverse order); make option interdependencies clear; hide advanced options behind a disclosure labeled as advanced; preview effects (thumbnails); remember settings at least until the document closes, ideally with the document.
