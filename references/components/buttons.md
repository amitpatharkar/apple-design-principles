# Buttons (updated 2025-12-16)

Source: Apple Human Interface Guidelines (paraphrased).

- A button = style (size, color, shape) + content (symbol/icon, text, or both) + role (semantic meaning that can change appearance). Related button-like components: toggles, pop-up buttons, segmented controls.
- Space around buttons; hit region ≥ 44×44 pt (60×60 in visionOS) for any input. Custom buttons must have a pressed state.
- Prominent style (accent-colored background) for the most likely action; only one or two prominent buttons per view. Distinguish the preferred option by style, not size — sets of options use equal sizes.
- Don't color button labels like a colorful content background; on colorful content keep monochrome labels.
- Content must communicate purpose: familiar symbols for familiar actions (e.g., square.and.arrow.up for share); text when clearer — a few words, title case, usually starting with a verb. macOS/visionOS show tooltips on hover.
- Roles: normal, primary (default; accent color; responds to Return and can close sheets/alerts/editable views), cancel, destructive (system red). Never give a destructive action the primary role, even if it's the likely choice.
- iOS/iPadOS: buttons can show an activity indicator with an alternate in-progress label while an action completes (image hidden).
- macOS push buttons (standard; text/symbol/icon/image; can be default; tintable). Flexible-height push buttons only for tall/two-line content. Trailing ellipsis in the title when the button opens another window/view/app for more input. Spring loading via force click while dragging (Magic Trackpad).
- macOS square (gradient) buttons: symbol-only actions tied to a view (add/remove table rows), placed in/under that view — not in toolbars/status bars; no introductory labels.
- macOS help buttons: system circular "?" button; open the context-relevant help topic (else the help top level); max one per window; placement — dialogs with dismissal buttons: lower corner opposite them, aligned; dialogs without: lower-left or lower-right; settings windows/panes: lower-left or lower-right; never in toolbar/status bar; no introductory text.
- macOS image buttons: in views (not window frame — use toolbar items there); ~10 px padding between image and clickable edge; usually no border; any label goes below.
- watchOS: inline buttons are capsules with contrasting material; toolbar buttons in corners get Liquid Glass; full-width buttons for primary actions (two side by side: same height, images or short titles); equal heights in vertical stacks. (visionOS button specifics skipped per user.)
