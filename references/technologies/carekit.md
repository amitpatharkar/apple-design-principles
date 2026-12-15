# CareKit

Source: Apple Human Interface Guidelines (paraphrased).

- Apps for chronic conditions, recovery, wellness goals. CareKit UI (prebuilt views) + CareKit Store (on-device database of patients, plans, tasks, contacts), synchronized.
- Privacy: clear privacy policy URL required; permission for system data; protect all data.
- HealthKit: request access in context (e.g., when logging weight), re-request when needed since permissions change; add concise purpose text to the standard permission screen (no imitation screens); sharing is managed only via the system privacy settings.
- Motion data (activity type, steps, pace, stairs) and photos (e.g., healing progress) with permission; ResearchKit surveys/tasks/charts and informed consent can be included.
- Views: tasks (medications, therapy, symptom logging), charts (progress), contacts (call, message, email, map). A view = header (text, symbol, disclosure, optional separator) + vertical content stack; layout constraints handled for you. Use each category for its intended purpose.
- Task info: title and schedule required; instructions and group ID optional. Task styles: simple (one step; completion fills the button with a checkmark or custom image), instructions (one step + extra text), log (record events with timestamps), checklist (multistep with descriptions and per-item buttons + instructions), grid (compact multistep with short button titles; customizable collection view).
- Color can categorize (e.g., medications vs activity) but never alone; accurate yet simple wording (familiar product names; drop redundant words); add images/videos for complex tasks.
- Charts: bar, scatter, line with title/subtitle, axis markers, data; highlight narratives/correlations (adherence vs symptoms); short labels without repetition (units on the axis); distinct contrasting colors, not shades of one; legends when needed; clear time units; consolidate large data sets; offset/restructure when values differ hugely.
- Contacts: simple and detailed styles; color can categorize team members.
- Notifications: keep minimal (task reminders, caregiver messages, badges).
