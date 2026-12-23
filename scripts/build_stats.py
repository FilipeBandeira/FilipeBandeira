"""Atualiza os quatro SVGs de atividade usando a API oficial do GitHub.

O token só é lido da variável GH_TOKEN. Nunca é escrito em arquivo ou log.
Com um token sem acesso às contribuições privadas, os números representam
apenas as contribuições que a API expõe para aquela credencial.
"""
import json
import math
import os
import urllib.request
from datetime import date, datetime, timedelta, timezone
from html import escape
from pathlib import Path

USER = os.getenv("GH_USER", "FilipeBandeira")
OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "profile"
TOKEN = os.getenv("GH_TOKEN")
COLORS = {"bg": "#0a0b10", "panel": "#11131b", "border": "#23273a",
          "text": "#e6e7ee", "muted": "#7d8197", "violet": "#a78bfa",
          "cyan": "#22d3ee", "green": "#4ade80", "pink": "#f472b6"}
MONO = "'JetBrains Mono','Cascadia Code',Consolas,monospace"
SANS = "'Segoe UI',Inter,Roboto,Arial,sans-serif"
LANG_COLORS = {"Python": "#3572a5", "C#": "#178600", "C++": "#f34b7d",
               "Java": "#b07219", "TypeScript": "#3178c6",
               "JavaScript": "#f1e05a", "HTML": "#e34c26", "CSS": "#563d7c"}


def request(query, variables):
    if not TOKEN:
        raise RuntimeError("GH_TOKEN ausente: crie o segredo METRICS_TOKEN no GitHub.")
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql", body,
        {"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json",
         "User-Agent": "FilipeBandeira-profile-stats"})
    with urllib.request.urlopen(req, timeout=45) as response:
        payload = json.load(response)
    if payload.get("errors"):
        raise RuntimeError(f"Erro GraphQL: {payload['errors']}")
    return payload["data"]


YEAR = """query($login:String!,$from:DateTime!,$to:DateTime!){
  user(login:$login){createdAt contributionsCollection(from:$from,to:$to){
    totalCommitContributions totalPullRequestContributions
    contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}
  }}
}"""
REPOS = """query($login:String!,$cursor:String){
  user(login:$login){repositories(first:100,after:$cursor,
    ownerAffiliations:OWNER,privacy:PUBLIC){pageInfo{hasNextPage endCursor}
    nodes{name isFork isPrivate languages(first:12,orderBy:{field:SIZE,direction:DESC}){
      edges{size node{name color}}
    }}}}
}"""


def collect(now=None):
    now = now or datetime.now(timezone.utc)
    beginning = now - timedelta(days=364)
    current = request(YEAR, {"login": USER, "from": beginning.isoformat(),
                             "to": now.isoformat()})["user"]
    if not current:
        raise RuntimeError(f"Conta {USER} não encontrada")
    created = int(current["createdAt"][:4])
    collection = current["contributionsCollection"]
    years = range(created, now.year + 1)
    total = commits = prs = 0
    for year in years:
        y = request(YEAR, {"login": USER, "from": f"{year}-01-01T00:00:00Z",
                           "to": f"{year}-12-31T23:59:59Z"})["user"]["contributionsCollection"]
        total += y["contributionCalendar"]["totalContributions"]
        commits += y["totalCommitContributions"]
        prs += y["totalPullRequestContributions"]
    repository_count = 0
    public_count = 0
    language_sizes = {}
    language_colors = {}
    cursor = None
    while True:
        page = request(REPOS, {"login": USER, "cursor": cursor})["user"]["repositories"]
        for repo in page["nodes"]:
            repository_count += 1
            public_count += not repo["isPrivate"]
            if repo["isFork"]:
                continue
            edges = repo["languages"]["edges"]
            relevant = [e for e in edges if e["node"]["name"] not in
                        {"Jupyter Notebook", "TeX", "Shell", "Dockerfile", "Makefile"}]
            size = sum(e["size"] for e in relevant)
            if not size:
                continue
            # Cada repositório tem o mesmo peso, como na referência.
            for edge in relevant:
                language = edge["node"]["name"]
                language_sizes[language] = language_sizes.get(language, 0) + edge["size"] / size
                language_colors[language] = edge["node"]["color"] or LANG_COLORS.get(language, "#8b949e")
        if not page["pageInfo"]["hasNextPage"]:
            break
        cursor = page["pageInfo"]["endCursor"]
    denominator = sum(language_sizes.values()) or 1
    languages = sorted(((name, language_colors[name], value * 100 / denominator)
                        for name, value in language_sizes.items()), key=lambda item: -item[2])
    days = [(d["date"], d["contributionCount"])
            for week in collection["contributionCalendar"]["weeks"] for d in week["contributionDays"]]
    return {"since": created, "total": total, "commits": commits, "prs": prs,
            "last_year": collection["contributionCalendar"]["totalContributions"],
            "repos": repository_count, "public_repos": public_count,
            "languages": languages, "days": days, "updated": now.date().isoformat()}


