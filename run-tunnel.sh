#!/usr/bin/env bash
# Start a Cloudflare Quick Tunnel to share this site.
# Run the Flask app first (python app.py) in another terminal.

set -e
if ! command -v cloudflared &> /dev/null; then
  echo "cloudflared not found. Install with: brew install cloudflared"
  exit 1
fi
echo "Starting tunnel to http://localhost:5001 ..."
echo "Make sure the Flask app is running (python app.py) in another terminal."
echo ""
cloudflared tunnel --url http://localhost:5001
