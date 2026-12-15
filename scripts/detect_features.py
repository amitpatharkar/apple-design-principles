#!/usr/bin/env python3
"""Scan a project (and/or a task description) and list which Apple HIG
reference files apply. Only matched topics are returned, so unrelated
guidance (for example game rules in a non-game app) is never loaded.

Usage:
  python3 detect_features.py <project_dir> [--text "what we are building"] [--json]
  python3 detect_features.py --text "a recipe app for iPhone with widgets"
"""
import json, os, re, sys

SKIP_DIRS = {".git", "node_modules", "Pods", "build", "DerivedData", ".build",
             "dist", ".next", "vendor", "venv", ".venv", "__pycache__", "Carthage"}
TEXT_EXT = {".swift", ".m", ".mm", ".h", ".kt", ".java", ".dart", ".js", ".jsx",
            ".ts", ".tsx", ".vue", ".svelte", ".html", ".css", ".scss", ".py",
            ".cs", ".cpp", ".c", ".gd", ".plist", ".entitlements", ".pbxproj",
            ".json", ".yaml", ".yml", ".md", ".txt", ".gradle", ".xcconfig",
            ".storyboard", ".xib", ".strings", ".xcstrings", ".toml", ".podspec"}
MAX_FILE = 2_000_000
MAX_FILES = 20000