def label(x, y, value, size=13, color=None, font=MONO, weight=400, anchor="start"):
    color = color or COLORS["text"]
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}">'
            f'{escape(str(value))}</text>')


def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title, quote=True)}">'
            f'<title>{escape(title)}</title>{body}</svg>\n')


def card_frame(w, h):
    return (f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" '
            f'fill="{COLORS["panel"]}" stroke="{COLORS["border"]}"/>')


def build_overview(data):
    vals = [(data["total"], "CONTRIBUIÇÕES", f"desde {data['since']}", COLORS["violet"]),
            (data["commits"], "COMMITS", "visíveis ao token", COLORS["cyan"]),
            (data["last_year"], "NO ÚLTIMO ANO", "contribuições", COLORS["green"]),
            (data["repos"], "REPOSITÓRIOS", "públicos", COLORS["pink"])]
    body = []
    for i, (number, title, subtitle, color) in enumerate(vals):
        x = i * 225
        body.append(f'<g opacity="1"><animate attributeName="opacity" from="0" to="1" '
                    f'dur=".5s" begin="{.15+i*.15:.2f}s" fill="freeze"/>'
                    f'<rect x="{x+.5}" y=".5" width="204" height="169" rx="12" '
                    f'fill="{COLORS["panel"]}" stroke="{COLORS["border"]}"/>'
                    f'<rect x="{x+20}" y="22" width="26" height="4" rx="2" fill="{color}"/>')
        formatted = f"{number:,}".replace(",", ".") if isinstance(number, int) else number
        body.append(label(x+20, 92, formatted, 46, font=SANS, weight=800))
        body.append(label(x+20, 124, title, 11.5, color, weight=700))
        body.append(label(x+20, 145, subtitle, 12.5, COLORS["muted"]))
        body.append("</g>")
    return svg(880, 170, "Atividade de Filipe Bandeira: dados do GitHub", "".join(body))


def build_languages(data):
    top = data["languages"][:7]
    remaining = max(0, 100 - sum(item[2] for item in top))
    if remaining > .5:
        top.append(("Outras", "#3b4058", remaining))
    body = [card_frame(880, 150),
            label(24, 38, "LINGUAGENS MAIS USADAS", 11.5, COLORS["violet"], weight=700),
            label(856, 38, "média entre os projetos", 11.5, COLORS["muted"], anchor="end"),
            '<defs><clipPath id="bar"><rect x="24" y="54" width="832" height="12" rx="6"/></clipPath></defs>',
            '<rect x="24" y="54" width="832" height="12" rx="6" fill="#1b1f2e"/>']
    pos = 24
    for name, color, percent in top:
        width = 832*percent/100
        body.append(f'<rect x="{pos:.1f}" y="54" width="{width:.1f}" height="12" '
                    f'fill="{color}" clip-path="url(#bar)"/>')
        pos += width
    for i, (name, color, percent) in enumerate(top):
        row, col = divmod(i, 4)
        x, y = 24+col*214, 98+row*28
        body.append(f'<circle cx="{x+5}" cy="{y-4}" r="5" fill="{color}"/>')
        body.append(label(x+18, y, name, 12, COLORS["text"]))
        body.append(label(x+190, y, f"{percent:.1f}%", 12, COLORS["muted"], anchor="end"))
    return svg(880, 150, "Linguagens dos repositórios próprios no GitHub", "".join(body))


