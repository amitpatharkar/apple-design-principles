# Sheets (updated 2026-03-24)

Source: Apple Human Interface Guidelines (paraphrased).

- Scoped task tied to the current context (supply info for an action, attach a file, choose a save location), then return to the parent.
- Always modal on macOS, tvOS, visionOS, watchOS; iOS/iPadOS sheets may be nonmodal (e.g., a formatting sheet that stays open while people keep selecting text).
- Buttons: Cancel/Close dismisses without saving; Done finishes or saves; Back goes to a previous step (doesn't dismiss).
- Complex/long flows → full-screen modal (iOS/iPadOS), a new window or full screen (macOS).
- One sheet at a time from the main UI; close the first before showing another (can reopen it after).
- Nonmodal supplementary tools: nonmodal sheet (iOS/iPadOS), panel (macOS), split view (visionOS).
- Always pair Done with Cancel or Back (never Done only); never show Cancel, Done and Back together.
- iOS/iPadOS: single-view sheet — Cancel at leading edge of top toolbar, Done at trailing edge. Multistep — first step: Cancel leading, Done trailing (inactive until complete); later steps use Back leading (placement varies per step). Detents: large (full) always; medium (~half) for progressive disclosure (e.g., share-type sheets); full-height only for creation tasks like composing. Show a grabber on resizable sheets (tap cycles detents; works with VoiceOver). Swipe down to dismiss; if unsaved changes, confirm with an action sheet. iPadOS: prefer page or form sheet presentation styles (centered over dimmed background).
- macOS: card with rounded corners over a dimmed parent window; reasonable default size (resizable when expansion helps); people can still use other app windows before dismissing (parent and its document panels come forward); for repeated input-and-observe tasks (find and replace) use a panel.
- watchOS: full-screen, semitransparent blurred over content; only for modal tasks needing custom title/content (else alert/action sheet); brief and occasional, not for navigation; if relabeling the dismiss control prefer an SF Symbol, never something that looks like a title or hierarchical back. (visionOS skipped.)
