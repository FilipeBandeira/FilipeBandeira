"""Build self-contained animated SVGs for the GitHub profile (Python stdlib)."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets/profile"
OUT.mkdir(parents=True, exist_ok=True)
BG, CARD, EDGE = "#0a0b10", "#11131b", "#23273a"
WHITE, MUTED, DIM = "#e6e7ee", "#b9bccb", "#7d8197"
VIOLET, CYAN, GREEN, AMBER, PINK = "#a78bfa", "#22d3ee", "#4ade80", "#fb923c", "#f472b6"
SANS = "'Segoe UI',Inter,Roboto,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Cascadia Code',Consolas,'SF Mono',Menlo,monospace"

def text(x, y, value, size=16, color=WHITE, weight=400, mono=False, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{MONO if mono else SANS}" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')

def frame(w, h, radius=12):
    return (f'<rect width="{w}" height="{h}" rx="{radius}" fill="{CARD}"/>'
            f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="{radius}" '
            f'fill="none" stroke="{EDGE}"/>')

def save(name, w, h, title, body, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title, quote=True)}">'
           f'<title>{escape(title)}</title><defs>{defs}</defs>{body}</svg>\n')
    (OUT / name).write_text(svg, encoding="utf-8")

def tag(x, y, label, color):
    w = max(48, 18 + len(label) * 8)
    return ((f'<rect x="{x}" y="{y}" width="{w}" height="25" rx="12" fill="{color}" '
             f'fill-opacity=".11" stroke="{color}" stroke-opacity=".55"/>'
             + text(x+w/2, y+17, label, 11, color, 700, True, "middle")), w)

def reveal(delay):
    return f'<animate attributeName="opacity" values=".45;1" dur=".4s" begin="{delay}s" fill="freeze"/>'

# The headline gradient cycles through colors; cursor and code lines animate locally.
defs = (f'<linearGradient id="name"><stop stop-color="{WHITE}"/><stop offset=".52" stop-color="{VIOLET}">'
        f'<animate attributeName="stop-color" values="{VIOLET};{CYAN};{PINK};{VIOLET}" dur="8s" repeatCount="indefinite"/></stop>'
        f'<stop offset="1" stop-color="{CYAN}"><animate attributeName="stop-color" '
        f'values="{CYAN};{GREEN};{VIOLET};{CYAN}" dur="8s" repeatCount="indefinite"/></stop></linearGradient>'
        f'<linearGradient id="ambient" x2="1" y2="1"><stop stop-color="{VIOLET}" stop-opacity=".20"/>'
        f'<stop offset=".55" stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{CYAN}" stop-opacity=".18"/></linearGradient>'
        f'<pattern id="dots" width="27" height="27" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="{VIOLET}" opacity=".13"/></pattern>')
hero = f'<rect width="1200" height="360" rx="14" fill="{BG}"/><rect x=".5" y=".5" width="1199" height="359" rx="14" fill="none" stroke="{EDGE}"/>' + '<rect width="1200" height="360" rx="14" fill="url(#ambient)"/>'
hero += '<rect width="1200" height="360" rx="12" fill="url(#dots)"/>'
hero += f'<circle cx="59" cy="50" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>'
hero += text(75, 55, "~/FilipeBandeira  ·  online  ·  Natal, RN", 13, MUTED, mono=True)
hero += text(58, 150, "Filipe Bandeira", 69, "url(#name)", 800)
hero += f'<rect x="62" y="170" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="157" dur=".8s" begin=".3s" fill="freeze"/></rect>'
hero += text(62, 207, "DESENVOLVIMENTO FULL STACK · WEB / MOBILE · ENGENHARIA DE SOFTWARE", 13, VIOLET, 700, True)
hero += text(64, 250, "›", 22, GREEN, 800, True)
phrases = (
    "desenvolvendo com Java e Spring Boot",
    "criando apps mobile com .NET MAUI",
    "construindo APIs com C# e .NET",
    "desenvolvendo interfaces em Angular e React",
    "integrando sistemas, APIs e bancos SQL",
    "aplicando Python em dados e IA",
)
slot, cycle = 3.5, 3.5 * len(phrases)
for index, phrase in enumerate(phrases):
    phrase_xml = text(96, 250, phrase, 19, WHITE, mono=True)
    start = index * slot
    width = min(540, len(phrase) * 11.3 + 5)
    defs += (f'<clipPath id="type{index}"><rect x="96" y="224" height="36" width="0">'
             f'<animate attributeName="width" values="0;{width};{width};0;0" '
             f'keyTimes="0;{1.3/cycle:.5f};{(slot-.35)/cycle:.5f};{slot/cycle:.5f};1" '
             f'dur="{cycle}s" begin="{start}s" repeatCount="indefinite"/>'
             '</rect></clipPath>')
    hero += f'<g clip-path="url(#type{index})">{phrase_xml}</g>'
hero += f'<rect x="96" y="230" width="10" height="23" fill="{VIOLET}" opacity=".7"><animate attributeName="opacity" values=".8;0;.8" dur="1s" repeatCount="indefinite"/></rect>'
hero += text(64, 290, "MOBILE · BACKEND · WEB · DADOS · IA", 12, DIM, mono=True)
hero += f'<rect x="690" y="70" width="456" height="224" rx="12" fill="{CARD}" stroke="{EDGE}"/>'
hero += '<path d="M690 82q0-12 12-12h432q12 0 12 12v18H690z" fill="#151826"/>'
for x, c in [(716, "#ff747a"), (734, AMBER), (752, GREEN)]:
    hero += f'<circle cx="{x}" cy="84" r="5" fill="{c}"/>'
hero += text(918, 90, "filipe.cs", 12, DIM, mono=True, anchor="middle")
for i, (value, color) in enumerate([
    ("var filipe = new {", WHITE), ('  local = "Natal, RN",', GREEN),
    ('  formacao = "TI · UFRN · 7º semestre",', CYAN), ('  experiencia = "SEFAZ-RN",', GREEN),
    ('  projetos = "web + mobile",', CYAN), ('  foco = "Engenharia de Software"', GREEN),
    ("};", WHITE)]):
    y = 128 + i*25
    hero += text(722, y, str(i+1), 12, "#3b4058", mono=True, anchor="end")
    hero += f'<g opacity="1">{text(742, y, value, 13.5, color, mono=True)}<animate attributeName="opacity" from="0" to="1" dur=".35s" begin="{.6+i*.22:.2f}s" fill="freeze"/></g>'
save("header.svg", 1200, 360, "Filipe Bandeira: desenvolvimento Full Stack", hero, defs)

sections = [
    ("about", "01", "whoami", "SOBRE"),
    ("path", "02", "cat trajetoria.log", "TRAJETÓRIA"),
    ("projects", "03", "ls projetos/ --destaque", "PROJETOS"),
    ("practice", "04", "git checkout experiencia", "ATUAÇÃO"),
    ("stack", "05", "cat stack.json", "TECNOLOGIAS"),
    ("activity", "06", "git log --stat --all", "ATIVIDADE"),
    ("contact", "07", "./contato.sh", "CONTATO"),
]
for key, num, cmd, label in sections:
    b = frame(880, 50, 10) + f'<rect x="0" y="12" width="4" height="26" rx="2" fill="{VIOLET}"/>'
    b += text(22, 31, num, 13, VIOLET, 700, True)
    b += text(52, 31, "filipe@github", 15, GREEN, 700, True)
    b += text(188, 31, ":~$", 15, CYAN, 700, True)
    b += text(226, 31, cmd, 15, WHITE, 700, True)
    b += f'<rect x="{226 + len(cmd)*9.05 + 4:.0f}" y="18" width="9" height="17" fill="{VIOLET}"><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></rect>'
    b += text(858, 30, label, 11, DIM, mono=True, anchor="end")
    save(f"section-{key}.svg", 880, 50, f"{num} / {label}", b)

about = frame(880, 330)
about += f'<defs><clipPath id="scanClip"><rect width="880" height="330" rx="12"/></clipPath><linearGradient id="scan" x2="0" y2="1"><stop stop-color="{VIOLET}" stop-opacity="0"/><stop offset="1" stop-color="{VIOLET}" stop-opacity=".08"/></linearGradient></defs>'
about += '<g clip-path="url(#scanClip)"><rect x="0" y="-70" width="880" height="70" fill="url(#scan)"><animateTransform attributeName="transform" type="translate" values="0 0;0 400" dur="7s" repeatCount="indefinite"/></rect></g>'
for i, line in enumerate([
    "Sou desenvolvedor Full Stack e graduando no 7º semestre de Tecnologia da Informação",
    "no IMD/UFRN, com experiência na construção de aplicações web e mobile, APIs e",
    "integrações. Na SEFAZ-RN, participei em equipe do App Auditor, Nota Potiguar",
    "e Extranet. Minha formação em Direito e trajetória em planejamento contribuem",
    "para analisar requisitos, compreender regras de negócio e resolver problemas.",
]):
    about += text(40, 40+i*24, line, 16.5)
about += f'<path d="M40 153h800" stroke="{EDGE}"/>'
about += f'<rect x="40" y="151" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="56" dur="1s" begin=".3s" fill="freeze"/></rect>'
for i, (label, value, color) in enumerate([
    ("AGORA", "Apoio técnico em TI no CCSA/UFRN", CYAN),
    ("FORMAÇÃO", "Bacharelado em TI · IMD/UFRN · 7º semestre", VIOLET),
    ("EXPERIÊNCIA", "SEFAZ-RN · App Auditor, Nota Potiguar e Extranet", GREEN),
    ("TRAJETÓRIA", "Direito (UNIFACISA) · TP e Stefanini", AMBER),
    ("DESENVOLVO", "C#/.NET, Java/Spring Boot, Angular e React", PINK),
]):
    y = 185+i*31
    about += f'<g opacity="1"><rect x="42" y="{y-10}" width="8" height="8" fill="{color}" transform="rotate(45 46 {y-6})"/>'
    about += text(64, y, label, 12, color, 700, True) + text(200, y, value, 15)
    about += f'<animate attributeName="opacity" from="0" to="1" dur=".4s" begin="{.4+i*.15:.2f}s" fill="freeze"/></g>'
save("about.svg", 880, 330, "Sobre Filipe Bandeira", about)

path = ""
for i, (kind, name, lines, color) in enumerate([
    ("DESENVOLVIMENTO", "SEFAZ-RN", ["Estágio Full Stack", "Web, mobile, APIs e dados"], VIOLET),
    ("FORMAÇÃO", "IMD / UFRN", ["Bacharelado em TI", "7º semestre"], CYAN),
    ("BASE MULTIDISCIPLINAR", "Direito + planejamento", ["UNIFACISA · TP · Stefanini", "Requisitos e processos"], AMBER),
]):
    x = i*300
    path += f'<g opacity="1"><animate attributeName="opacity" from="0" to="1" dur=".5s" begin="{.2+i*.2:.1f}s" fill="freeze"/><animateTransform attributeName="transform" type="translate" from="0 12" to="0 0" dur=".5s" begin="{.2+i*.2:.1f}s" fill="freeze"/>'
    path += f'<rect x="{x+.5}" y=".5" width="279" height="189" rx="12" fill="{CARD}" stroke="{EDGE}"/>'
    path += f'<rect x="{x}" y="0" width="280" height="4" rx="2" fill="{color}"/>'
    path += f'<circle cx="{x+52}" cy="62" r="30" fill="{color}" fill-opacity=".12" stroke="{color}" stroke-opacity=".6" stroke-width="2"/>'
    path += f'<circle cx="{x+52}" cy="62" r="36" fill="none" stroke="{color}" stroke-opacity=".25" stroke-dasharray="3 5"><animateTransform attributeName="transform" type="rotate" from="0 {x+52} 62" to="360 {x+52} 62" dur="14s" repeatCount="indefinite"/></circle>'
    path += text(x+52, 69, f"0{i+1}", 22, color, 800, anchor="middle")
    path += text(x+100, 54, kind, 10, color, 700, True)
    path += text(x+100, 78, name, 15 if i!=2 else 13, WHITE, 700)
    path += text(x+24, 126, lines[0], 13.5, MUTED) + text(x+24, 154, lines[1], 12.5, MUTED, mono=True)
    path += '</g>'
save("path.svg", 880, 190, "Trajetória: SEFAZ-RN, IMD/UFRN, Direito e planejamento", path)

def card(name, category, title, lines, tags, color, institutional=False, proposal=False):
    w, h = 430, 230 if institutional or name not in ("listas", "quiz") else 186
    gradient = (f'<radialGradient id="gl" cx="1" cy="0" r=".9"><stop stop-color="{color}" stop-opacity=".16"/>'
                f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>'
                f'<linearGradient id="beam"><stop stop-color="{color}" stop-opacity="0"/><stop offset=".5" stop-color="{color}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>')
    b = frame(w, h) + f'<rect width="{w}" height="{h}" rx="12" fill="url(#gl)"/>'
    b += f'<rect x="-160" y="0" width="160" height="3" fill="url(#beam)"><animate attributeName="x" values="-160;430;430" keyTimes="0;.6;1" dur="4s" repeatCount="indefinite"/></rect>'
    b += text(24, 36, category, 11, color, 700, True)
    b += text(24, 70, title, 25 if len(title)<23 else 21, WHITE, 800)
    status = "PROPOSTA" if proposal else ("EQUIPE" if institutional else "PÚBLICO")
    badge_color = AMBER if institutional else GREEN
    badge_width = 26 + len(status)*7.2
    badge_x = w-24-badge_width
    b += f'<rect x="{badge_x:.1f}" y="20" width="{badge_width:.1f}" height="22" rx="11" fill="{badge_color}" fill-opacity=".12" stroke="{badge_color}" stroke-opacity=".5"/>'
    b += f'<circle cx="{badge_x+12:.1f}" cy="31" r="3.5" fill="{badge_color}"><animate attributeName="opacity" values="1;.3;1" dur="1.6s" repeatCount="indefinite"/></circle>'
    b += text(badge_x+badge_width/2+6, 35, status, 10.5, badge_color, 700, True, "middle")
    for i, row in enumerate(lines):
        b += text(24, 100+i*22, row, 14.5, MUTED)
    x, y = 24, h-44
    for value in tags:
        badge, width = tag(x, y, value, color)
        b += badge
        x += width+7
    save(f'{"practice" if institutional else "project"}-{name}.svg', w, h, title+": "+" ".join(lines), b, gradient)

card("domino", "IA · ALGORITMOS · EQUIPE", "Dominó com IA",
     ["Agentes aleatório, guloso, busca e Monte Carlo", "em um jogo de dominó com interface e testes."], ["Python", "Tkinter", "Pytest"], VIOLET)
card("garak", "SEGURANÇA · IA", "Red teaming com Garak",
     ["Notebook de avaliação controlada de LLMs", "e interpretação de sinais dos detectores."], ["Python", "Garak", "Colab"], CYAN)
card("imobiliaria", "ALGORITMOS · SIMULAÇÃO", "Agendamentos imobiliários",
     ["Round-Robin, Haversine e heurística gulosa", "para organizar e estimar visitas."], ["C++11", "Testes"], GREEN)
card("blog", "FRONTEND · ESTUDO", "Blog em Angular",
     ["Componentes, rotas e páginas de artigos", "em uma aplicação de estudo."], ["Angular", "TypeScript"], AMBER)
card("listas", "ESTRUTURAS DE DADOS", "Listas em Java",
     ["Listas simples, duplas, circulares e pilhas."], ["Java", "Testes"], PINK)
card("quiz", "FRONTEND · ESTUDO", "Quiz em Angular",
     ["Perguntas em JSON e resultados por categoria."], ["Angular", "TypeScript"], PINK)

card("auditor", "MOBILE · FISCALIZAÇÃO", "App Auditor",
     ["Participação no app mobile e na integração", "com serviços e regras de negócio."], [".NET MAUI", "C#", "APIs"], GREEN, True)
card("nota", "MOBILE · CIDADANIA FISCAL", "Nota Potiguar",
     ["Participação no redesenvolvimento de", "interfaces e integração de serviços."], [".NET MAUI", "C#"], CYAN, True)
card("extranet", "WEB · SISTEMAS INTERNOS", "Extranet",
     ["Manutenção e evolução da aplicação web", "associada ao App Auditor."], ["ASP.NET", "SQL"], GREEN, True)
card("inovafaz", "INOVAÇÃO · CONCEITO", "Gamificação 2.0",
     ["Missões de consumo local no InovaFAZ;", "proposta, não recurso em produção."], ["Conceito", "SEFAZ-RN"], AMBER, True, True)

stack = frame(1200, 184) + text(28, 36, "LINGUAGENS, FRAMEWORKS E FERRAMENTAS", 13, DIM, 700, True)
for i, (label, color) in enumerate([
    ("C#", VIOLET), (".NET", VIOLET), ("MAUI", CYAN), ("ANG", CYAN), ("REACT", CYAN),
    ("TS", CYAN), ("JS", AMBER), ("SQL", AMBER), ("PY", GREEN), ("JAVA", PINK),
    ("GIT", AMBER), ("GH", WHITE), ("CI", WHITE), ("C++", GREEN), ("GARAK", PINK)]):
    row, col = divmod(i, 8)
    x, y = 28+col*144, 52+row*65
    stack += f'<rect x="{x}" y="{y}" width="128" height="55" rx="10" fill="{BG}" stroke="{EDGE}"/>'
    stack += f'<rect x="{x+8}" y="{y+9}" width="6" height="37" rx="3" fill="{color}"/>'
    stack += text(x+72, y+35, label, 17, color, 800, True, "middle")
save("stack.svg", 1200, 184, "Tecnologias verificadas por contexto", stack)

activity = frame(1200, 188)
activity += text(37, 49, "Atividade pública", 25, WHITE, 700)
activity += text(37, 86, "Projetos e contribuições permanecem atualizados no próprio GitHub.", 18, MUTED)
activity += text(37, 122, "O calendário nativo aparece logo abaixo deste README.", 18, MUTED)
activity += f'<path d="M37 149h1125" stroke="{EDGE}"/>'
activity += text(37, 176, "github.com/FilipeBandeira", 15, CYAN, 700, True)
for x, y, color in [(995, 74, VIOLET), (1029, 62, CYAN), (1063, 86, GREEN), (1097, 53, PINK), (1131, 69, AMBER)]:
    activity += f'<rect x="{x}" y="{y}" width="24" height="{126-y}" rx="5" fill="{color}" fill-opacity=".65"><animate attributeName="fill-opacity" values=".35;.9;.35" dur="3s" repeatCount="indefinite"/></rect>'
save("activity.svg", 1200, 188, "Atividade pública no calendário nativo do GitHub", activity)

wave = (f'<linearGradient id="w"><stop stop-color="{VIOLET}"><animate attributeName="stop-color" '
        f'values="{VIOLET};{CYAN};{VIOLET}" dur="9s" repeatCount="indefinite"/></stop>'
        f'<stop offset="1" stop-color="{CYAN}"/></linearGradient>')
footer = f'<rect width="1200" height="145" rx="12" fill="{BG}"/>'
footer += '<path d="M0 96 Q300 30 600 95 T1200 95V145H0Z" fill="url(#w)" opacity=".16"><animate attributeName="d" values="M0 96 Q300 30 600 95 T1200 95V145H0Z;M0 96 Q300 145 600 75 T1200 95V145H0Z;M0 96 Q300 30 600 95 T1200 95V145H0Z" dur="9s" repeatCount="indefinite"/></path>'
footer += text(600, 58, "✓  Obrigado pela visita · vamos conversar?", 19, WHITE, 600, True, "middle")
save("footer.svg", 1200, 145, "Obrigado pela visita", footer, wave)

for key, label, color, width in [
    ("linkedin", "LINKEDIN", VIOLET, 244),
    ("projects", "PROJETOS PÚBLICOS", CYAN, 274),
    ("featured", "VER DOMINÓ COM IA", GREEN, 254)]:
    badge = frame(width, 42, 5)
    badge += f'<rect x="1" y="1" width="5" height="40" rx="2" fill="{color}"/>'
    badge += text(width/2, 27, label, 13, color, 700, True, "middle")
    save(f"badge-{key}.svg", width, 42, label, badge)
