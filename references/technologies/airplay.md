# AirPlay (iOS, iPadOS, macOS, tvOS, visionOS; not watchOS)

Source: Apple Human Interface Guidelines (paraphrased).

- Prefer the system media player (standard controls, chapters, subtitles, captions, AirPlay built in); custom players only if necessary.
- HLS playlists must include the full resolution range so streams look good on large TVs.
- Stream only content people expect (no background loops or in-app-only clips).
- Support both streaming and mirroring; support remote control events (Lock Screen, Siri, HomePod).
- Keep playing when the app backgrounds or the device locks; never start mirroring automatically.
- Don't interrupt other apps' playback unless starting immersive content (autoplaying/inline videos play locally only); keep the rest of the app usable during AirPlay and don't let other in-app videos interrupt the stream.
- Custom players: buttons that match system appearance/behavior with distinct states (starting, playing, unavailable); Apple-provided AirPlay symbols only; AirPlay control at the lower-right of the player (iOS/iPadOS 16+).
- Icon usage: black on light, white on dark, or a custom color matching other technology icons; position consistently with other technology icons (same container shapes if used); never use the icon or name inside interactive buttons; name beside or below the icon in your layout font, never the icon inside text or replacing the word; keep AirPlay less prominent than your app's identity.
- Naming: "AirPlay" one word with capital A and P (all caps only if your layout is all caps); always a noun (not a verb); use phrases like works with/compatible with/supports/use; "Apple AirPlay" allowed; reference it where it adds clarity or in specs.
