"""Snapshot de dados públicos para visualizar os cards antes de ativar o token.

O workflow usa build_stats.py, que consulta a API GraphQL autenticada.
"""
import concurrent.futures
import json
import os
import re
import ssl
import sys
import urllib.request
from pathlib import Path

from build_stats import build_3d, build_heatmap, build_languages, build_overview

USER = "FilipeBandeira"
CERT = os.getenv("CODEX_PROXY_CERT")
SSL = ssl.create_default_context(cafile=CERT) if CERT else ssl.create_default_context()


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "FilipeBandeira-profile-preview"})
    with urllib.request.urlopen(req, timeout=30, context=SSL) as response:
        return response.read()


def main():
    page = get(f"https://github.com/users/{USER}/contributions").decode()
    days = []
    for date, tooltip in re.findall(
        r'data-date="(\d{4}-\d\d-\d\d)"[^>]*></td>\s*<tool-tip[^>]*>(.*?)</tool-tip>',
        page, re.S,
    ):
        value = re.search(r"(\d+) contributions?", tooltip)
        days.append((date, int(value.group(1)) if value else 0))
    match = re.search(r'<h2[^>]*>\s*(\d+)\s+contributions', page)
    if not match or len(days) < 350:
        raise RuntimeError("Calendário público incompleto; não atualizar SVGs.")
    repos = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"))
    if len(repos) >= 100:
        raise RuntimeError("Lista de repositórios paginada; atualizar coletor.")
    owned = [repo for repo in repos if not repo["fork"]]
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        sizes = list(pool.map(lambda repo: json.loads(get(repo["languages_url"])), owned))
    weights = {}
    excluded = {"Jupyter Notebook", "TeX", "Shell", "Dockerfile", "Makefile"}
    for raw in sizes:
        relevant = {name: size for name, size in raw.items() if name not in excluded}
        total = sum(relevant.values())
        if total:
            for name, size in relevant.items():
                weights[name] = weights.get(name, 0) + size / total
    colors = {"Python": "#3572a5", "Java": "#b07219", "C#": "#178600",
              "JavaScript": "#f1e05a", "TypeScript": "#3178c6", "C++": "#f34b7d"}
    denominator = sum(weights.values()) or 1
    data = {
        "since": 2022, "total": "—", "commits": "—", "last_year": int(match.group(1)),
        "repos": len(repos), "public_repos": len(repos),
        "languages": sorted(((key, colors.get(key, "#8b949e"), value*100/denominator)
                             for key, value in weights.items()), key=lambda item: -item[2]),
        "days": sorted(days), "updated": max(date for date, _ in days),
    }
    out = Path(__file__).resolve().parents[1] / "assets" / "profile"
    for filename, render in (("stats.svg", build_overview), ("langs.svg", build_languages),
                             ("heatmap.svg", build_heatmap), ("heatmap-3d.svg", build_3d)):
        (out / filename).write_text(render(data), encoding="utf-8")
    print(f"Snapshot público: {len(days)} dias, {len(repos)} repositórios, "
          f"{data['last_year']} contribuições no ano.")


if __name__ == "__main__":
    main()
