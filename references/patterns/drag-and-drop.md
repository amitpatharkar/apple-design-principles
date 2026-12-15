# Drag and drop

Source: Apple Human Interface Guidelines (paraphrased).

- Source → destination; same container usually moves, different container copies, between apps always copies. Inputs: touch, pointer, Full Keyboard Access (iOS/iPadOS), Universal Control (Mac↔iPad), pointer/keyboard/VoiceOver/touch display on Mac.
- Support it broadly (system text views get it free); always offer alternatives (menu commands; accessibility drag/drop descriptors for assistive tech).
- Choose move vs copy by least surprise/least data loss; multi-item drags (iPadOS: keep adding items mid-drag; macOS: across apps).
- Undo where possible; confirm irreversible drops (e.g., write-only folder); offer reversal if undo isn't possible.
- Provide multiple representations, highest fidelity first (e.g., vector PDF → PNG → JPEG; native object → image).
- Spring loading: hovering dragged content over buttons/segmented controls activates them (force click on Mac trackpad; hover on iPad).
- Feedback: translucent drag image after ~3 pt of movement, kept until drop; may preview the result (e.g., final size) and flock multiple items — without constant radical changes; show acceptance only while over a valid destination (insertion point/highlight) or a "not allowed" cue (circle.slash), one destination at a time; failed drops animate back to source or scale up and fade.
- Accepting: auto-scroll long containers while dragging inside; take the richest acceptable version; extract only relevant parts (contact → name + email); with a keyboard, Option at drop time forces copy within the same container; show progress/placeholders for slow transfers; show that a dropped-on action (e.g., print) has started; keep text styling if both sides support it, else adopt destination style; keep dropped content selected; deselect in source appropriately.
- Not on tvOS or watchOS.
- macOS: drag to Finder in a format you can reopen (e.g., .ics) or as a clipping (not the Clipboard); drag from inactive windows without activating them and without disturbing a background selection; count badge for multi-item drags (update if only some are accepted); change pointer (copy, drag link, disappearing item, not allowed); select-and-drag in one motion.
