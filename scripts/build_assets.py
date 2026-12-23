"""Build self-contained animated SVGs for the GitHub profile (Python stdlib)."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets/profile"
OUT.mkdir(parents=True, exist_ok=True)
BG, CARD, EDGE = "#0b101a", "#131b29", "#2a3548"
WHITE, MUTED, DIM = "#f3f6fc", "#b8c5d6", "#798ba1"
VIOLET, CYAN, GREEN, AMBER, PINK = "#c2a1ff", "#5fe0e6", "#76e5ae", "#ffc17a", "#f5a0cc"
SANS = "'DejaVu Sans',Arial,sans-serif"
MONO = "'DejaVu Sans Mono',Consolas,monospace"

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
hero = frame(1200, 360) + '<rect width="1200" height="360" rx="12" fill="url(#ambient)"/>'
hero += '<rect width="1200" height="360" rx="12" fill="url(#dots)"/>'
hero += f'<circle cx="59" cy="50" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>'
hero += text(75, 55, "~/FilipeBandeira  ·  online  ·  Natal, RN", 13, MUTED, mono=True)
hero += text(58, 153, "Filipe Bandeira", 69, WHITE, 800).replace(
    "</text>", f'<animate attributeName="fill" values="{WHITE};{VIOLET};{CYAN};{WHITE}" dur="8s" repeatCount="indefinite"/></text>')
hero += f'<rect x="62" y="170" width="0" height="4" rx="2" fill="{VIOLET}"><animate attributeName="width" from="0" to="157" dur=".8s" begin=".3s" fill="freeze"/></rect>'
hero += text(62, 207, "DESENVOLVIMENTO FULL STACK · WEB / MOBILE · ENGENHARIA DE SOFTWARE", 13, VIOLET, 700, True)
hero += text(62, 252, "›", 24, GREEN, 800, True) + text(94, 251, "interfaces, APIs e regras de negócio", 19, WHITE, mono=True)
hero += f'<rect x="497" y="232" width="10" height="23" fill="{VIOLET}"><animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite"/></rect>'
hero += text(62, 304, ".NET · C# · ANGULAR · PYTHON · JAVA · IA", 12, DIM, mono=True)
hero += f'<rect x="695" y="68" width="452" height="232" rx="11" fill="{BG}" stroke="{EDGE}"/>'
hero += '<path d="M695 80q0-12 12-12h428q12 0 12 12v19H695z" fill="#1d2736"/>'
for x, c in [(716, "#ff747a"), (734, AMBER), (752, GREEN)]:
    hero += f'<circle cx="{x}" cy="84" r="5" fill="{c}"/>'
hero += text(922, 89, "filipe.cs", 12, MUTED, mono=True, anchor="middle")
for i, (value, color) in enumerate([
    ("var filipe = new {", WHITE), ('  local = "Natal, RN",', GREEN),
    ('  formacao = "TI · IMD/UFRN",', CYAN), ('  experiencia = "SEFAZ-RN",', GREEN),
    ('  projetos = "web + mobile",', CYAN), ('  foco = "Engenharia de Software"', GREEN),
    ("};", WHITE)]):
    y = 128 + i*25
    hero += text(732, y, str(i+1), 11, DIM, mono=True, anchor="end")
    hero += f'<g opacity="1">{text(752, y, value, 13, color, mono=True)}{reveal(str(round(.48+i*.17, 2)))}</g>'
save("header.svg", 1200, 360, "Filipe Bandeira: desenvolvimento Full Stack", hero, defs)

sections = [
    ("about", "01", "whoami", "SOBRE"),
    ("path", "02", "cat trajetoria.log", "TRAJETÓRIA"),
    ("projects", "03", "ls projetos/ --destaque", "PROJETOS"),
    ("practice", "04", "cat experiencia-institucional.md", "ATUAÇÃO"),
    ("stack", "05", "cat stack.json", "TECNOLOGIAS"),
    ("activity", "06", "git log --oneline", "ATIVIDADE"),
    ("contact", "07", "echo contato", "CONTATO"),
]
for key, num, cmd, label in sections:
    b = frame(1200, 68, 9) + f'<rect x="0" y="14" width="5" height="40" rx="2" fill="{VIOLET}"/>'
    b += text(26, 42, num, 14, VIOLET, 700, True)
    b += text(63, 42, "filipe@github", 16, GREEN, 700, True)
    b += text(197, 42, ":~$", 16, CYAN, 700, True)
    b += text(250, 42, cmd, 16, WHITE, 700, True)
    b += text(1172, 41, label, 12, DIM, mono=True, anchor="end")
    save(f"section-{key}.svg", 1200, 68, f"{num} / {label}", b)

about = frame(1200, 384)
for i, line in enumerate([
    "Desenvolvo aplicações web e mobile, da interface às APIs e aos dados.",
    "No estágio na SEFAZ-RN, participei de projetos institucionais em equipe.",
    "Direito e planejamento reforçam minha análise de requisitos e regras de negócio.",
]):
    about += text(47, 58+i*34, line, 22)
about += f'<path d="M47 157h1106" stroke="{EDGE}"/>'
about += f'<rect x="47" y="155" width="108" height="4" rx="2" fill="{VIOLET}"><animate attributeName="fill" values="{VIOLET};{CYAN};{VIOLET}" dur="8s" repeatCount="indefinite"/></rect>'
for i, (label, value, color) in enumerate([
    ("AGORA", "Apoio técnico em TI no CCSA/UFRN", CYAN),
    ("FORMAÇÃO", "Bacharelado em TI · IMD/UFRN · previsão 2028.1", VIOLET),
    ("EXPERIÊNCIA", "SEFAZ-RN · App Auditor, Nota Potiguar e Extranet", GREEN),
    ("TRAJETÓRIA", "Direito (UNIFACISA) · planejamento (TP e Stefanini)", AMBER),
    ("ESTUDANDO", "Arquitetura, testes, Java e Spring Boot", PINK),
]):
    y = 199+i*35
    about += f'<g opacity="1"><circle cx="54" cy="{y-6}" r="5" fill="{color}"/>'
    about += text(72, y, label, 13, color, 700, True) + text(267, y, value, 17)
    about += reveal(str(round(.25+i*.12, 2))) + '</g>'
save("about.svg", 1200, 384, "Sobre Filipe Bandeira", about)

path = frame(1200, 236)
for i, (kind, name, lines, color) in enumerate([
    ("DESENVOLVIMENTO", "SEFAZ-RN", ["Estágio Full Stack", "Web, mobile, APIs e dados"], VIOLET),
    ("FORMAÇÃO", "IMD / UFRN", ["Bacharelado em TI", "Previsão de conclusão: 2028.1"], CYAN),
    ("BASE MULTIDISCIPLINAR", "Direito + planejamento", ["UNIFACISA · TP · Stefanini", "Requisitos e processos"], AMBER),
]):
    x = 18+i*394
    path += f'<rect x="{x}" y="17" width="378" height="202" rx="11" fill="{BG}" stroke="{EDGE}"/>'
    path += f'<path d="M{x+2} 19h374" stroke="{color}" stroke-width="4"/>'
    path += f'<circle cx="{x+46}" cy="69" r="22" fill="{color}" fill-opacity=".13" stroke="{color}"/>'
    path += text(x+46, 76, f"0{i+1}", 17, color, 800, True, "middle")
    path += text(x+80, 47, kind, 12, color, 700, True)
    path += text(x+80, 82, name, 20, WHITE, 700)
    path += text(x+29, 144, lines[0], 16, MUTED) + text(x+29, 177, lines[1], 16, MUTED)
save("path.svg", 1200, 236, "Trajetória: SEFAZ-RN, IMD/UFRN, Direito e planejamento", path)

def card(name, category, title, lines, tags, color, institutional=False, proposal=False):
    w, h = 580, 232 if institutional else 268
    gradient = (f'<linearGradient id="gl" x2="1" y2="1"><stop stop-color="{color}" stop-opacity=".16"/>'
                f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient>')
    b = frame(w, h) + f'<rect width="{w}" height="{h}" rx="12" fill="url(#gl)"/>'
    b += f'<rect x="-145" y="1" width="145" height="3" fill="{color}"><animate attributeName="x" values="-145;580;580" keyTimes="0;.6;1" dur="5s" repeatCount="indefinite"/></rect>'
    b += text(25, 39, category, 12, color, 700, True)
    b += text(25, 81, title, 27, WHITE, 700)
    status = "PROPOSTA" if proposal else ("EQUIPE" if institutional else "PÚBLICO")
    badge_color = AMBER if institutional else GREEN
    b += f'<rect x="457" y="21" width="99" height="26" rx="13" fill="{badge_color}" fill-opacity=".13" stroke="{badge_color}" stroke-opacity=".55"/>'
    b += f'<circle cx="473" cy="34" r="4" fill="{badge_color}"><animate attributeName="opacity" values="1;.3;1" dur="2s" repeatCount="indefinite"/></circle>'
    b += text(509, 39, status, 10, badge_color, 700, True, "middle")
    for i, row in enumerate(lines):
        b += text(25, 123+i*27, row, 16, MUTED)
    x, y = 25, h-47
    for value in tags:
        badge, width = tag(x, y, value, color)
        b += badge
        x += width+8
    save(f'{"practice" if institutional else "project"}-{name}.svg', w, h, title+": "+" ".join(lines), b, gradient)

card("domino", "IA · ALGORITMOS · EQUIPE", "Dominó com agentes de IA",
     ["Agentes aleatório, guloso, busca e Monte Carlo", "em jogo de dominó com interface e testes."], ["Python", "Tkinter", "Pytest"], VIOLET)
card("garak", "SEGURANÇA · IA · ACADÊMICO", "Red teaming com Garak",
     ["Notebook de avaliação controlada de LLMs", "e interpretação dos sinais dos detectores."], ["Python", "Garak", "Colab"], CYAN)
card("imobiliaria", "ALGORITMOS · SIMULAÇÃO", "Agendamentos imobiliários",
     ["Distribuição Round-Robin e estimativa de", "visitas com Haversine e heurística gulosa."], ["C++11", "Testes"], GREEN)
card("blog", "FRONTEND · ESTUDO", "Blog em Angular",
     ["Componentes reutilizáveis, rotas e páginas", "de artigos em um projeto de estudo."], ["Angular 14", "TypeScript"], AMBER)
card("listas", "FUNDAMENTOS · ESTRUTURAS", "Listas encadeadas em Java",
     ["Exercícios com listas simples, duplas,", "circulares e pilhas, acompanhados de testes."], ["Java", "Testes"], PINK)
card("quiz", "FRONTEND · ESTUDO", "Quiz em Angular",
     ["Perguntas em JSON local e categorias de", "resultado em uma aplicação de estudo."], ["Angular 14", "TypeScript"], VIOLET)

card("auditor", "MOBILE · FISCALIZAÇÃO", "App Auditor",
     ["Participação no app mobile e na integração", "com serviços e regras de negócio."], [".NET MAUI", "C#", "APIs"], VIOLET, True)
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
