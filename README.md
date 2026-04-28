# Chrome DevTools MCP Companion

> A Chrome extension that gives you **one-click control** over your local `chrome-devtools-mcp` server — directly from your browser toolbar.

[![Chrome Web Store](https://img.shields.io/badge/Install-Load%20Unpacked-green?style=flat-square)](https://github.com/ChromeDevTools/chrome-devtools-mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Original Project](https://img.shields.io/badge/Original-ChromeDevTools/chrome--devtools--mcp-orange)](https://github.com/ChromeDevTools/chrome-devtools-mcp)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **One-Click Start/Stop** | Start or stop the MCP server directly from the extension popup |
| **Connection Status** | Real-time display of CDP and MCP server status |
| **MCP Config Generator** | One-click copy of the correct MCP client configuration |
| **CDP Guide** | Built-in instructions for enabling Chrome remote debugging |
| **Native Host** | Python-based native messaging host for secure local process control |

---

## 🚀 Quick Start

### 1. Install `chrome-devtools-mcp`

```bash
npx -y chrome-devtools-mcp@latest --help
```

> Requires [Node.js ≥ 20.19](https://nodejs.org/) and [Chrome/Chromium](https://www.google.com/chrome/).

---

### 2. Load the Extension

1. Open `chrome://extensions/` in Chrome
2. Enable **Developer mode** (top-right toggle)
3. Click **"Load unpacked"**
4. Select the `chrome-devtools-mcp-companion/` folder

---

### 3. Install the Native Host

```bash
cd native-host/
chmod +x install.sh
./install.sh
```

Then **restart Chrome**.

---

### 4. Enable Chrome Remote Debugging

**Option A — Auto Connect (Chrome 144+):**
1. Visit `chrome://inspect/#remote-debugging`
2. Enable **Remote debugging**
3. Done!

**Option B — Manual Port:**
```bash
# macOS
/Applications/Google\ Chrome.app/Contents/MacOS/Google\ Chrome \
  --remote-debugging-port=9222

# Linux
google-chrome --remote-debugging-port=9222
```

---

### 5. Use It!

1. Click the extension icon in your toolbar
2. Check that **CDP Status** shows `Available`
3. Click **"Start MCP Server"**
4. Copy the MCP config into your AI client (Claude Desktop, Cursor, etc.)

---

## ⚙️ MCP Client Configuration

The extension can generate the config for you, or use this manually:

```json
{
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": ["-y", "chrome-devtools-mcp@latest", "--autoConnect"]
    }
  }
}
```

Paste this into:
- **Claude Desktop:** `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Cursor:** Settings → MCP → New MCP Server
- **VS Code Copilot:** Use the Chat: Install Plugin flow

---

## 📁 Project Structure

```
chrome-devtools-mcp-companion/
├── src/
│   ├── popup.html      # Popup UI
│   ├── popup.css       # Popup styles
│   ├── popup.js        # Popup logic + native messaging
│   └── background.js  # Service worker
├── native-host/
│   ├── com.chrome.devtools.mcp.companion.json  # Native host manifest
│   ├── chrome-mcp-host.py                     # Native host script
│   └── install.sh                             # Install script
├── icons/             # Extension icons (add your own)
├── manifest.json      # Extension manifest (MV3)
└── README.md          # This file
```

---

## 🔗 References

This extension is a **companion** to the official [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) project by Google Chrome Team.

| Resource | Link |
|----------|------|
| Official MCP Server | [github.com/ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) |
| Chrome DevTools Protocol | [chromedevtools.github.io/devtools-protocol](https://chromedevtools.github.io/devtools-protocol/) |
| Model Context Protocol | [modelcontextprotocol.io](https://modelcontextprotocol.io) |
| Troubleshooting | [TROUBLESHOOTING.md](https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/TROUBLESHOOTING.md) |

---

## 🛠️ Development

### Prerequisites
- Chrome/Chromium (Manifest V3 supported)
- Python 3.8+ (for native host)
- Node.js ≥ 20.19 (for chrome-devtools-mcp)

### Reloading the Extension
1. Make changes to source files
2. Go to `chrome://extensions/`
3. Click the **reload** icon on the extension card

---

## ⚠️ Security Notes

- The native host only accepts connections from the extension (via Chrome's Native Messaging API)
- The MCP server only binds to `127.0.0.1` (localhost) — no external access
- Always review the permissions requested by the extension before installing

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## ⭐ Show Your Support

If you find this useful, please:
- ⭐ Star the [original project](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- 🐛 Report issues on the [GitHub issue tracker](https://github.com/ChromeDevTools/chrome-devtools-mcp/issues)
- 💬 Join the discussion in the Chrome DevTools Community
