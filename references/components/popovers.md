# Popovers (iOS, iPadOS, macOS, visionOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Transient view above content from a tapped/clicked control; small amounts of info or a few related tasks (e.g., quick edits to an event), saves space vs. sidebars/panels.
- Arrow points straight at its source; don't cover the source or essential content.
- Close/Cancel/Done only when they clarify (e.g., save vs. discard); otherwise closes on outside tap or selection — stay open for multi-selection until dismissed.
- Auto-closing nonmodal popovers must save work; discard only via explicit Cancel.
- One popover at a time, never cascading; nothing on top except alerts; one tap should close one and open another (multiple bar buttons).
- Size to content; animate size changes between condensed/expanded so it doesn't look replaced.
- Help docs refer to the task/control, not the word "popover". Never use popovers for warnings (use alerts).
- iOS/iPadOS: not in compact widths — use a sheet/full-screen modal there.
- macOS: popovers can detach into panels by dragging; keep the detached look close to the original.
