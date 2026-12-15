# Lists and tables

Source: Apple Human Interface Guidelines (paraphrased).

- Rows in one or more columns; groups/hierarchies; selecting, adding, deleting, reordering; Settings-style hierarchical lists; tables in split views; sortable multicolumn tables for productivity.
- Best for text; widely varying sizes or many images → collection.
- Allow editing/reordering where sensible (iOS/iPadOS need edit mode to select).
- Selection feedback: navigation lists keep the selected row highlighted; option lists flash a highlight then show a checkmark.
- Short row text; for long content show titles and open details in a separate view; for narrow/resizable tables consider middle truncation to keep start and end.
- Multicolumn headings: nouns/short noun phrases, title case, no ending punctuation; single-column tables without headings need a label/header for context.
- Styles per platform/data: grouped (iOS/iPadOS headers/footers/spacing), bordered with alternating rows (macOS), elliptical (watchOS). Built-in row content configurations (UIListContentConfiguration).
- iOS/iPadOS/visionOS: info (detail disclosure) button only shows details — use a disclosure indicator to drill down; don't add an alphabetical index to tables with trailing controls (conflicts).
- macOS: click column heading to sort (again reverses); resizable columns; alternating row colors for wide tables; hierarchical data → outline view.
- tvOS: focused rows enlarge and may round corners — check adjacent images; don't pre-mask corners.
- (watchOS list specifics skipped.)
