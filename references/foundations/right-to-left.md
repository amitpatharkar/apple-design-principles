# Right to left

Source: Apple Human Interface Guidelines (paraphrased).

- System frameworks flip standard UI automatically; fine-tune for currencies, numerals, math symbols.
- Text: align to the interface direction for 1–2 line blocks; paragraphs (3+ lines) align to their own language; all list items share one alignment, even if some are in another script.
- Numbers: Hebrew uses Western Arabic numerals; Arabic uses Western or Eastern depending on region — number-centric apps should pick per locale. Never reverse the digits within a number (phone, card numbers); do reverse the order of numerals along controls that show progress/counting (progress bars, sliders, ratings) and meaningful sequences — never mirror the glyphs themselves.
- Controls: flip progress controls (sliders, progress indicators) and their end glyphs; flip navigation in fixed order (back points right, next/previous); keep controls meaning a physical direction or pointing at a screen area unchanged.
- Balance scripts: Arabic/Hebrew (no capitals) can look small next to uppercase Latin — increase their size by about 2 pt.
- Images: don't flip photos/illustrations/artwork (changes meaning; legal risk) — make a new version if direction-dependent; reverse positions of images whose order is meaningful (chronological, alphabetical, favorites).
- Interface icons: SF Symbols include RTL and localized (Arabic, Hebrew, etc.) variants; custom symbols can declare directionality. Flip icons representing text/reading direction and forward/backward motion (e.g., speaker sound waves); localize icons that contain letters (signature, rich text, I-beam) or redesign without text; never flip logos or universal marks (checkmark); don't flip real-world objects (clocks; right-handed tools); for complex icons judge components separately — keep consistent elements like the negation slash, flip badges that represent flipped UI, rebalance badges that would look lopsided, keep a tool's handedness while flipping the base.
