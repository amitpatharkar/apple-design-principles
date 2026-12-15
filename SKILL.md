---
name: "apple-design-principles"
description: Design or review interfaces for Apple platforms (iOS, iPadOS, macOS, tvOS, iPhone Duo, games) following Apple's Human Interface Guidelines. Use when the user asks for Apple-style, HIG-compliant, iPhone/iPad/Mac/Apple TV UI, SwiftUI/UIKit/AppKit screens, or Apple technology integrations (Apple Pay, Wallet, Siri, widgets, Live Activities, Sign in with Apple, Game Center, HealthKit, etc.).
---

# Apple design principles (Human Interface Guidelines)

All reference content is paraphrased from Apple's Human Interface Guidelines on developer.apple.com (read page by page, December 2026). Nothing is invented: if a value is not in a reference file, do not make one up. Point to Apple Design Resources or the live HIG page instead.

## Step 1: Detect what this project actually uses (mandatory)

Load only the guidance that applies. Never apply guidance for a feature the project doesn't have. For example, don't apply game rules to a non-game app, and don't apply Wallet rules if there are no passes.

1. Run the detector on the project, adding a one-line summary of the task:
   ```bash
   python3 <skill-dir>/scripts/detect_features.py <project-root> --text "<what the user asked to build or change>"
   ```
   If there is no codebase (a pure design request), run it with `--text` only.
2. It prints four groups:
   - **PLATFORMS**: the target devices.
   - **CORE**: files that always apply.
   - **PLATFORM EXTRAS**: components and inputs that come with each detected platform.
   - **DETECTED FEATURES**: each with the evidence (the file and the matched term).
3. Sanity-check the result before reading anything:
   - Drop a detected feature if its evidence is incidental. Examples: the word "search" inside a library's README, "graph" meaning a data structure, or "account" in an unrelated variable name.
   - Add a feature the user's request clearly needs even if the code doesn't have it yet. Example: "add Apple Pay checkout" → `technologies/apple-pay.md`.
   - If PLATFORMS is UNKNOWN, infer it from the request. For a web project, use `ios.md` for phone layouts and `macos.md` for desktop. If it's still unclear, ask which devices it targets.
4. For every screen you design or change, also load the **component files for the elements that screen actually contains** (buttons, sheets, lists, and so on) from the index below. Don't load components the screen doesn't use.
5. State the scope in one short line before designing. Example: "Applying: iOS, core foundations, tab bars, search, Sign in with Apple." This lets the user correct the scope.

Do not read or cite any reference file outside that set. When a rule changes by platform, follow only the detected platforms' rules.

## Step 2: Design using the loaded references

- Start from `principles.md`: purpose, agency, responsibility, familiarity, flexibility, simplicity, craft, delight.
- Prefer system components, system fonts (text styles and Dynamic Type), semantic and system colors, SF Symbols, and standard materials. Customize only where the brand needs it, and follow `foundations/branding.md`.
- Apply the exact values given in the loaded files: minimum hit targets, contrast ratios, image sizes, text limits, button minimums, and so on.
- Colors: use semantic or system color names, not hardcoded hex values. Apple says system color values vary by release and appearance, so get exact values from the platform APIs or Apple Design Resources.
- Accessibility is part of every design: contrast, Dynamic Type, VoiceOver labels, Reduce Motion, and the hit-target minimums from `foundations/accessibility.md`.
- For Apple technologies with branded buttons, follow that file's button, label and logo rules exactly. This covers Apple Pay, Sign in with Apple, Wallet, Tap to Pay, ID verification, Apple Health and HomeKit. Never draw Apple logos; use the official artwork.

## Step 3: Review checklist (run against the loaded files only)

- Platform conventions: the navigation pattern and control placement match the detected platforms.
- Layout respects safe areas and adapts to size classes, orientation, window resizing and the text sizes in the platform file.
- Light and dark appearance both work; contrast meets the accessibility file.
- Every detected technology's rules are met: permissions, wording, terminology and asset specs.
- Wording follows `foundations/writing.md`, and Apple trademark wording rules where a technology file states them.

## Reference index (`references/`)

Load files only as Step 1 decides.

- **platforms/**: games, ios, ipados, iphone-duo, macos, tvos
- **foundations/**: accessibility, app-icons, branding, color, dark-mode, icons, images, inclusion, layout, materials, motion, privacy, right-to-left, sf-symbols, typography, writing
- **patterns/**: charting-data, collaboration-and-sharing, drag-and-drop, entering-data, feedback, file-management, going-full-screen, launching, live-viewing-apps, loading, managing-accounts, managing-notifications, modality, multitasking, offering-help, onboarding, playing-audio, playing-haptics, playing-video, printing, ratings-and-reviews, searching, settings, undo-and-redo
- **components/**: action-sheets, activity-views, alerts, app-shortcuts, boxes, buttons, charts-component, collections, color-wells, column-views, combo-boxes, context-menus, controls, digit-entry-views, disclosure-controls, dock-menus, edit-menus, gauges, home-screen-quick-actions, image-views, image-wells, labels, lists-and-tables, live-activities, lockups, menus, notifications, outline-views, page-controls, panels, path-controls, pickers, pop-up-buttons, popovers, progress-indicators, pull-down-buttons, rating-indicators, scroll-views, search-fields, segmented-controls, sheets, sidebars, sliders, snippets, split-views, status-bars, steppers, tab-bars, tab-views, text-fields, text-views, the-menu-bar, toggles, token-fields, toolbars, top-shelf, virtual-keyboards, web-views, widgets, windows
- **inputs/**: action-button, apple-pencil-and-scribble, camera-control, focus-and-selection, game-controls, gestures, gyroscope-and-accelerometer, keyboards, nearby-interactions, pointing-devices, remotes
- **technologies/**: airplay, app-clips, apple-in-app-purchase, apple-pay, augmented-reality, carekit, carplay, game-center, generative-ai, healthkit, homekit, icloud, id-verifier, imessage-apps-and-stickers, live-photos, mac-catalyst, machine-learning, maps, nfc, photo-editing-extensions, researchkit, shareplay, shazamkit, sign-in-with-apple, siri, tap-to-pay-on-iphone, voiceover, wallet
`principles.md` sits at the top level of `references/`.

## Coverage and gaps

- **Covered:** every Human Interface Guidelines page under Getting started, Foundations, Patterns, Components, Inputs and Technologies, as read in December 2026.
- **Deliberately out of scope:** pages and sections only about Apple Watch (watchOS) or Apple Vision Pro (visionOS).
  - Whole pages skipped: watchOS and visionOS platform pages, Immersive experiences, Workouts, Always On, Digital Crown, Eyes, Ornaments, Activity rings, Complications and Watch faces.
  - Sections skipped within pages: watchOS and visionOS platform notes.
- **Small leftovers not captured:** a few tails of long pages, such as App Clip Code color and print customization details.
- **For anything outside this skill** (exact system color values, templates, fonts, symbol files), use Apple Design Resources or the live HIG page at developer.apple.com/design/human-interface-guidelines.
