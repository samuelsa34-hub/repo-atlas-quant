import re, json, sys
from pathlib import Path
from urllib.parse import urlsplit

def collect(text):
    links, repos = {}, {}
    for value in re.findall(r"""(?i)(?:https?://|\b(?:www\.)?github\.com/)[^\s<>"'«»]+""", text):
        # Social posts often abbreviate links. Never invent a repository from a prefix.
        if "…" in value or "..." in value:
            continue
        url = value.rstrip(".,;:!?]…")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1]
        if "://" not in url:
            url = "https://" + url
        try:
            parsed = urlsplit(url)
            host = parsed.hostname
        except ValueError:
            continue
        if not host:
            continue
        links[url] = None
        if host in ("github.com", "www.github.com"):
            match = re.match(r"^/([\w-]+)/([\w.-]+)(?:/|$)", parsed.path)
            if match and match[1].lower() not in ("orgs","users","topics","search","settings","features","marketplace","collections","sponsors"):
                name = re.sub(r"\.git$", "", match[0].strip("/"), flags=re.I)
                repos.setdefault(name.lower(), "https://github.com/" + name)
    return {"depots": list(repos.values()), "liens": list(links)}

if __name__ == "__main__":
    data = collect(Path(sys.argv[1]).read_text(encoding="utf-8"))
    lines = ["# Ressources à vérifier"]
    for key, title in [("depots", "Dépôts GitHub"), ("liens", "Liens d’origine")]:
        lines += ["", f"## {title} ({len(data[key])})", ""]
        lines.extend("- <" + url + ">" for url in data[key])
    Path("extraction.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
    Path("extraction.json").write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
