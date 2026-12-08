# Pressure Wash of Palm Beach demo site (preview)

Spec redesign of the Pressure Wash of Palm Beach website, built by tsKaizen as a demo. This is not the official site; the live site is at https://pressurewashofpalmbeach.com/.

- Open `index.html` in a browser, or serve the folder: `python3 -m http.server 5181`
- Pages are generated from `tools/build.py` (`python3 tools/build.py`). Edit content there; `styles.css` holds the navy and cyan palette tokens.
- `concepts/logos.html` shows the demo logo on light, navy and cyan.
- `img/pwpb/` holds job photos from the live site.

Every page carries `noindex,nofollow`, and the forms are in demo mode (they do not send).
