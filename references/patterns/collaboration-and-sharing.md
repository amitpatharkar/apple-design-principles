# Collaboration and sharing

Source: Apple Human Interface Guidelines (paraphrased).

- Use system sharing: share sheet / sharing popover and Messages (drop a document into a conversation). Collaboration button shows collaborators, communication (Messages/FaceTime), custom items, and a manage button; Messages notifications for mentions, edits, joins/leaves. Works with CloudKit, iCloud Drive, or custom backends (custom needs universal links). SharePlay for real-time shared activities.
- Share button in an easy spot like the toolbar (SwiftUI ShareLink).
- Customize the share sheet to offer the sharing types you support, including "send copy" (CloudKit: pass file + collaboration object; iCloud Drive: default; custom: include a file or plain-text representation).
- Short permission summaries (e.g., who can edit) appear on the options button; keep custom options few and grouped (who can access, edit vs read, can others invite).
- Show the Collaboration button prominently once collaboration starts, next to Share.
- Custom popover items only if essential (e.g., recent-updates summary).
- Optionally rename "Manage Shared File"; CloudKit supplies the management view, otherwise build one.
- Post collaboration events (content changes, membership changes, mentions) to Messages with a universal link (SWHighlightEvent).
- Not on tvOS. watchOS uses ShareLink. (visionOS details skipped.)
