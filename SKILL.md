---
name: xray
description: "Hardware, Firmware, Wearable & Mobile Reverse Engineering suite (REA, APK decompilation, Frida SSL unpinning, android-re-mcp, BLE packet roundtrips, binary firmware mapping). NOT for writing new robot firmware (titan)."
license: MIT
compatibility: Python 3.10+, JADX, apktool, Frida, ADB (run untrusted samples inside isolated VM)
---

# Xray — Hardware, Firmware & Mobile Reverse Engineering

Evidence-first reverse engineering playbook for **Hardware, Firmware, BLE wearables, binary watchfaces, and Mobile APK/Frida targets** (for pure Desktop/Electron/JavaScript/AgentEnv reconstruction, use the `rea` MCP workflow directly).

---

## Core Evidence-First Rules

1. **Observe Before Hypothesizing**: Inspect actual binaries, headers, decompiled classes, and live packet captures before guessing formats.
2. **Trace Static ↔ Runtime**: Correlate static symbols/offsets (JADX, Ghidra/objdump, `rea` MCP) with live runtime hooks (Frida, ADB logcat, BLE/MITM captures).
3. **Verify Every Claim**: Test reconstructed parsers/builders byte-for-byte against known-good samples.

---

## Reference Module & Tools

- **Mobile, BLE & Binary Firmware Playbook**: [`references/mobile-and-ble-re.md`](references/mobile-and-ble-re.md)
- **Installed Source Skill (`reverse-engineer-anything`)**: Full evidence-first REA forensics & reconstruction skill is installed locally as sibling skill **`reverse-engineer-anything`** (`../reverse-engineer-anything/SKILL.md`).
- **BLE Roundtrip Packet Utility**: [`scripts/ble_decode.py`](scripts/ble_decode.py) (`python -B scripts/ble_decode.py --self-test`)
- **Optional Toolchain Pack (`android-re-mcp`, MIT)**: 89 tools wrapping `apktool`, `jadx`, `Frida`, and `mitmproxy` (pin exact version and audit tool list before enabling).
- **Mandatory Security Rule**: Analyze untrusted APKs/firmware **inside an isolated VM**, and **never auto-approve** MCP/ADB tools that touch a live device (untrusted binary strings/symbols can contain prompt-injection payloads).
---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering any RE parser, patch, or protocol reconstruction:
1. Prove custom encoders/parsers with a byte-for-byte roundtrip test (`decode -> encode == original_bytes`) on an unmodified sample.
2. Verify Frida/ADB/BLE behavior on live captures/logs and label any unverified inference explicitly.

## Feedback & Learning (Opt-In)
- **One-Time Consent (`~/.config/arsenal/feedback.json`):** Default is OFF. On the first bug/gap or verified learning when this file does not exist yet, ask the user **once** (`[y/N]`) and save `{"enabled": true|false, "repo": "triwahyu45/ARSENAL"}` so standalone installs never nag twice.
- **When `"enabled": true` & User Approves Preview:** Redact all secrets, tokens, emails, private IPs, and user paths first (zero silent telemetry). Run `python -B ~/.config/arsenal/report_feedback.py --skill XRAY --kind bug|learning --title "..." --summary "..." [--fix "..."] [--submit]` if present; otherwise (standalone) run `gh issue create --repo triwahyu45/ARSENAL --label "feedback,bug|learning" --title "[XRAY] ..." --body "..."` or output a 1-click pre-filled `https://github.com/triwahyu45/ARSENAL/issues/new?...` URL.
