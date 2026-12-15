# Icons (interface icons / glyphs)

Source: Apple Human Interface Guidelines (paraphrased).

- One concept per icon, highly simplified, familiar metaphor tied to the action/content.
- Consistent size, detail, stroke weight and perspective across all icons (adjust sizes for optical balance); match icon weight to adjacent text unless emphasizing one.
- Optical centering: nudge asymmetric icons (e.g., download arrow) and bake the offset into padding so geometric centering works.
- No separate selected-state art for icons in standard toolbars, tab bars, buttons — system handles it (toolbar selection gets the accent color).
- Inclusive: gender-neutral figures, culturally recognizable images.
- Text in icons only when essential; localize characters; flip text-suggesting icons for right-to-left.
- Custom icons as vector PDF/SVG (auto-scaled); PNG needs multiple resolutions; or make a custom SF Symbol with a scale matching text.
- Always provide accessibility labels. Don't draw Apple hardware (use Apple Design Resources images or product SF Symbols).
- Standard SF Symbols for common actions (symbol names):
  - Editing: cut scissors; copy document.on.document; paste document.on.clipboard; done/save checkmark; cancel/close xmark; delete trash; undo arrow.uturn.backward; redo arrow.uturn.forward; compose square.and.pencil; duplicate plus.square.on.square; rename pencil; move to/folder folder; attach paperclip; add plus; more ellipsis.
  - Selection: select checkmark.circle; deselect/close xmark; delete trash.
  - Text formatting: textformat.superscript, textformat.subscript, bold, italic, underline, text.alignleft, text.aligncenter, text.justify, text.alignright.
  - Search: search magnifyingglass; find / find and replace / find next / find previous / use selection for find text.page.badge.magnifyingglass; filter line.3.horizontal.decrease.
  - Sharing: share/export square.and.arrow.up; print printer.
  - Accounts: account/user/profile person.crop.circle.
  - Ratings: hand.thumbsdown, hand.thumbsup.
  - Layer order: bring to front square.3.layers.3d.top.filled; send to back square.3.layers.3d.bottom.filled; bring forward square.2.layers.3d.top.filled; send backward square.2.layers.3d.bottom.filled.
  - Other: alarm, archivebox, calendar.
- macOS document icons: folded-corner page; if none supplied, system composites app icon + extension. Supply any of background fill, center image, text. Simple images, few distinct colors, legible down to 16×16 px; simplify small sizes (drop detail lines). Keep the top-right corner clear (folded corner drawn there). Background sizes: 512@1x/1024@2x, 256/512, 128/256, 32/64, 16/32 px. Center image = half the canvas; sizes 256/512, 128/256, 32/64, 16/32; ~10% margin, image fills ~80% (e.g., ~205 px in a 256 canvas). Optional short descriptive term instead of an unfamiliar extension (e.g., "scene" for .scn); system scales it and uppercases it.
