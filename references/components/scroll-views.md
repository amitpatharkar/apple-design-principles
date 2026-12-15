# Scroll views (updated 2026-06-08)

Source: Apple Human Interface Guidelines (paraphrased).

- Invisible container; translucent indicator appears while scrolling showing position (beginning/middle/end).
- Support standard scroll gestures and keyboard shortcuts; custom scrolling must keep elastic indicator behavior.
- Signal scrollability (partially visible content at the edge).
- Don't nest same-direction scroll views (cross-direction is fine).
- Page-by-page scrolling where it fits (page = view size, optionally minus an overlap unit like a line; PagingScrollTargetBehavior).
- Auto-scroll only to keep relevant content in view (found search result, typing at an off-screen insertion point, extending a selection past the edge, acting on an off-screen selection) — only as far as needed.
- Zoom: sensible min/max scale.
- Scroll edge effects (iOS, iPadOS, macOS): separate floating bars from scrolling content; automatic style preferred (more opaque for busy top toolbars, text outside glass controls, pinned table headers); soft style needs legibility testing; hard style available; only where scrolling content sits behind floating UI (not decoration, not a dimming overlay); one per view — split view panes may each have one, consistent heights.
- iOS/iPadOS: show a page control in paging mode and then hide the same-axis scroll indicator.
- macOS: "scroll bars"; small/mini scroll bars in tight panels with all controls at matching size.
- tvOS: no indicators; system scrolls to keep focused items visible. (visionOS indicator/Look to Scroll and watchOS specifics skipped.)
