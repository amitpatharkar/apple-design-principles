# Wallet (watchOS section skipped; not on tvOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Stores payment cards, IDs, transit, tickets, keys; supports Apple Pay, order tracking, identity verification.
- Passes:
  - Offer one-tap add when an action creates a pass; background adding after one-time authorization for frequent predictable actions (e.g., flight check-in; Wallet notifies); custom review view with Add to Apple Wallet button optional.
  - Passes created elsewhere (web, other device): suggest adding once on next app open; don't ask again if declined.
  - Add related passes as a group (multi-leg flights, ticket sets).
  - Show Add to Apple Wallet button wherever pass info appears if not already in Wallet (badge for email/web); offer "View in Wallet" link when it is.
  - Set expiration, relevant date, voided correctly (Wallet hides expired passes); get permission before deleting passes (setting for manual vs automatic removal, or alert).
  - Provide time/place relevance so the system surfaces passes on the Lock Screen (and Live Activities for event tickets).
  - Keep passes updated (delays, gate changes); change messages (per field) only for time-critical updates, never marketing.
- Anatomy: pass fields (layout) plus semantic tags (meaning; enable surfacing and featured actions like directions; required for poster event and semantic boarding passes — still include fields for older iOS). Supplemental sheets from the front; back for rarely needed info (legal). Field areas: logo/logo text and header (visible when collapsed), primary (most important), secondary/auxiliary, footer (category like Family/Annual), back fields.
- Design: native Wallet look, not a copy of the physical card; use Pass Designer (templates for boarding passes, coupons, event tickets, store cards, generic and poster generic); works on all devices (watch shows less; don't put essentials in elements that may not appear; no padding in images); uncluttered front, essentials (date, balance) in header; brand colors, images, full-art backgrounds for recognition; text contrast against solid and image backgrounds; device-neutral wording.
- Styles: boarding (travel; semantic tags for airline, fields for others); coupon; event ticket (single or season; poster style with full art, or non-poster with background and thumbnail); store card (loyalty, gift, balance); poster generic (full background, flexible); generic (memberships, claim tickets).
- Images (PNG @2x and @3x): visual content only — no embedded text or barcodes (use fields and Pass Designer/APIs); small file sizes; pass icon required.
  - logo.png: 50 pt high, 50–160 pt wide (field-based passes); avoid inner drop shadows.
  - primaryLogo.png: 30 pt high, 30–126 pt wide (airline boarding, poster event, poster generic).
  - secondaryLogo.png: 12 pt high, 12–135 pt wide (poster event, bottom trailing).
  - icon.png: 38×38 pt, square, system rounds corners (Lock Screen, Mail, Wallet).
  - strip.png: 375×144 pt (coupon, store card); keep areas behind text clear, key visuals toward bottom/trailing, no text.
  - thumbnail.png: 60–90 pt wide, 90 pt high (event, generic); rounded corners, transparent PNG.
  - background.png: 343×503 pt (non-poster event; shown blurred).
  - artwork.png: 358×448 pt (poster event and poster generic; unblurred; keep content in safe area — material strip covers bottom; account for barcode).
  - footer.png: 268×15 pt (airline boarding only).
- Order tracking (iOS 17+): Wallet dashboard of active/completed orders with item and fulfillment detail (Wallet Orders schema — supply as much as possible).
  - Auto-add after Apple Pay; Track with Apple Wallet button on confirmation/status pages or emails (re-adding opens the existing order).
  - Show order immediately even if details pending (status description to check back later); update fulfillment promptly (statuses: placed, processing, ready for pickup, picked up, out for delivery, delivered, issue, canceled; system can notify).
  - Logo 300×300 px PNG/JPEG, opaque background; product images 300×300 px, plain opaque backgrounds, no lifestyle shots.
  - Brief, approachable, localized text; prices match confirmed total.
  - Universal link to order management; clear line items (name, price, image), fulfillments list only their items; optional PDF receipts; prioritized list of your apps for links; avoid duplicate notifications; multiple contact methods (website required; Messages for Business, phone, email, support page).
  - Tracking: ETA, direct carrier link plus tracking number, pickup barcode in Wallet, clear receive/pickup instructions; keep fulfillment screen focused on tracking; carrier name if known (else default "Track Shipment"); granular statuses (on the way, out for delivery, delivered) if known, else "shipped"; status text accurate, on-brand; Issue/Canceled explain why and what to do.
- Identity verification (iOS 16+; Apple doesn't see IDs; app receives encrypted data): show Verify with Wallet button only when the device supports the request, with a fallback method; ask only at the moment it's needed (not at account creation); purpose string — brief complete sentence, sentence case, active voice, period, stating the legal/business reason; request minimum data (age threshold not birth date); state whether and how long data is kept (system explains in sheet). Button labels: Verify Age, Verify Identity, Continue (part of a longer flow needing other data), Verify with Wallet-style general label when others don't fit; multiline variants automatic; always white text on black, optional light outline for dark backgrounds; adjustable corner radius.
