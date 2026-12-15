# File management

Source: Apple Human Interface Guidelines (paraphrased).

- Document apps (create/edit/save) and system browsers (Finder on Mac; Files on iPhone, iPad, Vision Pro). No document browsing on watchOS/tvOS.
- New/Open via menus and keyboard shortcuts (iPadOS shortcut overlay when holding Command; macOS File menu); also an Add (+) button.
- Custom file browsers must respect the platform file system — start somewhere relevant but allow browsing everywhere.
- Saving: autosave periodically, on close and on app switch; no explicit save needed. Hide file extensions by default with an option to show them, reflected in all open/save UI.
- Quick Look: preview (and sometimes interact with) files your app can't open; build a Quick Look generator for your custom file types so Finder, Files, Spotlight can preview them.
- iOS/iPadOS 18+ document launcher (DocumentGroupLaunchScene): title card (app name + primary and secondary buttons — primary usually creates a document), background image, accessory images, and a file-browser sheet with optional custom toolbar controls. Background clearly distinct (solid, gradient, simple pattern); accessories can sit in front/behind for depth but never hide the name or buttons; don't overcrowd; test all sizes/orientations; only gentle looping animation (e.g., subtle breathing/swaying).
- File provider extension: show only documents relevant to the requesting context (plus dates, sizes, local/remote); let people pick export/move destinations and create subfolders; no extra top toolbar (the modal already has one).
- macOS: prefer the standard file browser; custom open UI should offer conveniences (open recent, filters, multi-select; rename the Open button to the task, e.g., Insert). Save UI lets people set name (default "Untitled"), location (sensible default), and format; optional accessory view with options in the Save dialog. Finder Sync extensions: sync-status badges, context menu items, toolbar buttons. If people disable autosave (Desktop & Dock "ask to keep changes"), show unsaved state (dot in the close button and next to the name in the Window menu) and prompt on close/quit/log out/restart; don't show that dot when autosave is on; "Edited" in the title bar is OK but remove it once saved.
