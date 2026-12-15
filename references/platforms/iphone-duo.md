# iPhone Duo (new)

Source: Apple Human Interface Guidelines (paraphrased).

- Outer display (closed, wider/shorter than other iPhones) and inner display (open), center hinge, two front cameras (outer always visible in a corner aligned with side controls; inner hidden behind display until active).
- On the outer display the system puts toolbars and tab bars on the side; they stay on the side on the inner display in landscape.
- Poses: partly folded like a book, flat on a surface, standing on edge. Don't design per pose; use size classes (compact on outer, regular on inner) and let the layout expand. Preview poses with Device Hub in Xcode.
- Best practices: build to resize (size classes, layout margins, safe areas; no fixed widths); same functionality and state on both displays, optionally one extra hierarchy level on the inner display (e.g., Mail list + message side by side); same controls available in every pose (overflow allowed); follow the system's vertical layout for toolbars/tab bars/navigation; games playable in every pose — fill the screen, keep text/control sizes steady, prefer changing aspect ratio over letter/pillarboxing (else fill bars with art).
- Reserved regions: outer camera (always; becomes Dynamic Island for Live Activities), inner camera (only while active; UI moves aside), folding region (when partly open, splits the inner display). Alerts, context menus, sheets avoid the fold automatically; split views balance columns. Custom views: ReservedRegion (SwiftUI) / UIView.ReservedRegion (UIKit).
- Adapt when folding: prefer self-adapting containers (e.g., split view like Notes), even column counts in grids, keep key elements away from the center.
