# ID Verifier (iPhone only, iOS 17+)

Source: Apple Human Interface Guidelines (paraphrased).

- Reads ISO 18013-5 mobile IDs in person without extra hardware (e.g., age checks at venues); customers share minimal data without handing over ID or device.
- Display Only requests: data (name/age with portrait) shown in system UI, never passed to your app. Data Transfer requests: only with a legal requirement to store/process (address, birth date); extra entitlement.
- Request only what's needed (age-threshold check rather than birth date). Register with Apple Business Register if eligible so your official name and logo appear.
- Initiating button labeled like "Verify Age" or "Verify Identity"; no symbols for a communication type (NFC, QR); never the Apple logo.
- In Display Only flows, give the operator buttons to record whether the portrait matches the person (approve/reject).
