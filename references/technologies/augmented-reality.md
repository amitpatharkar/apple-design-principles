# Augmented reality (ARKit; iOS/iPadOS guidance)

Source: Apple Human Interface Guidelines (paraphrased).

- Offer AR only on capable devices: AR-first apps limited to ARKit devices; optional AR features simply hidden on unsupported devices (no errors).
- Use the full display for the world + virtual objects; minimal UI clutter.
- Convincing realism: detailed lifelike assets, correct scale on detected surfaces, environment lighting, camera grain, soft top-down shadows, update at 60 fps; prefer small/coarse reflective surfaces (reflections are approximations); use sound/haptics for contact and ambience; minimal text in the scene.
- Extra info/controls in screen space; persistent controls as indirect 2D controls reachable without regripping, translucent where possible.
- Expect varied environments (small spaces, no big flat surfaces) — state requirements up front, maybe offer environment-specific feature sets.
- Comfort: avoid long arm-extended holding (place objects at comfortable distances; short game levels with breaks); introduce movement gradually; safety — avoid encouraging rapid, sweeping, large motions.
- Coaching: use the system coaching view for initialization and relocalization; hide unrelated UI during coaching; custom coaching modeled on the system one.
- Placement: show when a surface is found with an indicator aligned to the plane; place immediately on tap and refine subtly later (nudge back onto surfaces); cues toward off-screen objects; don't align precisely to surface edges (they're approximate); use plane classification (floor for furniture, table for boards).
- Interactions: direct manipulation preferred (indirect controls when people move around); standard gestures (one-finger drag to move, two-finger rotate); simplify (move only on the supporting plane, rotate around one axis); accept gestures near small/distant objects; scaling only where it makes sense (fantasy yes; real-product previews no) and never to fake distance; test similar gestures (pinch vs rotate) for conflicts; physically plausible motion that stays attached to surfaces without jumping/vanishing; consider motion/proximity-driven behaviors (a character turning to look at you).
- Multiuser: maps merge automatically; people occlusion; let new participants join mid-session.
- Reference images/objects trigger content; on losing a detected image wait up to ~1 s before fading attached content; ≤ ~100 active reference images (swap sets by context, e.g., location); limit tracked images that need continuous position updates.
- Language: friendly, no jargon (avoid terms like tracking/feature points); suggest fixes plainly (more light, move around, move slower, point at textured surfaces); 3D hints in 3D contexts (2D overlays only if people don't respond); critical text in screen space, 3D text facing the viewer at constant size; indicator for "tap for more info".
- Interruptions: relocalization with coaching to return to the prior position; hide objects during relocalization; avoid leaving AR for non-AR tasks (embed options like changing upholstery); allow canceling/resetting relocalization; indicate when face tracking is lost for more than ~0.5 s with minimal text; always offer a reset.
- AR glyph (from Apple resources): only for launching ARKit experiences; only size/color changes; clear space ≥ 10% of glyph height. AR badges (full or glyph-only, unaltered) mark items viewable in AR, only when the app mixes AR and non-AR items; prefer the full badge, glyph-only for tight spaces.
