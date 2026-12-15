# Tab bars (updated 2026-06-08)

Source: Apple Human Interface Guidelines (paraphrased).

- Navigate top-level sections, preserving each section's navigation state. Not for actions (use toolbars).
- Keep visible across sections (except under temporary modals).
- Appropriate number of tabs (fewer is easier); complex structures → sidebar or adaptable tab bar. Avoid overflow (iOS/iPadOS trailing More tab hides content).
- Never disable or hide tabs; if a section is empty, explain why.
- Short labels (single words); SF Symbols icons (filled preferred); compact = icon above label, regular = side by side; custom icon sizes in Apple Design Resources.
- Badges (red oval, white number or "!") only for critical new info.
- Don't color tab labels like colorful content (monochrome or clearly distinct accent).
- Not on watchOS.
- iOS: floats at the bottom on Liquid Glass; optional bottom accessory (e.g., mini player) — tab bar can minimize on scroll with the accessory inline, restored by tapping a tab or scrolling to top (TabBarMinimizeBehavior); dedicated search tab at the trailing end.
- iPadOS: near the top; fixed (tabBarOnly) or convertible to a sidebar (sidebarAdaptable); prefer tab bar, offer conversion for complex apps; let people customize tabs (add favorites, remove), default ≤ 5 tabs for continuity between compact and regular.
- tvOS: customizable (background tint/color/image, fonts incl. selected font, selected/unselected tints, icon buttons like settings/search); translucent with only the selected tab opaque, selected gets a shadow when focused; height 68 pt, top edge 46 pt from screen top (fixed); overflow fades at edges; tab bar scrolls away for single-view tabs but stays pinned for split views; Menu returns focus to the tab bar; live-viewing apps order tabs: live, recorded/DVR, other.
- (visionOS vertical tab bar skipped.)
