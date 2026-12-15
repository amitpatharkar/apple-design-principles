# Progress indicators

Source: Apple Human Interface Guidelines (paraphrased).

- Transient; determinate (known duration — linear bar fills leading→trailing, circular fills clockwise) or indeterminate (activity indicator/spinner; macOS also has an indeterminate bar).
- Prefer determinate; report advancement accurately and evenly (don't jump to 90% then crawl); keep it moving — a stalled indicator looks frozen; if something stalls, explain and suggest action.
- Switch indeterminate → determinate bar once duration is known; never switch between spinner and bar shapes.
- Optional short, specific description (avoid vague words like loading/authenticating).
- Consistent location.
- Let people stop: Cancel when harmless; add Pause if canceling loses progress; warn (alert with confirm/resume) when canceling has consequences.
- iOS/iPadOS refresh control (pull down to reload): still auto-refresh periodically; optional title only with useful info (e.g., last updated), never instructions.
- macOS: spinners for background tasks or tight spaces (in a field, next to a button), unlabeled.
- watchOS: white by default; tint color adjustable.
