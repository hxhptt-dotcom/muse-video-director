[中文](README.md) | [English](README_EN.md)

# MUSE Video Director (`muse-video-director`)

> **Inside MUSE: end-to-end auto MP4 generation. Inside AGY / Codex / Claude Code / Cursor: auto first-frame image + copy-ready 13-section MUSE prompt.**

An AI video director Skill distilled from **81 verified real-human MUSE samples** and **20 curated benchmark cases** on X — built to design cinematography, not just dump prompts.

---

## 🚀 Quick Install (Just Tell Your AI)

No terminal commands needed for beginners — copy one sentence below and send it to your AI assistant:

### 1. Install in MUSE (Recommended · Auto MP4)
```text
Install this Skill for me: https://github.com/hxhptt-dotcom/muse-video-director , and tell me how to use it once installed.
```

### 2. Install in Antigravity (AGY) (First-Frame + Prompt)
```text
Clone and install https://github.com/hxhptt-dotcom/muse-video-director into ~/.gemini/config/skills/muse-video-director/, then run python scripts/validate_skill.py to verify.
```

### 3. Install in Claude Code (First-Frame + Prompt)
```text
Clone and install https://github.com/hxhptt-dotcom/muse-video-director into ~/.claude/skills/muse-video-director/, and confirm SKILL.md can be activated.
```

### 4. Install in Codex / Cursor / `.agents` Hosts
```text
Clone and install https://github.com/hxhptt-dotcom/muse-video-director into .agents/skills/muse-video-director/, and confirm it is ready.
```

<details>
<summary>Manual Git Clone (For Developers)</summary>

```bash
# Antigravity (AGY)
git clone https://github.com/hxhptt-dotcom/muse-video-director.git ~/.gemini/config/skills/muse-video-director

# Claude Code
git clone https://github.com/hxhptt-dotcom/muse-video-director.git ~/.claude/skills/muse-video-director

# Codex / Cursor (Project-local)
git clone https://github.com/hxhptt-dotcom/muse-video-director.git .agents/skills/muse-video-director
```

</details>

---

## 🎬 Quick Start (Copy & Run)

- **Smartphone Candid**: `Use muse-video-director to create a candid phone video of a woman turning back by West Lake.`
- **Daily Beauty Vlog (12s Random)**: `Use muse-video-director to start T08 and generate a random 12-second daily beauty vlog.`
- **Daily Beauty Vlog (20s Multi-Clip)**: `Use muse-video-director to start T08 for a 20-second cafe + shopping daily vlog.`
- **360° Whip-Roll**: `Use muse-video-director to direct a 10-second video with a fast 360-degree whip-roll camera move.`
- **Auto Mode**: `Use muse-video-director, surprise me with a realistic human live-action video.`

---

## Dual-Host Capability Matrix

| Host Environment | Detected Capabilities | Automatic Deliverable |
|---|---|---|
| **MUSE Native** | Native image gen + native video gen | Storyboard → Frame 001 → Native video gen **MP4** → 9-dimension QA |
| **AGY / Codex / Claude Code / Cursor** | Image gen, no native video gen | Storyboard → Frame 001 image → **Copy-ready 13-section prompt + settings** |
| **Text-Only LLM** | No image gen, no video gen | **First-frame image prompt + 13-section MUSE prompt** (explicitly states no media generated) |

---

## Eight Director Templates (`T01`–`T08`)

| ID | Template | Best For |
|---|---|---|
| **T01** | Smartphone Candid | Daily vlogs, street look-backs, cafes, casual handheld shots |
| **T02** | Complex Camera Motion | 360° optical-axis roll, whip-pan transitions, parallax motion blur |
| **T03** | Multi-Shot Narrative | 3–5 cuts, cross-room transitions, beat-synced & concealed hard cuts |
| **T04** | Selfie & POV Interaction | Boyfriend first-person POV (no face reveal), bedside/car selfies |
| **T05** | Micro-Expression Closeup | Eye-first reactions, light-triggered emotion, restrained smiles, non-freeze endings |
| **T06** | Ancient Period Realism | Song-dynasty architecture & wardrobe accuracy, natural light, gravity-accurate petals |
| **T07** | Custom Director | Freeform ideas, cross-template fusion, one-liner auto-completion |
| **T08** | Daily Beauty Vlog | 19–24 adult Chinese woman daily lifestyle vlog (10–30s, default 12s, ambient audio only, specified/random scenes) |

---

## Self-Check & Validation

```bash
python scripts/validate_skill.py
```

---

## ⚖️ Open-Source License & Disclaimer

1. **License**: Released under the **MIT License** — see [LICENSE](LICENSE).
2. **No Official Affiliation**: This is an independent community open-source project. It is **not** affiliated with, endorsed by, or sponsored by Meta / MUSE, OpenAI / Codex, Anthropic / Claude, Google / Antigravity, or any other AI provider.
3. **Data & Copyright Notice**: Cinematography patterns are distilled from publicly shared community prompts. This repository contains **no** third-party `.mp4` video files and distributes no copyrighted commercial assets. Case indices list public post IDs for research only; open an issue for removal requests.
4. **Safety, Likeness & Compliance**: Strictly prohibited for illegal content, non-consensual deepfakes, likeness/privacy infringement, inappropriate minor content, or sexually explicit material. When publishing to social platforms (e.g., Douyin, TikTok, Xiaohongshu), label AI-generated content per platform rules. Users are solely responsible for complying with local laws and each AI platform's Terms of Service.
5. **No Warranty (AS IS)**: AI video generation is stochastic; high-frequency prompt patterns do not guarantee 100% output quality. Provided "AS IS" without warranty of any kind.
