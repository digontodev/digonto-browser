# TODO – Digonto Browser (Qt WebEngine). Plan by Razaur + Claude. Digonto AI: in order, tick [x], commit each step.
Goal: close to Chrome in features and feel, private by default. Test every step by starting the app (offscreen
screenshot is fine) and with the release build on GitHub. After 5 failed tries: write under "## Blocked" and stop.

## 1. Search and AI (first)
- [ ] Default search engine: the local Digonto Search `http://127.0.0.1:8888/search?q=%s` (on DigontoOS). If it isn't reachable, fall back to the user's home server, or DuckDuckGo. Settings → Search lets the user choose and add engines.
- [ ] Address bar suggestions from Digonto Search (`/autocompleter?q=`) plus history and bookmarks.
- [ ] Digonto AI bridge: copy `digonto-browser/digonto_ai_bridge.py` + `page-agent.js` from the repo digontodev/digonto-ai-extension, and call `digonto_ai_bridge.install(main_window)`. Add a toolbar button "Digonto AI" (connect with the server address and a device token, online status).
- [ ] An AI side panel: open the user's Digonto AI chat (https://<server>:3000) in a side panel next to the page, like Chrome's side panel.

## 2. Chrome-like basics
- [ ] Tabs: drag to reorder, pin, mute, duplicate, tab groups with colours, restore closed tab (Ctrl+Shift+T), restore the last session.
- [ ] Profiles (separate cookies and history), and a private window.
- [ ] Downloads page and download bubble; resume; open folder.
- [ ] History page with search; bookmarks bar and manager; import from Chrome and Firefox (bookmarks, passwords as CSV).
- [ ] Password manager: save and fill, stored encrypted with the system keyring; never synced to anyone else.
- [ ] Find in page, zoom per site, print / save as PDF, view source, DevTools (F12).
- [ ] Site settings: camera, microphone, location, notifications, pop-ups – asked per site, with a padlock menu.
- [ ] Reader mode, picture-in-picture for video, full screen.

## 3. Privacy (Digonto first)
- [ ] Built-in tracker and ad blocking (the filters in assets/filters), with a per-site off switch and a blocked counter.
- [ ] Send no telemetry; HTTPS-only mode; clear data on exit (option); fingerprinting protection (option).

## 4. Look and speed
- [ ] Digonto glass look with the DigontoOS theme (Dusk / Night Sky) on DigontoOS; Dusk on the other OSes.
- [ ] Start time under 1 s for a warm start; lazy-load background tabs; memory saver for unused tabs.
- [ ] Sync bookmarks, history and passwords only via the user's own Digonto Sync folder (later, optional).
