# Pickers

Source: Apple Human Interface Guidelines (paraphrased).

- Scrollable lists of distinct values (single or multipart); values/order follow device language/locale; date pickers add calendar views and keypad entry.
- Medium-to-long lists (short → pull-down button; very large → list/table with index).
- Predictable, logically ordered values (e.g., alphabetical) since most are hidden.
- Show in context (near the field, bottom of window, or popover) — don't switch views.
- Date pickers: coarser minute intervals allowed if they divide 60 evenly (e.g., quarter hours).
- iOS/iPadOS date picker styles: compact (button showing value in accent color, opens a modal/popover editor; for tight space; multiple edits, tap outside to confirm), inline (time → wheels; date/time → inline calendar), wheels (also supports keyboard entry), automatic. Modes: date, time (optional AM/PM), date and time, countdown timer (up to 23 h 59 min; not in inline/compact).
- macOS: textual style (limited space, specific entry) vs graphical (browse calendar, select ranges, clock face).
- tvOS: SwiftUI Picker. watchOS: Digital Crown wheels, optional outline/caption/scroll indicator; long lists via a navigation-link button (crown can scrub without tapping).
