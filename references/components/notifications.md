# Notifications

Source: Apple Human Interface Guidelines (paraphrased).

- Timely, high-value, glanceable; consent required first; people tune styles and delivery in settings.
- Styles: banners/views on Lock Screen, Home Screen/Home View, desktop; app icon badges; Notification Center items. Communication notifications show contact images/group names instead of app icon.
- Concise and informative; never repeat notifications about the same thing; don't instruct people to do tasks in the app (offer actions instead); errors belong in alerts, not notifications.
- In the foreground, don't notify — integrate the info subtly (badge increment, insert new item into the current list).
- No sensitive/private data.
- Title: short, informative (headline, event name, subject), title case, no ending punctuation; if only a generic title is possible, let the system show the app name. Body: complete sentences, sentence case, punctuation, no manual truncation. Hidden-preview fallback text: short generic description of the kind of content (sentence case). Don't include app name/icon (system shows them).
- Optional sound: short, distinctive, professionally made (or system sound); never the only carrier of meaning; vibration can't be specified programmatically.
- Actions: up to four buttons in the expanded detail view for common time-saving tasks; short title-case result-describing labels, no app name, localization-friendly; no "open app" action; prefer nondestructive (mark destructive ones and give context); simple SF Symbol icon per action (shown trailing).
- Badges: only unread-notification counts (not weather, dates, prices, scores); never the only signal for important info (people can disable badges); update promptly when notifications are read (setting to zero clears Notification Center entries); never fake a badge-like element.
- watchOS: short look (brief, discreet, no sensitive title) and long look (scrollable; static and preferably dynamic interfaces — static bundled as fallback; system sash with app icon/name, customizable color or blurred; content background transparent by default, or white at 18% opacity to match system, or brand color; up to four custom actions plus system Dismiss). Double tap triggers the first nondestructive action — put the most common action first.
