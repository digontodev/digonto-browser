"""What the address bar does with what you type: a web address, a file, or a search."""
import ipaddress
import os
import re
import socket
import time
from urllib.parse import quote_plus

ENGINES = {
    # private search that runs on this PC (DigontoOS: package digonto-search, Settings -> Privacy switches it)
    "digonto": ("Digonto Search (this PC)", "http://127.0.0.1:8888/search?q={}"),
    "duckduckgo": ("DuckDuckGo", "https://duckduckgo.com/?q={}"),
    "startpage": ("Startpage", "https://www.startpage.com/do/search?q={}"),
    "brave": ("Brave Search", "https://search.brave.com/search?q={}"),
    "ecosia": ("Ecosia", "https://www.ecosia.org/search?q={}"),
    "google": ("Google", "https://www.google.com/search?q={}"),
    "bing": ("Bing", "https://www.bing.com/search?q={}"),
    "qwant": ("Qwant", "https://www.qwant.com/?q={}"),
}
NEWTAB = "digonto://newtab"

_TLD = re.compile(r"^[^\s/]+\.[a-z]{2,63}(:\d+)?(/.*)?$", re.I)
# endings that are files, not web domains ("notes.txt" is a search, not https://notes.txt)
_FILE_ENDS = {"txt", "pdf", "jpg", "jpeg", "png", "gif", "webp", "exe", "doc", "docx", "xls", "xlsx", "ppt", "pptx",
              "mp3", "mp4", "wav", "html", "htm", "json", "csv", "svg", "dmg", "deb", "rar", "7z", "iso", "dll", "ini", "log"}
_SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)


LOCAL = ("127.0.0.1", 8888)
_local_seen = [0.0, False]                 # when we last looked, and the answer


def local_search_on():
    """Digonto Search answers on this PC (asked at most every 10 s; a closed port answers at once)"""
    now = time.monotonic()
    if now - _local_seen[0] < 10:
        return _local_seen[1]
    try:
        with socket.create_connection(LOCAL, timeout=0.15):
            ok = True
    except OSError:
        ok = False
    _local_seen[:] = [now, ok]
    return ok


def local_search_installed():
    return os.path.exists("/opt/digonto-search/bin/digonto-search-front") or os.path.exists(
        "/usr/bin/digonto-search-switch")


def default_engine():
    """new users: Digonto Search where it is installed (DigontoOS), else DuckDuckGo"""
    return "digonto" if local_search_installed() else "duckduckgo"


def engine(key):
    """the engine really used: Digonto Search falls back to DuckDuckGo while it is switched off"""
    if key == "auto":
        key = default_engine()
    if key == "digonto" and not local_search_on():
        return "duckduckgo"
    return key if key in ENGINES else "duckduckgo"


def search_url(text, engine_key="duckduckgo"):
    tmpl = ENGINES[engine(engine_key)][1]
    return tmpl.format(quote_plus(text))


def _is_host(s):
    host = s.split("/", 1)[0].split(":", 1)[0]
    if host == "localhost":
        return True
    try:
        ipaddress.ip_address(host.strip("[]"))
        return True
    except ValueError:
        return False


def fix(text, engine="duckduckgo"):
    """the text from the address bar -> the address to open"""
    t = (text or "").strip()
    if not t:
        return NEWTAB
    if t.startswith("?"):                                   # "?word" = always search
        return search_url(t[1:].strip(), engine)
    if " " in t and not _SCHEME.match(t):
        return search_url(t, engine)
    if _SCHEME.match(t) and not re.match(r"^[^/]+:\d+(/|$)", t):   # has a scheme (but "host:8080" is not one)
        low = t.lower()
        if low.startswith(("http:", "https:", "file:", "digonto:", "view-source:", "about:", "data:", "ftp:", "mailto:")):
            return t
        if low.startswith("chrome:"):
            return t
        return search_url(t, engine)
    if t.startswith(("/", "~")) or re.match(r"^[a-zA-Z]:\\", t):
        p = os.path.expanduser(t)
        if os.path.exists(p):
            return "file:///" + os.path.abspath(p).replace("\\", "/").lstrip("/")
    if _is_host(t):
        return "http://" + t
    if _TLD.match(t):
        end = t.split("/", 1)[0].split(":", 1)[0].rsplit(".", 1)[-1].lower()
        if end in _FILE_ENDS and "/" not in t:
            return search_url(t, engine)
        return "https://" + t
    return search_url(t, engine)


def pretty(url):
    """how the address is shown when you are not typing"""
    if url.startswith(NEWTAB) or url in ("about:blank", ""):
        return ""
    return url