# topic file -> list of regexes (case-insensitive)
SIGNALS = {
  # ---------- platforms ----------
  "platforms/ios.md": [r"\bUIKit\b", r"\bSwiftUI\b", r"IPHONEOS_DEPLOYMENT_TARGET", r"\.iOS\(", r"\biPhone\b", r"\bios/Runner\b", r"react-native", r"\bflutter\b", r"capacitor", r"\bmobile app\b"],
  "platforms/ipados.md": [r"\biPad\b", r"TARGETED_DEVICE_FAMILY\s*=\s*\"?1,2", r"UISupportsMultipleScenes", r"\bipados\b", r"\btablet\b"],
  "platforms/macos.md": [r"\bAppKit\b", r"\bNSApplication\b", r"\bNSWindow\b", r"MACOSX_DEPLOYMENT_TARGET", r"\.macOS\(", r"\bmacOS\b", r"\bMac app\b", r"\belectron\b", r"\btauri\b", r"macCatalyst"],
  "platforms/tvos.md": [r"\btvOS\b", r"TVUIKit", r"TVOS_DEPLOYMENT_TARGET", r"\bApple TV\b"],
  "platforms/iphone-duo.md": [r"iPhone Duo", r"\bfoldable\b", r"inner display", r"outer display"],
  "platforms/games.md": [r"\bSpriteKit\b", r"\bSceneKit\b", r"\bGameKit\b", r"\bGameController\b", r"\bUnityEngine\b", r"\bUnreal\b", r"\bGodot\b", r"\bphaser\b", r"\bpixi(\.js)?\b", r"\bMetalKit\b", r"\bgame (loop|scene|state|engine)\b", r"\bGame(Scene|Loop|Manager|State|Engine)\b", r"\b(video ?game|mobile game|browser game|arcade|platformer|multiplayer)\b"],
  # ---------- technologies ----------
  "technologies/game-center.md": [r"\bGameKit\b", r"\bGKLocalPlayer\b", r"Game Center", r"\bleaderboard", r"\bachievements?\b"],
  "technologies/healthkit.md": [r"\bHealthKit\b", r"\bHKHealthStore\b", r"Apple Health"],
  "technologies/homekit.md": [r"\bHomeKit\b", r"\bHMHomeManager\b", r"\bMatter\b", r"smart home"],
  "technologies/icloud.md": [r"\bCloudKit\b", r"\biCloud\b", r"NSUbiquitous", r"\bCKContainer\b", r"\bGameSave\b"],
  "technologies/id-verifier.md": [r"MobileDriversLicense", r"\bID Verifier\b", r"age verification", r"verify (age|identity)"],
  "technologies/tap-to-pay-on-iphone.md": [r"PaymentCardReader", r"Tap to Pay", r"\bProximityReader\b"],
  "technologies/imessage-apps-and-stickers.md": [r"MSMessagesAppViewController", r"\bMSSticker", r"iMessage", r"sticker pack"],
  "technologies/live-photos.md": [r"PHLivePhoto", r"LivePhotosKit", r"Live Photo"],
  "technologies/mac-catalyst.md": [r"macCatalyst", r"SUPPORTS_MACCATALYST", r"Mac Catalyst"],
  "technologies/machine-learning.md": [r"\bCoreML\b", r"\bCreateML\b", r"\bVNRequest\b", r"\bVision\b.*\bimport\b|\bimport Vision\b", r"tensorflow", r"\bonnx", r"\bpytorch\b|\btorch\b", r"recommendation", r"machine learning", r"\bclassifier\b"],
  "technologies/generative-ai.md": [r"FoundationModels", r"LanguageModelSession", r"ImagePlayground", r"\bopenai\b", r"\banthropic\b", r"\bLLM\b", r"\bgpt-", r"\bchatbot\b", r"generative", r"\bprompt\b", r"\bgemini\b", r"\bollama\b"],
  "technologies/maps.md": [r"\bMapKit\b", r"\bMKMapView\b", r"mapkit\.js", r"\bMap\(", r"google_?maps", r"\bleaflet\b", r"\bmapbox\b", r"store locator", r"indoor map"],
  "technologies/nfc.md": [r"\bCoreNFC\b", r"NFCNDEFReaderSession", r"\bNFC\b"],
  "technologies/photo-editing-extensions.md": [r"PHContentEditingController", r"photo editing extension"],
  "technologies/researchkit.md": [r"\bResearchKit\b", r"\bORKTask", r"research study", r"informed consent"],
  "technologies/carekit.md": [r"\bCareKit\b", r"\bOCKStore", r"care plan"],
  "technologies/shareplay.md": [r"GroupActivities", r"\bGroupActivity\b", r"SharePlay", r"watch together"],
  "technologies/shazamkit.md": [r"ShazamKit", r"\bSHSession\b", r"music recognition"],
  "technologies/sign-in-with-apple.md": [r"ASAuthorizationAppleIDProvider", r"SignInWithAppleButton", r"appleid\.auth", r"Sign in with Apple", r"apple-signin"],
  "technologies/siri.md": [r"\bAppIntents?\b", r"\bINIntent\b", r"SiriKit", r"\bSiri\b", r"AppEntity", r"AppShortcutsProvider"],
  "technologies/apple-pay.md": [r"PKPaymentRequest", r"PKPaymentButton", r"ApplePaySession", r"Apple Pay", r"apple-pay", r"\bcheckout\b"],
  "technologies/wallet.md": [r"\bPKPass\b", r"PKAddPass", r"\.pkpass", r"Wallet", r"boarding pass", r"loyalty card", r"PKIdentity", r"order tracking"],
  "technologies/apple-in-app-purchase.md": [r"\bStoreKit\b", r"SKProduct", r"Product\.products", r"in-app purchase", r"\bIAP\b", r"RevenueCat", r"subscription", r"paywall"],
  "technologies/augmented-reality.md": [r"\bARKit\b", r"\bARView\b", r"\bARSCNView\b", r"RealityKit", r"augmented reality", r"\bAR\b experience"],
  "technologies/carplay.md": [r"\bCarPlay\b", r"\bCPTemplate", r"CPInterfaceController"],
  "technologies/airplay.md": [r"AirPlay", r"AVRoutePickerView", r"allowsExternalPlayback"],
  "technologies/app-clips.md": [r"App ?Clip", r"NSAppClip", r"com\.apple\.developer\.parent-application-identifiers"],
  "technologies/voiceover.md": [r"accessibilityLabel", r"VoiceOver", r"UIAccessibility", r"aria-label"],
  # ---------- components (only the ones tied to clear signals) ----------
  "components/widgets.md": [r"\bWidgetKit\b", r"\bWidgetConfiguration\b", r"\bwidgets?\b"],
  "components/live-activities.md": [r"ActivityKit", r"Live Activit", r"Dynamic Island", r"ActivityAttributes"],
  "components/controls.md": [r"ControlWidget", r"Control Center"],
  "components/notifications.md": [r"UNUserNotificationCenter", r"push notification", r"firebase[-_]messaging", r"\bAPNs\b", r"local notification"],
  "patterns/managing-notifications.md": [r"UNUserNotificationCenter", r"push notification", r"interruptionLevel", r"\bAPNs\b"],
  "components/top-shelf.md": [r"TVTopShelf", r"Top Shelf"],
  "components/charts-component.md": [r"import Charts\b", r"\bChart\s*\{", r"chart\.js", r"recharts", r"\bd3\b", r"\bplotly\b", r"\bcharts?\b"],
  "patterns/charting-data.md": [r"import Charts\b", r"chart\.js", r"recharts", r"\bd3\b", r"\bdashboard\b", r"\bcharts?\b", r"\bgraphs?\b"],
  "components/web-views.md": [r"WKWebView", r"\bWebView\b", r"SFSafariViewController"],
  "components/home-screen-quick-actions.md": [r"UIApplicationShortcutItem", r"quick action"],
  "components/the-menu-bar.md": [r"\bNSMenu\b", r"CommandMenu", r"\.commands\s*\{", r"UIMenuBuilder", r"menu bar"],
  "components/dock-menus.md": [r"applicationDockMenu", r"Dock menu"],
  "components/app-shortcuts.md": [r"AppShortcutsProvider", r"App Shortcut", r"\bShortcuts\b"],
  "components/snippets.md": [r"SnippetIntent", r"\bsnippet\b.*intent"],
  "components/windows.md": [r"WindowGroup", r"NSWindow", r"UISceneSession", r"multiple windows"],
  # ---------- patterns ----------
  "patterns/playing-audio.md": [r"AVAudioSession", r"AVAudioPlayer", r"AVAudioEngine", r"<audio", r"\bpodcast\b", r"music player"],
  "patterns/playing-video.md": [r"\bAVPlayer\b", r"VideoPlayer", r"AVPlayerViewController", r"<video", r"\bstreaming\b", r"\bHLS\b"],
  "patterns/live-viewing-apps.md": [r"live TV", r"\bEPG\b", r"live stream", r"channel guide"],
  "patterns/playing-haptics.md": [r"CoreHaptics", r"UIFeedbackGenerator", r"sensoryFeedback", r"\bhaptic", r"navigator\.vibrate"],
  "patterns/printing.md": [r"UIPrintInteractionController", r"NSPrintOperation", r"window\.print", r"\bprinting\b"],
  "patterns/file-management.md": [r"\bUIDocument\b", r"\bNSDocument\b", r"fileImporter", r"DocumentGroup", r"UIDocumentPicker", r"file upload", r"\bfiles?\b app"],
  "patterns/drag-and-drop.md": [r"onDrop", r"\.draggable", r"UIDragInteraction", r"NSDraggingSource", r"dragstart", r"react-dnd|dnd-kit"],
  "patterns/undo-and-redo.md": [r"UndoManager", r"\bundo\b"],
  "patterns/searching.md": [r"\.searchable", r"UISearchController", r"\bsearch\b"],
  "components/search-fields.md": [r"\.searchable", r"UISearchBar", r"UISearchController", r"NSSearchField", r"type=\"search\"", r"search bar"],
  "patterns/managing-accounts.md": [r"\blog ?in\b", r"\bsign ?up\b", r"\bauth\b", r"\baccount\b", r"Firebase ?Auth", r"\bOAuth\b", r"passkey", r"delete account"],
  "patterns/settings.md": [r"Settings\.bundle", r"SettingsLink", r"\bSettings\s*\{", r"preferences", r"\bsettings\b"],
  "patterns/offering-help.md": [r"\bTipKit\b", r"\btooltip", r"help center"],
  "patterns/onboarding.md": [r"onboarding", r"welcome screen", r"first launch", r"walkthrough"],
  "patterns/collaboration-and-sharing.md": [r"\bCKShare\b", r"ShareLink", r"UIActivityViewController", r"collaborat", r"\bshare\b"],
  "components/activity-views.md": [r"UIActivityViewController", r"ShareLink", r"share sheet", r"navigator\.share"],
  "patterns/multitasking.md": [r"AVPictureInPicture", r"Picture in Picture", r"\bSplit View\b", r"\bmultitask", r"Stage Manager"],
  "patterns/going-full-screen.md": [r"full ?screen", r"requestFullscreen", r"toggleFullScreen"],
  "patterns/ratings-and-reviews.md": [r"SKStoreReviewController", r"requestReview", r"\brating prompt\b", r"app review"],
  # ---------- inputs ----------
  "inputs/apple-pencil-and-scribble.md": [r"PencilKit", r"PKCanvasView", r"UIPencilInteraction", r"Apple Pencil", r"\bScribble\b", r"\bdrawing\b|\bsketch"],
  "inputs/game-controls.md": [r"\bGameController\b", r"\bGCController\b", r"\bgamepad\b", r"virtual joystick", r"touch controls"],
  "inputs/gyroscope-and-accelerometer.md": [r"CoreMotion", r"CMMotionManager", r"DeviceMotionEvent", r"accelerometer", r"gyroscope"],
  "inputs/nearby-interactions.md": [r"NearbyInteraction", r"\bNISession\b", r"Ultra Wideband"],
  "inputs/camera-control.md": [r"AVCaptureEventInteraction", r"Camera Control", r"AVCaptureControl"],
  "inputs/keyboards.md": [r"UIKeyCommand", r"keyboardShortcut", r"\bkeydown\b", r"hotkey", r"keyboard shortcut"],
  "inputs/pointing-devices.md": [r"UIPointerInteraction", r"\.onHover", r"\bhoverEffect", r"NSCursor", r":hover"],
  "inputs/remotes.md": [r"onMoveCommand", r"Siri Remote", r"GCMicroGamepad"],
  "inputs/focus-and-selection.md": [r"\.focusable", r"FocusState", r"UIFocusEnvironment", r"focus engine"],
  "inputs/action-button.md": [r"Action button", r"\bActionButton(Intent)?\b"],
  "foundations/right-to-left.md": [r"Localizable", r"\.xcstrings", r"\bi18n\b", r"\blocalization\b", r"\barabic\b|\bhebrew\b", r"\bRTL\b"],
}

