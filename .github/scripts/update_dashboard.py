#!/usr/bin/env python3
import json
import os
import urllib.request

OWNER = os.environ.get("GITHUB_REPOSITORY_OWNER", "gb7082830-cmyk")
TOKEN = os.environ.get("GITHUB_TOKEN", "")

headers = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "profile-dashboard-updater",
}
if TOKEN:
    headers["Authorization"] = f"Bearer {TOKEN}"

def fetch_json(url):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())

user = fetch_json(f"https://api.github.com/users/{OWNER}")
repos = fetch_json(f"https://api.github.com/users/{OWNER}/repos?per_page=100&sort=updated")
pub_repos = [r for r in repos if not r.get("private")]
total_stars = sum(r.get("stargazers_count", 0) for r in pub_repos)
total_forks = sum(r.get("forks_count", 0) for r in pub_repos)
followers = user.get("followers", 0)
public_count = user.get("public_repos", len(pub_repos))

top_repos = sorted(pub_repos, key=lambda r: (r.get("stargazers_count", 0), r.get("size", 0)), reverse=True)[:4]
lang_counts = {}
for r in pub_repos:
    lang = r.get("language")
    if lang:
        lang_counts[lang] = lang_counts.get(lang, 0) + 1
langs_str = ", ".join(f"{k} ({v})" for k, v in sorted(lang_counts.items(), key=lambda x: -x[1])[:4]) or "TypeScript, Java, Python"

repo_rows = ""
y = 186
for idx, r in enumerate(top_repos):
    name = (r.get("name") or "")[:24]
    stars = r.get("stargazers_count", 0)
    lang = r.get("language") or "Shell"
    bar_w = max(48, min(210, 210 - idx * 38))
    repo_rows += f'''
  <text x="316" y="{y}" fill="#cbd5e1" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11.5">{name}</text>
  <rect x="498" y="{y - 10}" width="210" height="8" rx="4" fill="#0b1f19"/>
  <rect x="498" y="{y - 10}" width="{bar_w}" height="8" rx="4" fill="#00ff88"/>
  <text x="724" y="{y}" fill="#38bdf8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">{lang} • ★{stars}</text>'''
    y += 28

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 320" width="850" height="320">
  <defs>
    <linearGradient id="bgD" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#030709"/>
      <stop offset="100%" stop-color="#04100d"/>
    </linearGradient>
    <pattern id="gridD" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#00ff88" stroke-opacity="0.045" stroke-width="1"/>
    </pattern>
  </defs>
  <rect width="850" height="320" rx="14" fill="url(#bgD)"/>
  <rect width="850" height="320" rx="14" fill="url(#gridD)"/>
  <rect x="1.5" y="1.5" width="847" height="317" rx="13" fill="none" stroke="#00ff88" stroke-opacity="0.45" stroke-width="1.2"/>

  <!-- Left ID Card -->
  <rect x="26" y="24" width="252" height="272" rx="12" fill="#04120e" stroke="#00ff88" stroke-opacity="0.4"/>
  <text x="152" y="48" text-anchor="middle" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">DEVELOPER ID CARD</text>
  <circle cx="152" cy="108" r="36" fill="#06241a" stroke="#00ff88" stroke-width="2"/>
  <path d="M134 114 Q152 94 170 114" fill="none" stroke="#00ff88" stroke-width="2.5"/>
  <circle cx="142" cy="102" r="3" fill="#38bdf8"/>
  <circle cx="162" cy="102" r="3" fill="#38bdf8"/>
  <text x="152" y="172" text-anchor="middle" fill="#00ff88" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="16" font-weight="800">@{OWNER}</text>
  <text x="152" y="194" text-anchor="middle" fill="#94a3b8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">Android &amp; AI Systems</text>
  <text x="152" y="214" text-anchor="middle" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">Local LLM Tooling</text>
  <rect x="64" y="236" width="176" height="30" rx="6" fill="#071e17" stroke="#00ff88" stroke-opacity="0.3"/>
  <text x="152" y="255" text-anchor="middle" fill="#7efcc0" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="11">ARM64 • NODE26 • APK</text>

  <!-- Right Live Telemetry -->
  <text x="304" y="42" fill="#00ff88" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="12.5" font-weight="700">GITHUB TELEMETRY • LIVE</text>
  <text x="822" y="42" text-anchor="end" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">api.github.com</text>

  <rect x="304" y="58" width="122" height="72" rx="10" fill="#041510" stroke="#00ff88" stroke-opacity="0.45"/>
  <text x="320" y="92" fill="#00ff88" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="24" font-weight="800">{public_count}</text>
  <text x="320" y="116" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">PUBLIC REPOS</text>

  <rect x="438" y="58" width="122" height="72" rx="10" fill="#04141b" stroke="#38bdf8" stroke-opacity="0.45"/>
  <text x="454" y="92" fill="#38bdf8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="24" font-weight="800">{followers}</text>
  <text x="454" y="116" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">FOLLOWERS</text>

  <rect x="572" y="58" width="122" height="72" rx="10" fill="#041510" stroke="#00ff88" stroke-opacity="0.45"/>
  <text x="588" y="92" fill="#00ff88" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="24" font-weight="800">{total_forks}</text>
  <text x="588" y="116" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">TOTAL FORKS</text>

  <rect x="706" y="58" width="118" height="72" rx="10" fill="#04141b" stroke="#38bdf8" stroke-opacity="0.45"/>
  <text x="722" y="92" fill="#38bdf8" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="24" font-weight="800">{total_stars}</text>
  <text x="722" y="116" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10">TOTAL STARS</text>

  <text x="304" y="158" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5" font-weight="700">PUBLIC REPOSITORIES</text>
  {repo_rows}

  <text x="304" y="302" fill="#64748b" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="10.5">TOP LANGUAGES: <tspan fill="#7efcc0">{langs_str}</tspan></text>
</svg>
'''

os.makedirs("svg", exist_ok=True)
with open("svg/dashboard.svg", "w", encoding="utf-8") as f:
    f.write(svg)
print("Updated svg/dashboard.svg")
