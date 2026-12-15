# Managing notifications

Source: Apple Human Interface Guidelines (paraphrased).

- Permission required before any notification; people can change it or silence everything in Settings (some government alerts excepted).
- Focus (sleep, work, driving…) filters alerts; scheduled summary delivery; people pick which contacts/apps break through. A delayed alert's notification is still available immediately.
- Communication notifications (calls, messages; adopt SiriKit intents — INSendMessageIntent) vs non-communication notifications, which need an interruption level:
  - Passive — view whenever (no override of summary, Focus, or Ring/Silent).
  - Active (default) — nice to know now (no overrides).
  - Time Sensitive — directly affects the person, needs attention now (overrides scheduled summary and breaks through Focus; not Ring/Silent).
  - Critical — urgent health/safety, very rare, usually agencies or health/home apps; overrides summary, Focus and Ring/Silent; requires an entitlement.
- Represent urgency honestly; Time Sensitive only for things happening now or within the hour — the system explains it on first use and periodically lets people turn it off.
- Marketing: only with explicit opt-in (your own alert/modal explaining content, clear opt in/out); never Time Sensitive; provide in-app settings to change notification choices.
- watchOS inherits iPhone settings; per-notification options by swiping left (mute an hour, turn off Time Sensitive).
