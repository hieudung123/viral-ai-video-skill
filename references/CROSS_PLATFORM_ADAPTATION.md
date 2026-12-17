# Cross-Platform Adaptation Guide (`YouTube Shorts` vs. `Instagram Reels` vs. `TikTok`)

> **One Master Vertical Render (`1080×1920`), Three Native Platforms:** Every `9:16` Short built with this skill can ship across **YouTube Shorts, Instagram Reels, and TikTok** without re-editing if you respect the **Unified Tri-Platform Safe Box** and run `python scripts/safe_zone_check.py <timeline.json> --platform all` before rendering.

---

## 1. Exact Safe-Zone Exclusion Matrix (`1080×1920` Vertical Canvas)

| UI Exclusion Zone | YouTube Shorts | Instagram Reels | TikTok | Unified Tri-Platform Safe Box (`ALL 3`) |
|---|---|---|---|---|
| **Top Chrome (Tabs / Search / Camera)** | `0–110 px` (`0%–5.7%` Y) | `0–115 px` (`0%–6.0%` Y) | `0–130 px` (`0%–6.8%` Y) | Keep primary badges/text **`>= 130 px` (`>= 6.8%` Y)** *(Shorts+Reels dual floor: `>= 115 px`)* |
| **Right Action Rail (Like / Comment / Share)** | `x > 948 px` (`> 87.8%` X) across `44.8%–84.4%` Y | `x > 936 px` (`> 86.7%` X) across `45.8%–85.4%` Y | `x > 928 px` (`> 85.9%` X) across `40.6%–82.3%` Y | Keep cards, buttons & text **`<= 928 px` (`<= 85.9%` X)** |
| **Left Margin** | `0–40 px` (`0%–3.7%` X) | `0–40 px` (`0%–3.7%` X) | `0–40 px` (`0%–3.7%` X) | Keep all elements **`>= 40 px` (`>= 3.7%` X)** |
| **Bottom Overlay (Handle / Title / Audio Bar)** | `y > 1555 px` (`> 81.0%` Y) | `y > 1536 px` (`> 80.0%` Y) | `y > 1536 px` (`> 80.0%` Y) | Keep captions & proof cards **`<= 1536 px` (`<= 80.0%` Y)** |
| **Primary Caption Safe Bands** | Full: `60%–80%` Y · Split: `44%–51%` Y | Full: `60%–78%` Y · Split: `44%–51%` Y | Full: `60%–78%` Y · Split: `44%–51%` Y | `seam` (`49.7%`), `collision-lift` (`60.1%`), `host` (`70.0%`), `ui` (`78.0%`) — **all 4 clear every platform!** |

> **Verify Programmatically:** Run `python scripts/safe_zone_check.py library/src/generated/timeline.json --platform all --strict` (or enable `meta.showSafeZoneGuides: true` in `library/` to inspect translucent exclusion boxes visually on any frame).

---

## 2. Muted-Autoplay & 4-Layer Hook Priority by Platform

| Platform Behavior | YouTube Shorts | Instagram Reels | TikTok |
|---|---|---|---|
| **Sound-On vs. Muted First Frame** | Majority sound-on; voice entry `70–200 ms` (`98.4%` viral `<= 500 ms`) + visual proof lead together | High muted-browse share in feed/Explore; **upper-third `HookContextOverlay` (`y=13.2%–22%`) + bold Frame-0 visual contrast are mandatory** `[guess]` | Sound-on majority, ultra-fast swipe reflex (`< 1.5 s`); immediate `SPLIT` or `SCREEN` motion + bold text reframe `[guess]` |
| **Cover Frame / Profile Grid (`3:4` Crop)** | Shorts shelf uses center crop; Frame-0 visual proof doubles as thumbnail | Profile grid crops center **`1080×1350` (`3:4`)** — keep `HookContextOverlay` & hero headline inside **`y = 14%–78%`** so profile grids never slice text `[guess]` | Profile grid uses `3:4` vertical crop + optional pinned text sticker; keep center hero clean |
| **Audio Mix Posture (`N=325`)** | **Pure dry voice (`65.1%` viral!)** OR calm ducked BGM (`<= -28 dBFS`) + tactile UI SFX | Pure dry voice + crisp UI SFX OR subtle trending/calm bed ducked `>= +10 dB` below voice `[guess]` | Pure dry voice + tactile UI SFX (`click`, `pop`, `highlight`) cuts through noisy feeds cleanly `[guess]` |

---

## 3. Loop Closure, Runtime & CTA Tweaks Across Platforms

| Production Lever | YouTube Shorts (`9:16`) | Instagram Reels (`9:16`) | TikTok (`9:16`) |
|---|---|---|---|
| **Sweet-Spot Runtime** | `42–60 s` (deep single-workflow proof) | `30–50 s` (tight `But / Therefore` arc; high share/save density `[guess]`) | `35–60 s` (or `60–75 s` for live side-by-side comparisons `[guess]`) |
| **Seamless Retention Loop** | Trim trailing silence (`0 ms` dead air); bridge final clause straight into Frame 0 (`57.9%` soft-loop/none CTA) | Seamless loop drives `> 100%` watch-time + replays; avoid end-card freeze frames `[guess]` | Hard cut right on payoff punchline; never linger on an outro slate |
| **Highest-Converting CTA (`V02`)** | `none` / soft-loop, `pinned-comment` resource, or `comment-keyword` | `comment-keyword` (triggers native DM/resource delivery) or **"Save this for Friday"** utility cue `[guess]` | `comment-keyword` or `none` (clean loop); avoid external URL dumps |
| **Captions & Safe Styling** | Burned-in phrase chunks (`88.0%` GA Shorts) in `49.7%` / `70%` / `78%` Y | Burned-in phrase chunks inside `49.7%–78%` Y (never below `80%` where Reels captions expand) | Burned-in phrase chunks inside `49.7%–78%` Y (clear of bottom description + right-rail icons) |

---

## 4. One-Master Export Checklist (`scripts/safe_zone_check.py`)

1. Author one clean `script.md` passing `preflight_audit.py --strict` (`V01–V04` + `S01–S03`).
2. Compile `timeline.json` via `npm run prepare` inside `library/`.
3. Audit safe zones across all 3 vertical platforms:
   ```powershell
   python scripts/safe_zone_check.py library/src/generated/timeline.json --platform all --strict
   ```
4. Render once (`1080×1920 @ 30 fps`, `h264 yuv420p`, `aac 192k`, `max_volume <= -0.1 dB`) and publish natively to Shorts, Reels, and TikTok with platform-tailored descriptions/pinned comments.
