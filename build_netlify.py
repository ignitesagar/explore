#!/usr/bin/env python3
"""Build a static version of the site for Netlify (no Flask needed)."""
import os
import shutil

DIST = "dist"

def main():
    os.makedirs(os.path.join(DIST, "css"), exist_ok=True)
    os.makedirs(os.path.join(DIST, "js"), exist_ok=True)

    shutil.copy("static/css/style.css", os.path.join(DIST, "css", "style.css"))
    shutil.copy("static/js/main.js", os.path.join(DIST, "js", "main.js"))

    with open("templates/index.html") as f:
        html = f.read()
    html = html.replace("{{ url_for('static', filename='css/style.css') }}", "/css/style.css")
    html = html.replace('{{ url_for(\'static\', filename=\'css/style.css\') }}', "/css/style.css")
    html = html.replace("{{ url_for('static', filename='js/main.js') }}", "/js/main.js")
    html = html.replace('{{ url_for(\'static\', filename=\'js/main.js\') }}', "/js/main.js")

    with open(os.path.join(DIST, "index.html"), "w") as f:
        f.write(html)

    print(f"Built static site in {DIST}/")

if __name__ == "__main__":
    main()