def intensity(count):
    return ("#1b1f2e" if count == 0 else
            COLORS["violet"] if count < 3 else
            COLORS["cyan"] if count < 7 else
            COLORS["green"] if count < 14 else "#fbbf24")


def build_heatmap(data):
    days = data["days"]
    body = [card_frame(880, 200),
            label(24, 35, "CONTRIBUIÇÕES NO ÚLTIMO ANO", 11.5, COLORS["violet"], weight=700),
            label(856, 35, f"até {data['updated']}", 11, COLORS["muted"], anchor="end")]
    if not days:
        return svg(880, 200, "Sem dados do calendário", "".join(body))
    first_weekday = datetime.fromisoformat(days[0][0]).weekday()
    sunday_offset = (first_weekday+1) % 7
    for i, (date, count) in enumerate(days):
        column, row = divmod(i+sunday_offset, 7)
        x, y = 40+column*15, 62+row*15
        if x > 856:
            continue
        body.append(f'<rect x="{x}" y="{y}" width="11" height="11" rx="2" '
                    f'fill="{intensity(count)}"><title>{date}: {count}</title></rect>')
    body.append(label(24, 183, "MENOS", 10.5, COLORS["muted"]))
    for i, count in enumerate((0, 1, 3, 7, 14)):
        body.append(f'<rect x="{75+i*16}" y="174" width="11" height="11" rx="2" fill="{intensity(count)}"/>')
    body.append(label(167, 183, "MAIS", 10.5, COLORS["muted"]))
    return svg(880, 200, "Calendário de contribuições no último ano", "".join(body))