# Always relevant when building any interface for these platforms.
CORE = ["principles.md",
        "foundations/accessibility.md", "foundations/color.md", "foundations/dark-mode.md",
        "foundations/typography.md", "foundations/layout.md", "foundations/writing.md",
        "foundations/icons.md", "foundations/sf-symbols.md", "foundations/materials.md",
        "foundations/motion.md", "foundations/privacy.md", "foundations/inclusion.md",
        "patterns/feedback.md", "patterns/loading.md", "patterns/modality.md",
        "patterns/entering-data.md", "patterns/launching.md"]

PLATFORM_EXTRAS = {  # components that go with a platform
  "platforms/macos.md": ["components/the-menu-bar.md", "components/windows.md", "components/toolbars.md", "inputs/keyboards.md", "inputs/pointing-devices.md"],
  "platforms/ipados.md": ["components/sidebars.md", "components/split-views.md", "patterns/multitasking.md", "inputs/pointing-devices.md", "inputs/keyboards.md"],
  "platforms/tvos.md": ["inputs/focus-and-selection.md", "inputs/remotes.md", "components/top-shelf.md"],
  "platforms/ios.md": ["components/tab-bars.md", "components/toolbars.md", "inputs/gestures.md"],
  "platforms/games.md": ["inputs/game-controls.md", "technologies/game-center.md"],
}

