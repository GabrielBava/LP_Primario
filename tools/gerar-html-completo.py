"""
Gera as LPs em arquivo único, com as imagens embutidas no próprio arquivo. Útil para enviar,
publicar ou abrir as páginas sem a pasta assets/.

  index.html               -> dist/lp-consorcios.html   (Vero Consórcios)
  planejamento/index.html  -> dist/lp-planejamento.html (Vero Planejamento)
  troca-facil/index.html   -> dist/lp-troca-facil.html  (Troca Fácil, consórcio de veículos para o Instagram)

Os links entre as LPs apontam para os endereços finais da hospedagem (HostGator):
  - menu Ecossistema da LP de consórcios -> https://veroconsorciosbr.com.br/planejamento/
  - logo da Troca Fácil                  -> https://veroconsorciosbr.com.br/

CRM: todo arquivo gerado já sai ligado ao CRM (https://crm.veroconsorciosbr.com.br). O gerador embute no <head>
o bloco "vero-lp" (o mesmo formato do scripts/preparar-lp.js do CRM): a configuração window.VERO_LP, o trecho
tools/vero-lp/lp-pela-pasta.js e o tools/vero-lp/vero-rastreio.js (cópia do public/lp/vero-rastreio.js do CRM),
e troca o leadEndpoint vazio da LP pelo endereço do CRM. A LP se identifica pela pasta em que for publicada
(ex.: lp.veroconsorciosbr.com.br/afiliados/joao-silva/ -> afiliados-joao-silva); na raiz do site, usa o
identificador padrão da tabela LPS abaixo. Toda LP nova entra na tabela LPS com o identificador e a área.
O vídeo de fundo da LP de planejamento (planejamento/assets/video/familia.mp4) é embutido
quando existe e tem até 8 MB; acima disso, publique o vídeo junto com o arquivo.

Os arquivos da pasta dist/ saem minificados (HTML, CSS e JS compactados, sem comentários),
o que dificulta ler e reaproveitar o código publicado. Para isso, instale uma vez:
    cd tools && npm install
Sem essa instalação, os arquivos são gerados normalmente, só que sem minificar.

Uso:
    python3 tools/gerar-html-completo.py
"""
import base64
import json
import pathlib
import re
import shutil
import subprocess

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TIPOS = {'.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.mp4': 'video/mp4'}
LIMITE_VIDEO = 8 * 1024 * 1024


def gerar(origem, destino, trocas=()):
    base = origem.parent
    html = origem.read_text(encoding='utf-8')
    avisos = []

    def embutir(m):
        caminho = base / m.group(2)
        if not caminho.exists():  # exemplos citados em comentários do HTML, ou vídeo ainda não enviado
            if caminho.suffix == '.mp4':
                avisos.append(f'vídeo não encontrado: {caminho.relative_to(RAIZ)}')
            return m.group(0)
        if caminho.suffix == '.mp4' and caminho.stat().st_size > LIMITE_VIDEO:
            avisos.append(f'vídeo com mais de 8 MB: publique {m.group(2)} junto com o arquivo')
            return m.group(0)
        dados = base64.b64encode(caminho.read_bytes()).decode('ascii')
        return f'{m.group(1)}="data:{TIPOS[caminho.suffix]};base64,{dados}"'

    html, n = re.subn(r'(src|href|poster)="(assets/(?:img|video)/(?:[a-z0-9-]+/)?[a-z0-9-]+\.(?:png|webp|jpg|mp4))"', embutir, html)
    # a fonte Famels só é usada se estiver instalada no computador
    html = html.replace(',url("assets/fonts/Famels-Regular.woff2") format("woff2")', '')
    html = html.replace(',url("assets/fonts/Famels-Italic.woff2") format("woff2")', '')
    for a, b in trocas:
        html = html.replace(a, b)

    destino.parent.mkdir(exist_ok=True)
    destino.write_text(html, encoding='utf-8')
    print(f'{destino.relative_to(RAIZ)}: {n} arquivos embutidos, {destino.stat().st_size / 1024:.0f} KB')
    for a in avisos:
        print('  aviso:', a)


