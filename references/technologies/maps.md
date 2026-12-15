# Maps (watchOS section skipped)

Source: Apple Human Interface Guidelines (paraphrased).

- Familiar zoom/pan/rotate; annotations, overlays, routes; standard, satellite, or hybrid views. Keep maps interactive; avoid noninteractive elements covering them.
- Emphasis style: default (full saturation; matches Apple Maps, good for standard maps) or muted (desaturated, lets rich custom content stand out).
- Search plus category filters; distinct selection styling (outline, color change); cluster nearby points into one pin that expands on zoom.
- Apple logo and legal link must not be permanently covered: about 7 pt side padding and 10 pt top/bottom padding from map edges and controls; keep them fixed to the map; place 10 pt above the lowest resting position of movable custom UI (e.g., bottom card). Not shown on maps smaller than 200×100 px.
- Annotations: match app style (default red marker with white pin; change tint, or icon to image or a 2–3 character string). Make Apple map features (POIs, territories, physical features) independently selectable with custom appearance/info where relevant.
- Overlays: above roads (default; below buildings/trees, area still readable) or above labels (hides everything beneath — abstract or hide irrelevant areas).
- Custom controls need contrast with the map (thin stroke, light shadow, or blend modes).
- Place cards (hours, phone, address): shown in-map when people select your places or Apple features. Styles: automatic (by map size); callout — full (rich; popover on iPadOS/macOS, sheet on iOS) or compact (space-saving), default automatic callout; caption ("Open in Apple Maps" link); sheet. Pick by map context (compact for small maps with many pins); test across devices/window sizes (min width for full callouts); avoid duplicating info your UI already shows; offset the card so the location stays visible.
- Place cards outside a map (lists, store locators): must include a map in the card; signal tappability with location cues (name + address + details button, or pin icon with name).
- Indoor maps (venues): progressive detail by zoom (rooms/buildings always; stores, restrooms when zoomed in); color plus icons to differentiate areas; concise numeric floor picker for multiple levels; dimmed, distinctly colored surroundings for context; routing to/from nearby transit and parking, with option to hand off to Apple Maps; limit scrolling outside the venue (keep part visible, adjust by zoom); style it like your app, not like Apple Maps (Indoor Mapping Data Format).
