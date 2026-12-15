# Toolbars (updated 2025-12-16; includes former navigation bar guidance)

Source: Apple Human Interface Guidelines (paraphrased).

- Top or bottom bar of grouped controls: view title, navigation (back/forward, search), actions (buttons, menus). Tab bars are for switching app areas, not actions.
- Don't overcrowd; decide which items overflow at narrow widths. macOS/iPadOS add an overflow menu automatically — never add one yourself or design layouts that overflow by default.
- A More menu for lower-priority extra actions, only if truly needed.
- iPadOS/macOS: allow customization for apps with many/advanced tools or long sessions.
- Minimize custom bar backgrounds and tinted controls (they fight the system glass); let content color the bar and use a scroll edge effect style to separate it. Don't color labels like colorful content (keep monochrome).
- Standard components have corner radii concentric with the bar; custom ones must match that concentricity.
- May hide toolbars contextually for distraction-free modes, with reliable ways back.
- Titles: useful per window (can be empty if redundant — e.g., the first line of content suffices; separate windows get distinct titles); never the app name; a word or short phrase under ~15 characters.
- Navigation: standard Back and Close buttons with standard symbols, not "Back"/"Close" text; custom versions must look/behave the same and be consistent.
- Actions support main tasks; meaning must be obvious; symbols over text except where no good symbol exists (e.g., edit); system symbols without borders (the group provides a container; states handled by system). Key action (Done, Submit) uses the prominent style — only one, on the trailing side.
- Groupings: leading edge (back, sidebar toggle, title, optional document menu with duplicate/rename/move/export — not customizable); center (common controls, title if not leading; customizable; collapses into overflow); trailing edge (always-visible important items, inspector toggles, optional search, More menu, primary action). Group by function/frequency; navigation and critical actions (Done, Close, Save) in their own distinct sections; consistent across platforms; ideally ≤ 3 groups; separate text-labeled buttons with fixed space so labels don't merge or look combined with adjacent symbols.
- iOS: only essential items, plus a More menu; large titles that collapse to standard on scroll and return at the top (prefersLargeTitles).
- iPadOS: a toolbar and tab bar can share the top row.
- macOS: toolbar lives in the window frame below or merged with the title bar; titles may be inline; no bezels on items; every toolbar command must also be in the menu bar (not vice versa).
- watchOS: toolbar buttons in top corners or bottom stay visible over scrolling content; a scrolling primary-action button hidden above content suits an important but secondary action (e.g., compose at top of a list). (visionOS skipped.)
