# XRAY — Hardware, Firmware, BLE & Mobile Reverse Engineering

![XRAY preview](social-preview.jpg)

AI Agent Skill for **Antigravity**, **Claude Code**, and **OpenAI Codex**. Evidence-first reverse engineering playbook combining APK decompilation (JADX/apktool), Frida SSL unpinning, BLE packet protocol analysis, binary firmware/watchface mapping, and Android/Linux debugging.

---

## Quick Install (Claude Code / Codex / Antigravity)

Clone this skill into your agent's global or project skills directory:

| Agent | Global Install Path | Project-Local Path |
| :--- | :--- | :--- |
| **Antigravity** | Global Antigravity skills dir | `.agents/skills/XRAY` |
| **Claude Code** | `~/.claude/skills/XRAY` | `.claude/skills/XRAY` |
| **OpenAI Codex** | `~/.codex/skills/XRAY` | `.agents/skills/XRAY` |

```bash
# Example (Antigravity / Claude Code / Codex — pick your path):
git clone https://github.com/triwahyu45/XRAY.git ~/.claude/skills/XRAY
```

---

## Requirements & Dependencies (For Agents)

- **Runtime / Tools**: **JADX**, **apktool**, **ADB**, **Frida** (`frida-tools`), **Python 3.10+** (`scapy`/`bleak` for packet parsing); optional Ghidra/rizin
- **MCP Servers**: Recommended: `rea` MCP (Reverse Engineer Anything) for unified binary, Frida, JADX, & ADB inspection
- **Related Skills**: None required
- **API Keys / Secrets**: None

```json
{
  "mcpServers": {
    "rea": {
      "command": "npx",
      "args": ["-y", "rea-agents", "mcp"]
    }
  }
}
```

---

## Included Files

- `SKILL.md` — Evidence-first RE rules & byte-roundtrip Self-Audit Gate
- `references/mobile-and-ble-re.md` — JADX/apktool, Frida SSL unpinning, BLE & binary watchface/firmware workflows

## When to Trigger / Search Keywords

`xray`, `reverse engineering`, `apk`, `jadx`, `apktool`, `frida`, `ssl unpinning`, `ble packet`, `firmware`, `watchface`, `ghidra`

## Optional support

ARSENAL skills are free and open source under the MIT License. If you'd like to support maintenance, use [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).