def build_3d(data):
    # Alinha a grade pelo domingo de cada semana, inclusive nas semanas parciais.
    grouped = {}
    for iso_day, count in data["days"]:
        calendar_day = date.fromisoformat(iso_day)
        sunday = calendar_day - timedelta(days=(calendar_day.weekday() + 1) % 7)
        grouped.setdefault(sunday, []).append((calendar_day, count))
    weeks = sorted(grouped)[-53:]
    maximum = max((count for days in grouped.values() for _, count in days), default=1) or 1
    shades = ("#1b1f2e", "#3b2a6b", "#5b3fb0", "#8b6cf0", "#c4b5fd")
    block_size = .78

    def point(week, weekday, height=0):
        return 92 + week*13.6 - weekday*8, 150 + week*2.2 + weekday*7 - height

    def coordinates(*vertices):
        return " ".join(f"{x:.1f},{y:.1f}" for x, y in vertices)

    def faces(week, weekday, height):
        a = point(week, weekday, height)
        b = point(week+block_size, weekday, height)
        c = point(week+block_size, weekday+block_size, height)
        d = point(week, weekday+block_size, height)
        base_c = point(week+block_size, weekday+block_size)
        base_d = point(week, weekday+block_size)
        base_b = point(week+block_size, weekday)
        return (coordinates(a, b, c, d),
                coordinates(base_d, base_c, c, d),
                coordinates(base_b, base_c, c, b))

    def shade(hex_color, factor):
        channels = (int(hex_color[i:i+2], 16) for i in (1, 3, 5))
        return "#" + "".join(f"{int(channel*factor):02x}" for channel in channels)

    def level(count):
        if count == 0:
            return 0
        ratio = math.sqrt(count / maximum)
        return 1 if ratio <= .2 else 2 if ratio <= .4 else 3 if ratio <= .65 else 4

    body = [card_frame(880, 350),
            label(24, 38, "CONTRIBUIÇÕES NO ÚLTIMO ANO · 3D", 11.5, COLORS["violet"], weight=700),
            label(856, 38, f'{data["last_year"]} contribuições', 12.5, COLORS["text"], anchor="end")]
    week_count = len(weeks)
    floor = coordinates(point(-.3, -.3), point(week_count+.1, -.3),
                        point(week_count+.1, 7.1), point(-.3, 7.1))
    body.append(f'<polygon points="{floor}" fill="#0d0f16" stroke="{COLORS["border"]}"/>')

    cells = []
    for week_index, sunday in enumerate(weeks):
        for calendar_day, count in grouped[sunday]:
            weekday = (calendar_day.weekday() + 1) % 7
            cells.append((week_index+weekday, week_index, weekday, calendar_day, count))
    cells.sort()
    for _, week_index, weekday, calendar_day, count in cells:
        color = shades[level(count)]
        height = 2 if count == 0 else 4 + 92*math.sqrt(count / maximum)
        surface = faces(week_index, weekday, height)
        fills = (color, shade(color, .62), shade(color, .42))
        if count:
            flat = faces(week_index, weekday, 2)
            delay = .25 + week_index*.03
            pieces = []
            for face, initial, fill in zip(surface, flat, fills):
                pieces.append(f'<polygon points="{face}" fill="{fill}">'
                              f'<animate attributeName="points" from="{initial}" to="{face}" '
                              f'dur=".6s" begin="{delay:.2f}s" fill="freeze"/></polygon>')
            body.append(f'<g opacity="0"><set attributeName="opacity" to="1" '
                        f'begin="{delay:.2f}s" fill="freeze"/>{"".join(pieces)}'
                        f'<title>{calendar_day.isoformat()}: {count} contribuições</title></g>')
        else:
            body.append('<g>' + "".join(f'<polygon points="{face}" fill="{fill}"/>'
                                          for face, fill in zip(surface, fills))
                        + f'<title>{calendar_day.isoformat()}: nenhuma contribuição</title></g>')

    month_names = ("jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez")
    last_month = None
    for week_index, sunday in enumerate(weeks):
        first_day = grouped[sunday][0][0]
        if first_day.month != last_month and week_index < week_count-2:
            x, y = point(week_index, 7.9)
            body.append(label(x, y+4, month_names[first_day.month-1], 11, COLORS["muted"]))
            last_month = first_day.month
    for weekday, name in ((1, "seg"), (3, "qua"), (5, "sex")):
        x, y = point(-.7, weekday+.5)
        body.append(label(x, y+4, name, 10.5, COLORS["muted"], anchor="end"))

    active = sum(count > 0 for _, count in data["days"])
    streak = longest = 0
    for _, count in data["days"]:
        streak = streak + 1 if count else 0
        longest = max(longest, streak)
    for i, (value, caption, accent) in enumerate((
        (str(active), "dias ativos", COLORS["cyan"]),
        (f"{longest} dias", "maior sequência", COLORS["green"]),
        (f'{data["last_year"] / max(active, 1):.1f}'.replace(".", ","),
         "média por dia ativo", COLORS["violet"]),
    )):
        x = 24 + i*140
        body.extend((f'<rect x="{x}" y="58" width="18" height="3" rx="1.5" fill="{accent}"/>',
                     label(x, 86, value, 20, COLORS["text"], SANS, 800),
                     label(x, 103, caption, 10.5, COLORS["muted"])))
    body.append(label(690, 86, "menos", 10.5, COLORS["muted"], anchor="end"))
    for i, color in enumerate(shades):
        block_height = 3 + i*3
        body.append(f'<rect x="{698+i*15}" y="{87-block_height}" width="11" '
                    f'height="{block_height}" rx="1.5" fill="{color}"/>')
    body.append(label(783, 86, "mais", 10.5, COLORS["muted"]))
    body.append(label(856, 103, "altura = contribuições do dia", 10.5,
                      COLORS["muted"], anchor="end"))
    return svg(880, 350, "Contribuições do último ano em grade isométrica 3D", "".join(body))


def main():
    data = collect()
    OUTPUT.mkdir(parents=True, exist_ok=True)
    files = {"stats.svg": build_overview(data), "langs.svg": build_languages(data),
             "heatmap.svg": build_heatmap(data), "heatmap-3d.svg": build_3d(data)}
    for name, content in files.items():
        (OUTPUT / name).write_text(content, encoding="utf-8")
    print(f"SVGs atualizados em {data['updated']} para {USER}")


if __name__ == "__main__":
    main()
