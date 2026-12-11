"""Fetch live GitHub profile metrics and render light/dark SVG activity cards + README section."""
import json
import os
import re
import urllib.request
from pathlib import Path

USERNAME = os.getenv("GITHUB_USERNAME", "Dilnawaz-ai")
ROOT = Path(__file__).resolve().parent.parent


def gh_get(path: str):
    url = f"https://api.github.com{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "Dilnawaz-ai-profile-updater",
    }
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def render_card(theme: str, public_repos: int, total_stars: int, top_langs: list[str], latest_repo: str) -> str:
    dark = theme == "dark"
    bg = "#0d1117" if dark else "#ffffff"
    border = "#30363d" if dark else "#d0d7de"
    title_c = "#f0f6fc" if dark else "#1f2328"
    muted_c = "#8b949e" if dark else "#656d76"
    accent = "#38bdf8" if dark else "#0b6477"
    pill_bg = "#161b22" if dark else "#f6f8fa"
    langs_text = " · ".join(top_langs[:4]) if top_langs else "Java · Python · TypeScript"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 165" width="640" height="165" role="img" aria-label="GitHub engineering summary for {USERNAME}">
  <rect x="1" y="1" width="638" height="163" rx="12" fill="{bg}" stroke="{border}" stroke-width="1.5" />
  <text x="24" y="34" font-family="ui-sans-serif, system-ui, -apple-system, sans-serif" font-size="14" font-weight="700" fill="{title_c}">GitHub Snapshot · @{USERNAME}</text>
  <text x="616" y="34" text-anchor="end" font-family="ui-monospace, monospace" font-size="11" fill="{accent}">LIVE API SYNC</text>

  <rect x="24" y="52" width="184" height="62" rx="8" fill="{pill_bg}" stroke="{border}" />
  <text x="38" y="76" font-family="ui-sans-serif, system-ui, sans-serif" font-size="11" fill="{muted_c}">Public Repositories</text>
  <text x="38" y="102" font-family="ui-monospace, monospace" font-size="22" font-weight="700" fill="{title_c}">{public_repos}</text>

  <rect x="228" y="52" width="184" height="62" rx="8" fill="{pill_bg}" stroke="{border}" />
  <text x="242" y="76" font-family="ui-sans-serif, system-ui, sans-serif" font-size="11" fill="{muted_c}">Flagship System</text>
  <text x="242" y="101" font-family="ui-monospace, monospace" font-size="16" font-weight="700" fill="{accent}">{latest_repo}</text>

  <rect x="432" y="52" width="184" height="62" rx="8" fill="{pill_bg}" stroke="{border}" />
  <text x="446" y="76" font-family="ui-sans-serif, system-ui, sans-serif" font-size="11" fill="{muted_c}">Total Stars</text>
  <text x="446" y="102" font-family="ui-monospace, monospace" font-size="22" font-weight="700" fill="{title_c}">{total_stars}</text>

  <text x="24" y="142" font-family="ui-monospace, monospace" font-size="12" fill="{muted_c}">Core Languages: <tspan fill="{title_c}">{langs_text}</tspan></text>
</svg>
"""


def main() -> None:
    user = gh_get(f"/users/{USERNAME}")
    repos = gh_get(f"/users/{USERNAME}/repos?per_page=100&sort=updated")
    own_repos = [r for r in repos if not r.get("fork") and r["name"].lower() != USERNAME.lower()]

    public_repos = int(user.get("public_repos", len(own_repos)))
    total_stars = sum(int(r.get("stargazers_count", 0)) for r in own_repos)
    lang_counts: dict[str, int] = {}
    for r in own_repos:
        lang = r.get("language")
        if lang:
            lang_counts[lang] = lang_counts.get(lang, 0) + 1
    top_langs = [k for k, _ in sorted(lang_counts.items(), key=lambda kv: kv[1], reverse=True)]
    flagship = "opspilot-ai" if any(r["name"] == "opspilot-ai" for r in own_repos) else (own_repos[0]["name"] if own_repos else "opspilot-ai")

    assets = ROOT / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    for theme in ("light", "dark"):
        (assets / f"activity-card-{theme}.svg").write_text(
            render_card(theme, public_repos, total_stars, top_langs, flagship),
            encoding="utf-8",
        )

    prs_data = gh_get(f"/search/issues?q=is:pr+author:{USERNAME}+is:public&sort=updated&per_page=10")
    prs = prs_data.get("items", [])

    lines = [
        f"**{public_repos} public repositories** · **{len(prs)} pull requests** · Flagship: [**{flagship}**](https://github.com/{USERNAME}/{flagship})",
        "",
    ]
    if prs:
        lines.append("**Recent Pull Requests**")
        lines.append("")
        for pr in prs[:6]:
            repo_full = pr.get("repository_url", "").split("/repos/")[-1]
            if pr.get("pull_request", {}).get("merged_at"):
                state = "MERGED"
            elif pr.get("state") == "open":
                state = "OPEN"
            else:
                state = "CLOSED"
            lines.append(f"- [{repo_full} #{pr['number']} — {pr['title']}]({pr['html_url']}) `{state}`")
        lines.append("")

    lines.append("**Public Repositories**")
    lines.append("")
    for r in own_repos[:5]:
        desc = r.get("description") or "Engineering repository"
        lang = r.get("language") or "Multi-stack"
        lines.append(f"- [**{r['name']}**]({r['html_url']}) `{lang}` — {desc}")
    lines.append("")
    lines.append("<sub>Updated automatically from the GitHub API.</sub>")
    block = "\n".join(lines)

    readme_path = ROOT / "README.md"
    content = readme_path.read_text(encoding="utf-8")
    updated = re.sub(
        r"<!-- activity:start -->.*?<!-- activity:end -->",
        f"<!-- activity:start -->\n\n{block}\n\n<!-- activity:end -->",
        content,
        flags=re.DOTALL,
    )
    readme_path.write_text(updated, encoding="utf-8")


if __name__ == "__main__":
    main()
