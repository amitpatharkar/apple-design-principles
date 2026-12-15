# Segmented controls (not watchOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Linear set of equal-width segments acting as buttons (text or images, optional labels below). Single choice (all platforms) or multiple choice (macOS); or momentary action buttons without selection state (e.g., reply/forward set).
- Closely related choices affecting an object/state/view (inspector attributes, toolbar view options, time ranges for graphs); good when grouping and visible selection matter.
- Don't mix action segments with selection segments in one control.
- About 5–7 segments max on wide layouts, ~5 on iPhone; equal widths and similar content sizes.
- Text or images, not both in one control; labels = nouns/noun phrases in title case; text-labeled controls need no intro text.
- iOS/iPadOS: switch between closely related subviews (e.g., two kinds of new item in one sheet); separate app sections → tab bar.
- macOS: intro text or labels under icon segments; tooltips per segment; for switching main-area views use a tab view (segmented controls fine in toolbars/inspectors); spring loading support.
- tvOS: for filtering screens prefer a split view; keep other focusable items away (segments select on focus, not click).
- visionOS: icon segments show tooltip text on gaze.
