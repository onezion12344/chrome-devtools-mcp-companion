// Chrome DevTools MCP Companion - Popup Script

const CONFIG_TEMPLATE = {
  "mcpServers": {
    "chrome-devtools": {
      "command": "npx",
      "args": [
        "-y",
        "chrome-devtools-mcp@latest",
        "--autoConnect"
      ]
    }
  }
};

// DOM Elements
const cdpStatus = document.getElementById('cdp-status');
const configCode = document.getElementById('config-code');

// Initialize
async function init() {
  updateConfigDisplay();
  checkCdpStatus();
  setupEventListeners();
  
  // Check status periodically
  setInterval(checkCdpStatus, 3000);
}

function setupEventListeners() {
  document.getElementById('btn-open-cdp').addEventListener('click', () => {
    chrome.tabs.create({ url: 'chrome://inspect/#remote-debugging' });
  });
  
  document.getElementById('btn-copy-install').addEventListener('click', () => {
    copyToClipboard('npm install -g chrome-devtools-mcp', 'btn-copy-install');
  });
  
  document.getElementById('btn-copy-start').addEventListener('click', () => {
    copyToClipboard('npx chrome-devtools-mcp@latest --autoConnect', 'btn-copy-start');
  });
  
  document.getElementById('btn-copy-config').addEventListener('click', () => {
    copyToClipboard(JSON.stringify(CONFIG_TEMPLATE, null, 2), 'btn-copy-config');
  });
}

async function checkCdpStatus() {
  try {
    const controller = new AbortController();
    const timeoutId = setTimeout(() => controller.abort(), 2000);
    
    const response = await fetch('http://localhost:9222/json/version', {
      method: 'GET',
      signal: controller.signal
    });
    
    clearTimeout(timeoutId);
    
    if (response.ok) {
      updateCdpStatus('online', 'Connected');
    } else {
      updateCdpStatus('offline', 'Not Available');
    }
  } catch (error) {
    updateCdpStatus('offline', 'Not Available');
  }
}

function updateCdpStatus(status, message) {
  cdpStatus.className = 'status-value ' + status;
  cdpStatus.textContent = message;
  
  // Update step styling
  const step1 = document.getElementById('step1');
  if (status === 'online') {
    step1.classList.add('completed');
  } else {
    step1.classList.remove('completed');
  }
}

function updateConfigDisplay() {
  configCode.textContent = JSON.stringify(CONFIG_TEMPLATE, null, 2);
}

async function copyToClipboard(text, btnId) {
  try {
    await navigator.clipboard.writeText(text);
    const btn = document.getElementById(btnId);
    const originalText = btn.textContent;
    btn.textContent = 'Copied!';
    setTimeout(() => {
      btn.textContent = originalText;
    }, 1500);
  } catch (error) {
    console.error('Failed to copy:', error);
  }
}

// Initialize on load
document.addEventListener('DOMContentLoaded', init);
