// Chrome DevTools MCP Companion - Background Service Worker

// Keep track of MCP server process
let mcpProcess = null;

// Listen for messages from popup
chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === 'getStatus') {
    sendResponse({
      running: mcpProcess !== null,
      pid: mcpProcess?.pid
    });
  }
  return true;
});

// Handle native messaging connection
// Note: Native messaging host must be installed separately
// See native-host/ directory for setup instructions

// Log installation
chrome.runtime.onInstalled.addListener((details) => {
  if (details.reason === 'install') {
    console.log('Chrome DevTools MCP Companion installed');
    // Open welcome page or documentation
    chrome.tabs.create({
      url: 'https://github.com/ChromeDevTools/chrome-devtools-mcp'
    });
  }
});
