# Charts (component)

Source: Apple Human Interface Guidelines (paraphrased).

- Anatomy: marks (bar, line, point… a mark plots one value), plot area, scales (map values to position/color/height), axes with ticks and grid lines, labels, accessibility labels, titles/subtitles/annotations, legends (for non-positional encodings like color/shape).
- Bars: compare categories, parts of a whole, or per-period totals. Lines: change over time; slope shows magnitude/trend. Points: individual values, relationships between two properties, outliers and clusters. Combine (points on a line) when it clarifies.
- Axis range fixed when bounds are meaningful (battery 0–100%), dynamic when data varies widely (fill the plot). Bar charts usually start at zero; don't force zero when it hides meaningful differences (e.g., heart rate). Familiar tick sequences (0, 5, 10). Tune grid density/weight to the use (interactive charts: fewer, lighter lines).
- Descriptions explain purpose before details (important for VoiceOver and cognitive accessibility); summarize the main message in title/subtitle.
- Hierarchy: data most prominent; axes/descriptions supportive. Compact widths: maximize plot width, short vertical-axis labels, units in the title, long labels inside the plot if not obscuring.
- Accessibility: labels for components, Audio Graphs (tones for values/trend plus summaries); interaction optional — never required for critical info (scrub to reveal values); enlarge hit area to the whole plot for scrubbing; keyboard/Switch Control navigation via a logical path (e.g., along the x-axis) or by subsets for large datasets; announce changes (accessibility notifications) beyond animation.
- Align the chart's leading edge with surrounding views (grid labels on trailing side; Y axis on trailing side; tick to anchor stray labels).
- Color: never sole differentiator — add shapes/patterns (e.g., different point shapes for two related series); separators between adjacent colored segments in stacked bars.
- Swift Charts gives default Audio Graphs and per-mark accessibility elements; customize title/summary; without Audio Graphs describe type, axes and bounds. Charts often need labels per important/interactive element or per group; a tiny chart in a button can use one summary label.
