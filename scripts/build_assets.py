"""Create original, self-contained SVG profile artwork; Python 3 stdlib only."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets/profile"
OUT.mkdir(parents=True, exist_ok=True)
INK, ACCENT, GOLD, WHITE, MUTED = "#13243a", "#83e2d2", "#ffc58c", "#f3f8fa", "#afc4ce"

def text(x, y, value, size, color=WHITE, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>'

def save(name, w, h, title, body):
    frame = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title, quote=True)}"><title>{escape(title)}</title><defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#1b3549"/><stop offset="1" stop-color="{INK}"/></linearGradient><pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#ffffff" opacity=".055"/></pattern></defs><rect width="{w}" height="{h}" rx="19" fill="url(#bg)"/><rect width="{w}" height="{h}" rx="19" fill="url(#grid)"/><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="19" fill="none" stroke="#608193" opacity=".55"/>'
    (OUT / name).write_text(frame + body + '</svg>\n', encoding="utf-8")

header = '<circle cx="1045" cy="168" r="182" fill="#83e2d2" opacity=".08"/><circle cx="1060" cy="183" r="120" fill="none" stroke="#83e2d2" opacity=".4" stroke-width="2"/><rect x="993" y="115" width="132" height="132" rx="22" fill="#244758" stroke="#83e2d2" stroke-width="2"/>'
header += text(1059, 201, "FB", 63, ACCENT, 800, "middle")
header += '<path d="M60 56h70" stroke="#83e2d2" stroke-width="5" stroke-linecap="round"/>'
header += text(60, 101, "DESENVOLVIMENTO FULL STACK  /  ENGENHARIA DE SOFTWARE", 23, ACCENT, 700)
header += text(58, 204, "Filipe Bandeira", 76, WHITE, 800)
header += text(61, 259, "Aplicações web e mobile, da regra de negócio à entrega.", 29, MUTED)
header += '<path d="M61 303h835" stroke="#547083"/>'
for x, label in [(61, "SEFAZ-RN"), (236, "IMD / UFRN"), (456, "Natal, RN")]:
    header += text(x, 345, label, 21, GOLD, 700)
save("header.svg", 1200, 390, "Filipe Bandeira — desenvolvimento Full Stack e Engenharia de Software", header)

for key, label in [("about", "Sobre mim"), ("experience", "Experiência e formação"), ("projects", "Projetos selecionados"), ("practice", "Desenvolvimento profissional"), ("stack", "Tecnologias"), ("contact", "Contato")]:
    body = '<rect x="36" y="24" width="8" height="53" rx="4" fill="#83e2d2"/>'
    body += text(72, 69, label, 40, WHITE, 700) + text(1050, 69, "FILIPE / GITHUB", 17, ACCENT, 700, "end")
    save(f"section-{key}.svg", 1100, 102, label, body)

projects = [
    ("domino", "Dominó com agentes inteligentes", "IA · Python · Tkinter · Pytest", "Busca, Monte Carlo e comparação de estratégias", "AI", ACCENT),
    ("garak", "Segurança de modelos de linguagem", "Segurança · Python · Garak · Colab", "Avaliação controlada de respostas de LLMs", "LLM", GOLD),
    ("imobiliaria", "Agendamentos imobiliários", "Algoritmos · C++11 · Testes", "Round-Robin, Haversine e vizinho mais próximo", "C++", "#a4bdff"),
    ("blog", "Blog em Angular", "Frontend · Angular 14 · TypeScript", "Componentes, rotas e páginas de artigos", "NG", ACCENT),
    ("listas", "Estruturas encadeadas em Java", "Fundamentos · Java · Testes", "Listas, estruturas circulares e pilhas", "JV", GOLD),
    ("quiz", "Quiz em Angular", "Frontend · Angular 14 · TypeScript", "Perguntas em JSON e resultado por categoria", "TS", "#a4bdff"),
]
for key, title, meta, detail, mark, accent in projects:
    body = f'<rect x="38" y="31" width="122" height="122" rx="21" fill="#244758" stroke="{accent}" stroke-width="2"/>'
    body += text(99, 108, mark, 37 if len(mark) < 3 else 28, accent, 800, "middle")
    body += text(187, 77, title, 39, WHITE, 700) + text(190, 122, detail, 27, MUTED)
    body += f'<path d="M38 182h1024" stroke="{accent}" opacity=".52"/>'
    body += text(39, 220, meta, 21, accent, 700) + text(1060, 220, "VER REPOSITÓRIO", 18, WHITE, 700, "end")
    save(f"project-{key}.svg", 1100, 253, title + " — " + detail, body)
