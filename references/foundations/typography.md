# Typography (full page read; updated 2025-12-16)

Source: Apple Human Interface Guidelines (paraphrased).

- Default/min sizes (see earlier). Test legibility per platform (e.g., game text); fix with larger size, more contrast, background shapes, or system fonts. Avoid Ultralight/Thin/Light.
- Hierarchy through weight, size, color — preserved at every text size; few typefaces; when text grows, scale what matters (content, game dialog) more than chrome (tab titles, transient numbers).
- System fonts: SF family (SF Pro, SF Compact, SF Arabic, SF Armenian, SF Georgian, SF Hebrew, SF Mono; rounded variants of most) and New York serif; variable fonts with dynamic optical sizes (no need to pick Text/Display cuts unless your design tool lacks variable support); weights Ultralight–Black; SF widths including Condensed and Expanded; SF Symbols match weights.
- Text styles = weight + size + leading per Dynamic Type size; scale with Larger Text. Use them; modify with symbolic traits (bold for an extra level; loose leading for wide columns/long passages; tight leading for height-limited rows — but not for 3+ lines).
- Developer: access system fonts via Font.Design (.default, .serif for New York…) — don't embed system fonts.
- Mockups: system font adjusts tracking automatically in apps; in mockups you may need to set tracking manually (tables below).
- Custom fonts: legible at recommended minimums; must support Dynamic Type and Bold Text like system fonts (Unity plug-ins or in-game text size options).
- Dynamic Type (iOS, iPadOS, tvOS, visionOS, watchOS; not macOS): test with Larger Accessibility Text Sizes; scale meaningful icons with text (SF Symbols do automatically); minimize truncation — show as much at the largest accessibility size as at the largest standard size, don't truncate in scrolling regions unless a detail view shows the rest (use as many lines as needed); at large sizes switch to stacked layouts (text above secondary items like glyphs/timestamps) and fewer columns (isAccessibilityCategory); keep primary elements near the top regardless of size.
- Platform fonts: iOS/iPadOS SF Pro (+NY); macOS SF Pro (NY only via Mac Catalyst), no Dynamic Type — use AppKit dynamic system font variants to match standard controls: controlContentFont, labelFont, menuFont, menuBarFont, messageFont, paletteFont, titleBarFont, toolTipsFont, userFont (document text), userFixedPitchFont (monospaced document text), boldSystemFont, systemFont (all "ofSize:"); tvOS SF Pro (+NY); visionOS SF Pro (NY requires specifying styles), bolder body/title styles plus Extra Large Title 1 and 2 for editorial layouts, prefer 2D text, test at different scales, white text default on glass, bold (not shadows) for text without background, billboard labels to face the viewer; watchOS SF Compact (+NY), complications use SF Compact Rounded.
- Emphasized variants via symbolic traits (SwiftUI .bold(), UIKit traitBold): medium/semibold/bold/heavy per style.

### iOS/iPadOS text styles at Large (default) — weight, size/leading pt, emphasized weight
Large Title Regular 34/41 Bold · Title 1 Regular 28/34 Bold · Title 2 Regular 22/28 Bold · Title 3 Regular 20/25 Semibold · Headline Semibold 17/22 Semibold · Body Regular 17/22 Semibold · Callout Regular 16/21 Semibold · Subhead Regular 15/20 Semibold · Footnote Regular 13/18 Semibold · Caption 1 Regular 12/16 Semibold · Caption 2 Regular 11/13 Semibold.
Range: xSmall (Body 14/19) … AX5; AX1 example: Large Title 44/52, Body 28/34, Caption 2 20/25. Sizes listed for 144 ppi @2x / 216 ppi @3x.

### macOS text styles (fixed) — weight, size/line height pt, emphasized
Large Title Regular 26/32 Bold · Title 1 Regular 22/26 Bold · Title 2 Regular 17/22 Bold · Title 3 Regular 15/20 Semibold · Headline Bold 13/16 Heavy · Body Regular 13/16 Semibold · Callout Regular 12/15 Semibold · Subheadline Regular 11/14 Semibold · Footnote Regular 10/13 Semibold · Caption 1 Regular 10/13 Medium · Caption 2 Medium 10/13 Semibold.

### tvOS text styles — weight, size/leading pt, emphasized
Title 1 Medium 76/96 Bold · Title 2 Medium 57/66 Bold · Title 3 Medium 48/56 Bold · Headline Medium 38/46 Bold · Subtitle 1 Regular 38/46 Medium · Callout Medium 31/38 Bold · Body Medium 29/36 Bold · Caption 1 Medium 25/32 Bold · Caption 2 Medium 23/30 Bold.

### Tracking (SF Pro; iOS, iPadOS, visionOS, macOS, tvOS share the curve) — selected sizes, 1/1000 em (points)
6 +41 (+0.24) · 9 +19 (+0.17) · 11 +6 (+0.06) · 12 0 · 13 −6 (−0.08) · 15 −16 (−0.23) · 17 −26 (−0.43) · 20 −23 (−0.45) · 22 −12 (−0.26) · 24 +3 (+0.07) · 28 +14 (+0.38) · 34 +12 (+0.40) · 40 +10 (+0.37) · 48 +8 (+0.35) · 60 +4 (+0.26) · 72 +2 (+0.14) · 80+ 0. Full tables (also SF Pro Rounded, New York, SF Compact for watch) are on Apple's Typography page.
