# Deploy this site to Netlify

The site is built as a **static** version (HTML, CSS, JS) so Netlify can host it for free—no server needed.

## Option A: Deploy with Git (recommended)

1. **Push this project to GitHub** (create a repo and push your code).
2. Go to [app.netlify.com](https://app.netlify.com) and sign in (free account).
3. Click **Add new site** → **Import an existing project** → **GitHub** and choose your repo.
4. Netlify will read `netlify.toml` and use:
   - **Build command:** `python3 build_netlify.py`
   - **Publish directory:** `dist`
5. Click **Deploy site**.  
   After the build, you’ll get a URL like `https://random-name-123.netlify.app`. You can change it in **Site settings** → **Domain management**.

Every push to your main branch will trigger a new deploy.

---

## Option B: Drag-and-drop (no Git)

1. **Build the site locally:**
   ```bash
   cd /Users/sagarg/Desktop/explore
   python3 build_netlify.py
   ```
2. Go to [app.netlify.com](https://app.netlify.com) → **Add new site** → **Deploy manually**.
3. Drag the **`dist`** folder onto the deploy zone.  
   Don’t drag the whole project—only the `dist` folder.

You’ll get a live URL right away. To update the site, run `python3 build_netlify.py` again and drag the new `dist` folder to Netlify.

---

## Custom domain

In Netlify: **Site settings** → **Domain management** → **Add custom domain** and follow the steps (you can use a domain you own or a free Netlify subdomain).