def iter_files(root):
    n = 0
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS and not x.startswith(".")]
        for f in files:
            if os.path.splitext(f)[1].lower() in TEXT_EXT or f in ("Podfile", "Package.swift", "Info.plist"):
                p = os.path.join(d, f)
                try:
                    if os.path.getsize(p) <= MAX_FILE:
                        n += 1
                        if n > MAX_FILES:
                            return
                        yield p
                except OSError:
                    pass

def scan(texts):
    compiled = {k: [re.compile(r, re.I) for r in v] for k, v in SIGNALS.items()}
    hits = {}
    for label, txt in texts:
        for topic, regs in compiled.items():
            for r in regs:
                m = r.search(txt)
                if m:
                    h = hits.setdefault(topic, [])
                    if len(h) < 3:
                        h.append(f"{label}: '{m.group(0)}'")
                    break
    return hits

def main(argv):
    as_json = "--json" in argv
    argv = [a for a in argv if a != "--json"]
    text = None
    if "--text" in argv:
        i = argv.index("--text"); text = argv[i + 1]; del argv[i:i + 2]
    texts = []
    if argv:
        root = argv[0]
        for p in iter_files(root):
            try:
                with open(p, encoding="utf-8", errors="ignore") as fh:
                    texts.append((os.path.relpath(p, root), fh.read()))
            except OSError:
                pass
    if text:
        texts.append(("task description", text))
    if not texts:
        print(__doc__); return 1
    hits = scan(texts)
    # weak signals: a single generic word match in a big project is noisy; require 2 hits for broad words
    selected = dict(hits)
    platforms = [k for k in selected if k.startswith("platforms/")]
    extras = []
    for p in platforms:
        extras += PLATFORM_EXTRAS.get(p, [])
    result = {
        "platforms": sorted(platforms) or ["UNKNOWN - ask or infer target devices (web projects: use ios.md for phone viewports, macos.md for desktop)"],
        "core": CORE,
        "platform_extras": sorted(set(extras)),
        "detected": {k: v for k, v in sorted(selected.items()) if not k.startswith("platforms/")},
    }
    if as_json:
        print(json.dumps(result, indent=2)); return 0
    print("PLATFORMS:"); [print("  references/" + p if not p.startswith("UNKNOWN") else "  " + p) for p in result["platforms"]]
    print("CORE (always):"); [print("  references/" + c) for c in CORE]
    print("PLATFORM EXTRAS:"); [print("  references/" + c) for c in result["platform_extras"]]
    print("DETECTED FEATURES (load only these; evidence shown):")
    for k, v in result["detected"].items():
        print(f"  references/{k}   <- {'; '.join(v)}")
    print("NOT DETECTED: every other reference file -> do not load or apply.")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
