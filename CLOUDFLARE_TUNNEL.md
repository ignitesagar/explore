# Sharing this site with Cloudflare Tunnel

Your Flask app runs on **port 5001**. Use a Cloudflare **Quick Tunnel** to get a public HTTPS URL (no account required).

## 1. Install cloudflared (one-time)

**macOS with Homebrew:**
```bash
brew install cloudflared
```

**macOS without Homebrew** – download the binary directly. In Terminal, run **one** of these (Apple Silicon = arm64, Intel = amd64):

**Apple Silicon (M1/M2/M3):**
```bash
cd ~/Downloads
curl -L -o cloudflared.tgz https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-arm64.tgz
tar -xzf cloudflared.tgz
chmod +x cloudflared
sudo mv cloudflared /usr/local/bin/
```

**Intel Mac:**
```bash
cd ~/Downloads
curl -L -o cloudflared.tgz https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-darwin-amd64.tgz
tar -xzf cloudflared.tgz
chmod +x cloudflared
sudo mv cloudflared /usr/local/bin/
```

If you prefer not to use `sudo`, skip the last line and run `./cloudflared` from the folder where you extracted it (e.g. `~/Downloads/cloudflared tunnel --url http://localhost:5001`).

## 2. Start your site and the tunnel

**Terminal 1 – start the Flask app:**
```bash
cd /Users/sagarg/Desktop/explore
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**Terminal 2 – start the tunnel:**
```bash
cloudflared tunnel --url http://localhost:5001
```

After a few seconds you’ll see something like:
```text
Your quick Tunnel has been created! Visit it at:
https://random-words-here.trycloudflare.com
```

Share that URL with your friends. The tunnel stays up as long as both the Flask app and the `cloudflared` process are running.

## One-liner (app already running)

If the app is already running on port 5001:
```bash
cloudflared tunnel --url http://localhost:5001
```

## Custom URL (named tunnel)

Quick Tunnels always give a random `*.trycloudflare.com` URL. To use **your own URL** (e.g. `explore.mydomain.com`), you need a **named tunnel**.

**Requirements:**
- Free [Cloudflare account](https://dash.cloudflare.com/sign-up)
- A **domain** you own, added to Cloudflare (nameservers pointed to Cloudflare)

**Steps:**

1. **Log in and pick your domain**
   ```bash
   cloudflared tunnel login
   ```
   A browser opens; sign in and choose the domain you want to use for the tunnel.

2. **Create a named tunnel**
   ```bash
   cloudflared tunnel create explore
   ```
   Note the tunnel **UUID** from the output (and that a credentials file was created in `~/.cloudflared/`).

3. **Create a config file** at `~/.cloudflared/config.yml`:
   ```yaml
   url: http://localhost:5001
   tunnel: <TUNNEL-UUID>
   credentials-file: /Users/sagarg/.cloudflared/<TUNNEL-UUID>.json
   ```
   Replace `<TUNNEL-UUID>` with the UUID from step 2, and fix the path if your username isn’t `sagarg`.

4. **Route a hostname to the tunnel** (choose a subdomain you want, e.g. `explore` → `explore.yourdomain.com`):
   ```bash
   cloudflared tunnel route dns explore explore.yourdomain.com
   ```
   Use your actual domain instead of `yourdomain.com`.

5. **Run the tunnel**
   ```bash
   cloudflared tunnel run explore
   ```
   Your site will be available at `https://explore.yourdomain.com` (or whatever hostname you set in step 4).

After this, the URL stays the same whenever you run the tunnel. You can run `cloudflared tunnel run explore` from any terminal; keep the Flask app running in another.

---

## Notes

- **No Cloudflare account** needed for Quick Tunnels (random URL).
- **Custom URL** requires a free Cloudflare account and a domain on Cloudflare (named tunnel).
