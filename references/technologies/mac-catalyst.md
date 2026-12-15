# Mac Catalyst (iPad app → Mac)

Source: Apple Human Interface Guidelines (paraphrased).

- Good candidates already support drag and drop, keyboard navigation/shortcuts, multitasking resizing, and multiple scenes (→ multiple windows). Poor fit if core features need gyroscope/accelerometer, rear camera, HealthKit, ARKit, or are mainly marking/handwriting/navigation.
- Gains automatically: pointer and keyboard focus, window management, toolbars, rich text editing with context menus, file management, menu bar menus, settings in system Settings; Mac-style split view, file browser, activity view, form sheet, contextual actions, color picker.
- Idiom: iPad idiom (default) scales UI to 77% (17 pt → 13 pt), less detail; Mac idiom renders at 100% with more detail and Mac-like controls and better performance but needs layout/text/image audit — use text styles not fixed sizes, separate Mac asset catalog, only appearance customizations that exist on both platforms.
- Navigation: replace tab bar with a sidebar split view (preferred, consistent with iPad) or a segmented control for flat hierarchies; list top-level items in the View menu; add Next/Previous buttons besides swipes.
- Inputs: tap → left/right click; touch-and-hold → click-and-hold; pan → click-drag; pinch and rotate map to trackpad pinch/rotate (both touches go to the view under the pointer).
- Make a macOS-style app icon.
- Layout: split single columns into multiple; use regular size classes and reflow side by side on resize; inspectors beside content instead of popovers; move controls into the window toolbar (and menus); top-down flow with key actions near the top; move edge/bottom buttons.
- Menus: every command in the menu bar; pop-up/pull-down menus and context menus convert automatically; add context menus wherever objects have relevant actions.
