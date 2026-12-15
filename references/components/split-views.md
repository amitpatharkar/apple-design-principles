# Split views

Source: Apple Human Interface Guidelines (paraphrased).

- Adjacent panes showing several hierarchy levels (primary → secondary → optional tertiary), commonly a sidebar for navigation; occasionally panes supplementing a main canvas (navigator, notes, inspector).
- Keep the selection highlighted in each pane along the path; allow drag and drop between panes.
- iOS: use in regular width, not compact. iPadOS: two or three vertical panes; design for narrow, compact and intermediate widths with logical navigation between panes (NavigationSplitView, UISplitViewController).
- macOS: vertical, horizontal, or mixed panes with draggable dividers; sensible min/max pane sizes so dividers never vanish; let people hide panes (e.g., to focus on editing) with several ways to restore (toolbar button, menu command + shortcut); prefer the thin 1 pt divider (thicker only if strong row lines make it hard to see).
- tvOS: good for filtering (category in primary, results in secondary); default one-third/two-thirds or half/half; one overall title above (not per pane); center the title for collections, place it above the primary pane when the secondary shows one main item.
- (visionOS/watchOS split view specifics skipped.)
