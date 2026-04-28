#!/bin/bash
# Chrome DevTools MCP Companion - Native Host Installer
# Run this script to install the native messaging host

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
HOST_SCRIPT="$SCRIPT_DIR/chrome-mcp-host.py"
MANIFEST_SOURCE="$SCRIPT_DIR/com.chrome.devtools.mcp.companion.json"

# Destination for manifest
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    MANIFEST_DIR="$HOME/Library/Application Support/Google/Chrome/NativeMessagingHosts"
else
    # Linux
    MANIFEST_DIR="$HOME/.config/google-chrome/NativeMessagingHosts"
fi

echo "Installing Chrome DevTools MCP Companion Native Host..."

# Create manifest directory
mkdir -p "$MANIFEST_DIR"

# Update the path in manifest to point to actual script location
sed "s|/usr/local/bin/chrome-devtools-mcp-host|$HOST_SCRIPT|g" "$MANIFEST_SOURCE" \
    > "$MANIFEST_DIR/com.chrome.devtools.mcp.companion.json"

# Make the host script executable
chmod +x "$HOST_SCRIPT"

echo "✅ Native host manifest installed to: $MANIFEST_DIR"
echo "✅ Host script made executable: $HOST_SCRIPT"
echo ""
echo "Next steps:"
echo "1. Make sure chrome-devtools-mcp is installed: npx -y chrome-devtools-mcp@latest --help"
echo "2. Restart Chrome"
echo "3. Click the extension icon to start using it!"