def minificar(*arquivos):
    node = shutil.which('node')
    if not node or not (RAIZ / 'tools' / 'node_modules' / 'html-minifier-terser').exists():
        print('  aviso: minificação desativada (rode "cd tools && npm install" para ativar)')
        return
    subprocess.run([node, str(RAIZ / 'tools' / 'minificar.mjs'), *map(str, arquivos)], check=True)


SITE = 'https://veroconsorciosbr.com.br'
CRM = 'https://crm.veroconsorciosbr.com.br'
AREAS = ('consorcio', 'planejamento', 'seguros', 'investimentos')
INICIO, FIM = '<!-- vero-lp:inicio -->', '<!-- vero-lp:fim -->'

# origem -> arquivo único, identificador padrão no CRM (usado na raiz do site), área no CRM e trocas de texto
LPS = [
    (RAIZ / 'index.html', 'lp-consorcios.html', 'consorcios', 'consorcio',
     [('href="planejamento/index.html"', f'href="{SITE}/planejamento/"')]),
    (RAIZ / 'planejamento' / 'index.html', 'lp-planejamento.html', 'planejamento', 'planejamento', []),
    (RAIZ / 'troca-facil' / 'index.html', 'lp-troca-facil.html', 'troca-facil', 'consorcio',
     [('href="../index.html"', f'href="{SITE}/"')]),   # o logo leva à LP principal
]


def sem_cabecalho(arquivo):
    """Conteúdo de um .js de tools/vero-lp sem o comentário de abertura (como o preparar-lp.js do CRM)."""
    js = re.sub(r'^/\*[\s\S]*?\*/\s*', '', (RAIZ / 'tools' / 'vero-lp' / arquivo).read_text(encoding='utf-8'), count=1)
    if re.search(r'</script', js, re.I):
        raise SystemExit(f'tools/vero-lp/{arquivo} não pode conter "</script".')
    return js.strip()


def ligar_crm(destino, lp, area):
    """Embute o bloco vero-lp logo depois do <head> (substitui um bloco anterior) e liga o leadEndpoint ao CRM."""
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,39}', lp) or area not in AREAS:
        raise SystemExit(f'{destino.name}: identificador ou área inválidos ({lp}, {area}).')
    cfg = '{crm:%s,lp:%s,area:%s}' % tuple(json.dumps(x) for x in (CRM, lp, area))
    bloco = (f'{INICIO}\n<script>/* Vero CRM: endereço do CRM que recebe os leads desta LP. A LP se identifica pela pasta '
             f'em que for publicada; na raiz do site, "{lp}". */\nwindow.VERO_LP={cfg};\n{sem_cabecalho("lp-pela-pasta.js")}</script>\n'
             f'<script>{sem_cabecalho("vero-rastreio.js")}\n</script>\n{FIM}')
    html = destino.read_text(encoding='utf-8')
    a, b = html.find(INICIO), html.find(FIM)
    if a >= 0 and b > a:
        html = html[:a] + bloco + html[b + len(FIM):]
    else:
        # depois do <meta charset>, que precisa ficar no começo do arquivo (o servidor nem sempre informa a codificação)
        head = re.search(r'<head[^>]*>', html, re.I)
        if not head:
            raise SystemExit(f'{destino.name}: a LP não tem <head>.')
        charset = re.compile(r'<meta\s+charset=["\']?[\w-]+["\']?\s*/?>', re.I).search(html, head.end(), head.end() + 400)
        pos = charset.end() if charset else head.end()
        html = html[:pos] + '\n' + bloco + html[pos:]
    html, n = re.subn(r'leadEndpoint\s*:\s*(""|\'\')', 'leadEndpoint:window.VeroLP?VeroLP.endpoint():""', html)
    if not n and 'leadEndpoint:window.VeroLP?VeroLP.endpoint():""' not in html:
        raise SystemExit(f'{destino.name}: não encontrei leadEndpoint:"" na LP; o formulário não chegaria ao CRM.')
    destino.write_text(html, encoding='utf-8')
    print(f'{destino.relative_to(RAIZ)}: ligada ao CRM (lp padrão "{lp}", área "{area}")')


for origem, nome, lp, area, trocas in LPS:
    gerar(origem, RAIZ / 'dist' / nome, trocas=trocas)
minificar(*(RAIZ / 'dist' / nome for _, nome, *_ in LPS))
for _, nome, lp, area, _ in LPS:
    ligar_crm(RAIZ / 'dist' / nome, lp, area)
