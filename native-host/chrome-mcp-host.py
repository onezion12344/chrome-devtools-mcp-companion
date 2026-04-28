#!/usr/bin/env python3
"""
Chrome DevTools MCP Companion - Native Host Script
Communicates with Chrome extension via Native Messaging protocol.
Manages chrome-devtools-mcp server process.
"""

import sys
import struct
import json
import subprocess
import threading
import os
import signal
import atexit

# State
mcp_process = None
mcp_lock = threading.Lock()

def send_message(message):
    """Send a message to Chrome via Native Messaging protocol."""
    message_json = json.dumps(message).encode('utf-8')
    message_length = struct.pack('I', len(message_json))
    sys.stdout.buffer.write(message_length)
    sys.stdout.buffer.write(message_json)
    sys.stdout.buffer.flush()

def read_message():
    """Read a message from Chrome via Native Messaging protocol."""
    try:
        raw_length = sys.stdin.buffer.read(4)
        if not raw_length:
            return None
        message_length = struct.unpack('I', raw_length)[0]
        message = sys.stdin.buffer.read(message_length).decode('utf-8')
        return json.loads(message)
    except Exception as e:
        return None

def start_mcp_server(args=None):
    """Start the chrome-devtools-mcp server."""
    global mcp_process
    
    with mcp_lock:
        if mcp_process and mcp_process.poll() is None:
            return {"success": False, "error": "MCP server is already running"}
        
        try:
            cmd = ["npx", "-y", "chrome-devtools-mcp@latest"]
            if args:
                cmd.extend(args)
            
            mcp_process = subprocess.Popen(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                stdin=subprocess.PIPE,
                start_new_session=True
            )
            
            # Give it a moment to start
            import time
            time.sleep(2)
            
            return {"success": True, "pid": mcp_process.pid}
        except Exception as e:
            return {"success": False, "error": str(e)}

def stop_mcp_server():
    """Stop the chrome-devtools-mcp server."""
    global mcp_process
    
    with mcp_lock:
        if not mcp_process or mcp_process.poll() is not None:
            return {"success": False, "error": "MCP server is not running"}
        
        try:
            # Try graceful shutdown first
            mcp_process.terminate()
            mcp_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            # Force kill if not responding
            mcp_process.kill()
            mcp_process.wait()
        
        pid = mcp_process.pid
        mcp_process = None
        return {"success": True, "pid": pid}

def get_status():
    """Get the current status of the MCP server."""
    global mcp_process
    
    with mcp_lock:
        is_running = mcp_process is not None and mcp_process.poll() is None
        return {
            "success": True,
            "running": is_running,
            "pid": mcp_process.pid if is_running else None
        }

def cleanup():
    """Clean up the MCP process on exit."""
    global mcp_process
    if mcp_process and mcp_process.poll() is None:
        try:
            os.kill(mcp_process.pid, signal.SIGTERM)
        except:
            pass

# Register cleanup handler
atexit.register(cleanup)

def main():
    """Main loop - read messages from Chrome and respond."""
    while True:
        message = read_message()
        if message is None:
            break
        
        action = message.get('action', '')
        response = {"success": False, "error": "Unknown action"}
        
        if action == 'start':
            args = message.get('args', [])
            response = start_mcp_server(args)
        elif action == 'stop':
            response = stop_mcp_server()
        elif action == 'status':
            response = get_status()
        elif action == 'check_cdp':
            # Check if CDP port is available
            import urllib.request
            try:
                req = urllib.request.urlopen('http://localhost:9222/json/version', timeout=2)
                response = {"success": True, "available": True}
            except:
                response = {"success": True, "available": False}
        else:
            response = {"success": False, "error": f"Unknown action: {action}"}
        
        send_message(response)

if __name__ == '__main__':
    main()
