# LPs de captação — Vero Consórcios e Vero Planejamento

O repositório tem quatro landing pages separadas, com a mesma identidade visual (cores, fontes, componentes e modo claro/escuro):

- **Vero Consórcios** (`index.html`): consultoria de consórcio. Descrita a partir daqui.
- **Vero Planejamento** (`planejamento/index.html`): planejamento financeiro. Ver a seção [LP Vero Planejamento](#lp-vero-planejamento).
- **Troca Fácil** (`troca-facil/index.html`): consórcio de veículos para campanhas do Instagram, com consulta à Tabela FIPE. Ver a seção [LP Troca Fácil](#lp-troca-fácil).
- **Venda de carta** (`venda-carta-contemplada/index.html`, publicada como `lp.veroconsorciosbr.com.br/venda-carta.html`): a Vero compra a carta do cliente (contemplada, em andamento ou cancelada), com envio do extrato e aprovação por e-mail no CRM. Ver a seção [LP Venda de Carta](#lp-venda-de-carta).

No topo da LP de consórcios, o menu **Ecossistema** mostra o logo da Vero Planejamento ao passar o mouse; o clique abre a LP de planejamento em nova guia. A LP de planejamento não tem nenhuma referência à Vero Consórcios.

Landing page de captação de leads para consultoria de consórcio, seguindo o **Manual de identidade visual v1.0** (paleta, tipografia, elementos de interface e tom de voz). A página inteira está em um único arquivo (`index.html`, com CSS e JS embutidos), sem dependências, e pode ser hospedada em qualquer lugar.

```
index.html                    página (usa os arquivos de assets/)
dist/lp-consorcios.html       LP Vero Consórcios em arquivo único
dist/lp-planejamento.html     LP Vero Planejamento em arquivo único
dist/lp-troca-facil.html      LP Troca Fácil em arquivo único
dist/venda-carta.html         LP de venda de carta em arquivo único (lp.veroconsorciosbr.com.br/venda-carta.html)
planejamento/                 LP Vero Planejamento (index.html + assets/ próprios)
troca-facil/                  LP Troca Fácil (index.html + assets/ próprios)
venda-carta-contemplada/      LP de venda de carta: página de trabalho (index.html), .htaccess da publicação, assets/ e o leitor de PDF em assets/pdfjs/
assets/css/design-tokens.css  tokens oficiais da marca (referência)
assets/fonts/                 arquivos licenciados da Famels
assets/img/                   logo, fotos do fundador e do escritório, capa do vídeo do Trabalhe Conosco
assets/img/metodologia/       fotos dos 4 passos da Metodologia (Pexels, uso livre)
assets/video/time-vero.mp4    vídeo de fundo do Trabalhe Conosco (sem áudio, ~0,5 MB)
assets/img/adm/               logos das administradoras (Névoa, fundo transparente)
tools/converter-logo.py       converte novos logos para o padrão da faixa
tools/gerar-html-completo.py  gera os arquivos únicos da pasta dist/ (minificados)
tools/minificar.mjs           minificação usada pelo gerador (instale com: cd tools && npm install)
tools/vero-lp/vero-rastreio.js rastreio e envio ao CRM (cópia do public/lp/vero-rastreio.js do repositório do CRM)
tools/vero-lp/lp-pela-pasta.js identifica a LP pela pasta em que ela foi publicada
tools/importar-contempladas.py importa a planilha de cartas contempladas do parceiro
```

## Identidade visual aplicada

### Cores e contraste entre blocos
- **Paleta base:** Azul-noite `#0D1B2A`, Marinho `#1B263B`, Ardósia `#415A77`, Aço `#778DA9`, Névoa `#E0E1DD` e Aço-claro `#A9B8CB` (tom auxiliar).
- **Alternância de blocos:** a página alterna entre o **tema escuro** e o **tema claro** do manual. A sequência é banner (escuro) → Quem somos (claro) → Como funciona (escuro) → Soluções (claro) → Benefícios (escuro) → Utilizações (claro) → Depoimentos (escuro) → Dúvidas (claro, com o Trabalhe Conosco no fim: painel azul com vídeo e formulário claro) → rodapé (escuro).
- **Classes de tema:** `.theme-dark` e `.theme-light` trocam os tokens semânticos dentro de cada bloco, com os mesmos nomes do `design-tokens.css`. Também dá para inverter um elemento isolado: os indicadores do Quem somos ficam escuros dentro do bloco claro.
- **Azul mais profundo:** os blocos escuros usam `#08121D` e `#0B1724` (fundo externo e menu lateral do manual), para ganhar contraste com os cards Marinho.
- **Profundidade:** luz ambiente radial, degradê nos cards (`#1F2B42 → #1B263B` a 160°), vidro no menu e nas pílulas, e seções em "folhas" com cantos arredondados que se sobrepõem.

### Modo claro e modo escuro
- **Botão:** sol e lua lado a lado, numa pílula; o modo atual fica destacado. Fica ao lado do "Simular agora" e, no celular, junto do ícone do menu.
- **Modo escuro (padrão):** é o layout aprovado, com os blocos alternando entre escuro e claro.
- **Modo claro:** a página inteira fica clara. Os blocos alternam entre off-white `#F7F8F6` e Névoa `#ECEDEA` para manter o contraste entre seções, os logos das administradoras ficam em cinza-escuro e o botão principal passa a ser Azul-noite.
- **Memória:** a escolha fica salva no navegador do visitante e vale nas próximas visitas, sem piscar a página ao abrir. A troca tem uma transição suave nos navegadores que suportam.
- **Como funciona no código:** o atributo `data-theme="light"` no `<html>` aplica os tokens claros também aos blocos escuros. Os ajustes de superfícies com cor fixa ficam na seção "MODO CLARO" do CSS.

### LiquidGlass v2 (superfícies de vidro)
Camada visual de vidro aplicada sobre o layout aprovado. Textos, imagens, formulários, links, eventos e regras do simulador continuam iguais.

- **Onde fica no código:** os tokens ficam no bloco "LIQUIDGLASS v2 · TOKENS", logo depois dos temas, com valores próprios para o modo escuro e o claro. As regras dos componentes ficam na "CAMADA DE SUPERFÍCIES", no fim do CSS. Para mudar o visual, ajuste o token, e não o componente.
- **Tokens:**

  | Token | Para que serve |
  |---|---|
  | `--lg-blur-sm`, `--lg-blur`, `--lg-blur-lg`, `--lg-sat` | desfoque (10, 18 e 28px) e saturação (160%) do que fica atrás do vidro |
  | `--lg-fill-1` a `--lg-fill-4` | preenchimentos translúcidos, do mais leve (hover) ao mais denso (menu rolado, menu do celular e pop-ups) |
  | `--lg-tint`, `--lg-tint-4` | degradê dos cards e dos painéis flutuantes |
  | `--lg-edge`, `--lg-edge-hi`, `--lg-spec`, `--lg-hot` | borda fina, borda especular (o brilho no contorno) e o ponto de luz que segue o mouse |
  | `--lg-hl`, `--lg-shadow-1` a `--lg-shadow-3`, `--lg-glow` | luz interna no topo e sombras em camadas, para indicar a elevação |
  | `--lg-input`, `--lg-btn-sheen` | fundo rebaixado dos campos e brilho do botão principal |
  | `--lg-r-sm`, `--lg-r`, `--lg-r-lg`, `--lg-r-xl` | raios de 12, 18, 24 e 28px |
  | `--z-float`, `--z-bar`, `--z-header` | ordem das camadas: botão flutuante, barra do celular e cabeçalho |

- **Cabeçalho flutuante:** o menu é uma pílula de vidro bem transparente, solta do topo (tokens `--nav-fill`, `--nav-fill-2`, `--nav-edge`, `--nav-hl` e `--nav-shadow`), e fica um pouco mais densa ao rolar a página. A pílula acompanha o tom do bloco que passa por trás: vidro escuro com texto claro sobre os blocos escuros e vidro claro com texto escuro sobre os claros (função `navTom`). O item da seção que está na tela fica destacado. No computador, o logo fica à esquerda, os itens do menu ficam centralizados e, à direita, o modo claro/escuro e o "Simular agora"; a pílula tem 64px de altura.
- **Celular:** o menu abre num painel de vidro logo abaixo da pílula, e a barra "Simule seu consórcio" virou uma pílula flutuante.
- **Borda especular:** cards, cartão "Conheça a Vero" do Quem Somos, painel das soluções, painel azul e formulário do Trabalhe Conosco e painel do Ecossistema têm um contorno de luz. No computador, um ponto de brilho acompanha o mouse.
- **Desempenho:** o desfoque dos cards só é aplicado em telas grandes com mouse. No celular, os cards usam só o degradê. O simulador continua opaco, porque o efeito de virar o cartão não funciona com desfoque.
- **Compatibilidade e acessibilidade:** sem suporte a `backdrop-filter`, os vidros ficam quase opacos. Com "reduzir transparência" ativo no sistema, ficam opacos. Com "reduzir movimento", não há animação nem brilho seguindo o mouse. No alto contraste do Windows, os brilhos somem e as bordas ficam visíveis.
- **Logos:** os logos das administradoras, do BACEN e da ABAC não mudaram (mesma cor, proporção e altura).

### Recursos de modernidade e conversão
- **WhatsApp comercial:** o número (51) 98912-1113 fica no botão flutuante, nas Dúvidas e no rodapé. Saiu do cabeçalho a pedido do cliente, para deixar o menu mais leve. O clique abre o WhatsApp direto com a mensagem pronta.
- **Mensagens por origem:** cada botão de WhatsApp tem a sua mensagem, para a equipe saber de onde veio o contato, e dispara o evento `whatsapp_clique` com a origem:

  | Botão | Origem | Mensagem |
  |---|---|---|
  | Número no rodapé | `numero_rodape` | "Olá! Encontrei o WhatsApp de vocês no site da Vero Consórcios e gostaria de mais informações." |
  | Botão flutuante | `botao_flutuante` | "Olá! Vim pelo site da Vero Consórcios e gostaria de falar com um especialista." |
  | Dúvidas (FAQ) | `duvidas` | "Olá! Vim pelo site da Vero Consórcios e tenho uma dúvida sobre consórcio." |
  - **Origens que saíram:** `numero_topo` (WhatsApp do cabeçalho) e `cta_final` (CTA final "Seu próximo patrimônio começa com uma simulação."), removidos na rodada 2.
- **Faixa das administradoras parceiras em movimento** no rodapé do banner. A faixa pausa ao passar o mouse e fica estática para quem ativa "reduzir movimento" no sistema.
  - **Logos:** HS Consórcios, Racon Consórcios, Itaú Consórcios, Bradesco Consórcios, Consórcio Embracon (com a tagline), Santander Consórcios, Klubi, CNP Consórcios, Consórcio Servopa, Mapfre Consórcios e Porto Consórcio.
  - **Cor única:** todos foram convertidos para Névoa, com fundo transparente e sem as cores originais, para seguir a identidade da página. A altura de cada um equilibra o peso visual na faixa.
  - **Título da faixa:** "Administradoras Parceiras".
  - **Novos logos:** para adicionar outro no mesmo padrão, use `python3 tools/converter-logo.py original.png assets/img/adm/nome.png`. Se o arquivo vier com fundo cinza ou com o quadriculado de "transparência", acrescente `0.12` no fim do comando.
- **Logos do BACEN e da ABAC** (`assets/img/selos/`): aparecem no indicador de Regulamentação do Quem Somos e no rodapé, na mesma cor única dos logos das administradoras. A ABAC usa a versão com símbolo e sigla, porque o texto por extenso fica ilegível em tamanho pequeno.
- **Destaque nos títulos:** a palavra principal ganha um degradê da paleta. No banner, os destaques são "estratégia" e "sem pagar juros".
- **Simulador:** tem borda iluminada e brilho de fundo, e o objetivo selecionado fica em Névoa sólida.
- **Utilizações:** ao passar o mouse, o card cresce (zoom de 6%), sobe e "salta" para fora da grade, fica azul (Ardósia → Marinho) com texto e ícone claros. Se o bloco estiver no tom escuro, acontece o inverso: o card fica claro, com ícone escuro.
- **Botão principal:** Névoa nos blocos escuros e Azul-noite nos blocos claros, sempre com o máximo contraste.

### Animações em sequência
- **Quem Somos, cartão "Conheça a Vero":** card de vidro à esquerda com três abas que trocam sozinhas a cada 6 s (a barra de progresso da aba ativa mostra o tempo): **Fundador** (foto colorida, `assets/img/fundador.webp`), **Espaço** (foto do escritório, com o selo "5 anos") e **Ecossistema** (logos da Vero Consórcios e da Vero Planejamento, animados). Clicar na aba ativa pausa; o cartão só troca enquanto está na tela. Para incluir outra empresa do ecossistema, acrescente mais um logo dentro de `.vg-brands` (o divisor `<i>` separa os logos).
  - **Topo do bloco:** o rótulo "Quem Somos" e o título ficam centralizados logo no início da seção. No computador, o cartão estica até a altura do texto ao lado: começa na linha do primeiro parágrafo e termina na linha de "Acompanhamento de verdade".
- **Metodologia (Como Funciona):** cards que se expandem, um aberto por vez (modelo enviado). Os 4 cards entram um a um. O rótulo é só "Nossa Metodologia".
  - **Fotos:** cada passo tem uma foto de fundo em `assets/img/metodologia/`: bússola (Mapeamos o Objetivo, `objetivo.webp`), assinatura de contrato (Estruturamos o Crédito, `credito.webp`), rei do xadrez (Estratégia, `estrategia.webp`) e aperto de mão (Acompanhamento, `acompanhamento.webp`). Um véu Noite/Marinho mantém o texto legível; no card aberto a foto fica mais viva. Para trocar, mantenha o nome do arquivo e o formato 4:5 (800 × 1000), com o assunto no terço de cima.
  - **Origem das fotos:** banco gratuito Pexels, cuja licença permite uso comercial e edição, sem atribuição obrigatória (https://www.pexels.com/license/). Páginas: [bússola](https://www.pexels.com/photo/vintage-compass-on-dark-wooden-surface-32563237/), [assinatura](https://www.pexels.com/photo/a-person-signing-a-document-in-close-up-shot-8730987/), [rei do xadrez](https://www.pexels.com/photo/close-up-of-a-chess-king-piece-4576332/) e [aperto de mão](https://www.pexels.com/photo/persons-in-black-suit-shaking-hands-4161612/).
  - **Botão "Montar meu plano":** maior, com a seta numa bolinha de cor invertida e um halo que pulsa devagar (fica parado para quem ativa "reduzir movimento"). A frase "Simulação gratuita e sem compromisso." saiu.
  - **Com rolagem:** quando o bloco cabe na tela, ele fica preso enquanto a rolagem abre as etapas 1 → 2 → 3 → 4; só depois a página segue para Nossas Soluções. A barra embaixo mostra a etapa (01 / 04).
  - **Sem espaço** (ou com "reduzir movimento"): as etapas trocam a cada 5 s, com o botão Pausar/Reproduzir.
  - **Interação:** passar o mouse, clicar, tocar ou usar as setas do teclado abre qualquer etapa. Em telas estreitas, os cards viram uma sanfona vertical.
- **Nossas Soluções, meia-lua:** à esquerda, um arco com as 4 soluções (símbolo "V" da Vero, recortado sem fundo nem sombra e centralizado no círculo: `assets/img/logo/simbolo-claro.webp` nos círculos claros e `simbolo-escuro.webp` no círculo da solução escolhida); à direita, o painel de vidro com o texto, os pontos e o botão da solução escolhida. A marcação percorre o arco até a solução.
  - **Como trocar:** clicar nos ícones, nas setas do painel, rolar a roda do mouse sobre a meia-lua (uma solução por gesto), arrastar com o mouse ou deslizar para o lado no celular. Na primeira e na última solução, a roda do mouse volta a rolar a página normalmente.
  - **Mais procurada:** a Alavancagem Financeira mostra o selo "Mais procurada" no painel e uma estrelinha Marinho (#1B263B) no ícone da meia-lua.
  - **Botão da solução:** "Simular Aquisição", "Simular Alavancagem" e "Simular Investimento" ficam sempre centralizados no painel da direita, com a mesma largura.
- **Benefícios, carrossel (coverflow):** os 4 cards em fila com o do centro em destaque e os vizinhos menores e esmaecidos, com linhas de seda ao fundo, que se acomodam quando o card chega ao centro. Troca a cada 8 s quando o carrossel está na tela; tem setas, pontos, Pausar, arrastar/deslizar, clique no card do lado e teclado (← →). Os textos dos cards são os mesmos. Quando o Consórcio chega ao centro, a borda pulsa como "Melhor opção".
- **Demais blocos:** os itens entram em cascata, um após o outro.
  - **Onde:** títulos das seções, indicadores, diferenciais do Quem Somos, utilizações, depoimentos e perguntas, que também entram em cascata ao trocar de aba.
  - **Configuração:** cada grupo tem o atributo `data-stagger` com o intervalo em milissegundos. A direção vem de `data-rv` (`left`, `right`, `zoom` ou `fade`, que só faz o bloco aparecer, sem deslocamento).
- **Banner:** o simulador, a lista e a faixa de administradoras entram em sequência.
- **Acessibilidade:** quem ativa "reduzir movimento" no sistema vê tudo direto, sem animação.

### Tipografia
- **Títulos e números:** Famels. Enquanto a licença não estiver instalada, a página usa a substituta oficial, Manrope, carregada pelo Google Fonts.
- **Texto e interface:** Poppins, nos pesos 300 (apoio), 400 (texto), 500 (botões e rótulos) e 600 (destaques).
- **Regras do manual:** sem rótulos em MAIÚSCULAS e no máximo dois pesos por card.
- **Títulos principais:** a pedido do cliente, os nomes das seções, o menu, as abas do FAQ e os títulos do rodapé usam iniciais maiúsculas ("Nossas Soluções", "Benefícios do Consórcio", e os passos "Mapeamos o Objetivo" e "Estruturamos o Crédito"), com artigos e preposições em minúsculo. As frases de destaque continuam com inicial maiúscula só na primeira palavra.
- **Sem travessões** nos textos, para uma leitura mais natural.

### Componentes
- **Botões:** o principal é a pílula de Névoa sólida, usada para a ação mais importante de cada tela. As ações secundárias usam pílula de vidro.
- **Raios:** 12px (blocos internos), 18px (cards), 20px (painéis) e 28px (moldura). Tudo que é pequeno e clicável vira pílula.
- **Ícones:** traço de 1,7px no estilo Lucide, dentro de quadrados de vidro.
- **Status:** sempre com texto, nas cores dessaturadas do manual ("Melhor opção", "Simulação concluída").
- **Movimento:** o card sobe 2px no hover, com transição de 0,2s, e tudo fica desligado para quem ativa "reduzir movimento" no sistema.

### Tom de voz
- O número vem primeiro.
- Os botões usam verbo de ação: "Simular agora", "Montar meu plano", "Enviar currículo".
- Os erros explicam e orientam, por exemplo "Celular inválido: informe DDD e número".
- Valores seguem o padrão brasileiro (R$ 1.400.000,00, ou R$ 4 mi e R$ 1,5 mi quando o espaço é curto).

### Logotipo e nome
- **Marca:** **Vero Consórcios** é o nome e o logotipo principal da empresa. Aparece no título da página, no topo, no rodapé, nos textos de consentimento e na Política de Privacidade.
- **Duas versões do logotipo** (`assets/img/logo/`):
  - `vero-consorcios-negativo.webp`: símbolo original com o nome em Névoa. É usada nos fundos escuros (modo escuro).
  - `vero-consorcios.webp`: versão original, com o nome em azul-noite. É usada no modo claro.
- **Troca automática:** o botão de modo claro/escuro alterna as duas versões, no topo e no rodapé.
- **Tamanho:** 31px de altura na pílula do topo (30px no celular e 27px em telas de até 400px) e 72px no rodapé.
- **Favicon:** o ícone da aba do navegador usa só o símbolo "V" (`favicon.png`).
- **Arquivo vetorial:** os logos foram recortados das imagens enviadas. Quando houver o arquivo vetorial (SVG ou PDF), vale substituir para ganhar nitidez.

### Fonte Famels
Coloque os arquivos licenciados em `assets/fonts/Famels-Regular.woff2` e `assets/fonts/Famels-Italic.woff2`. A página passa a usá-los automaticamente.

## HTML completo (arquivo único)

O `dist/lp-consorcios.html` (consórcios), o `dist/lp-planejamento.html` (planejamento), o `dist/lp-troca-facil.html` (Troca Fácil) e o `dist/venda-carta.html` (venda de carta) têm tudo dentro deles: CSS, JavaScript, ícones e imagens. Funcionam sozinhos, sem a pasta `assets/`, e saem **já ligados ao CRM** (veja "Leads no CRM"). Os links entre as LPs apontam para os endereços finais: o menu Ecossistema (LP de consórcios e LP de venda de carta) abre `https://veroconsorciosbr.com.br/planejamento/` e o logo da Troca Fácil e da LP de venda de carta leva a `https://veroconsorciosbr.com.br/`.

**Onde publicar (HostGator).** Cada LP é uma pasta com um arquivo `index.html` dentro; o nome da pasta vira o endereço (minúsculas, sem acento, sem espaço, com hífen). A exceção é a LP de venda de carta, publicada como arquivo solto na raiz do `lp.`:

```
public_html/                         → veroconsorciosbr.com.br (páginas principais)
  index.html                         ← dist/lp-consorcios.html
  planejamento/index.html            ← dist/lp-planejamento.html
  seguros/index.html
lp.veroconsorciosbr.com.br/          → lp.veroconsorciosbr.com.br (LPs de campanha e de afiliados)
  troca-facil/index.html             ← dist/lp-troca-facil.html
  venda-carta.html                   ← dist/venda-carta.html (lp.veroconsorciosbr.com.br/venda-carta.html)
  .htaccess                          ← venda-carta-contemplada/.htaccess (segurança da venda-carta.html; se já existir
                                       um .htaccess na raiz do lp., acrescente o conteúdo no fim em vez de substituir)
  assets/pdfjs/                      ← opcional: venda-carta-contemplada/assets/pdfjs/; sem ela, o leitor de PDF vem do CDN jsDelivr
  afiliados/nome-do-afiliado/index.html
```

- **Precisa de internet:** só as fontes Poppins e Manrope, que vêm do Google Fonts.
- **Atualização:** sempre que uma das páginas mudar, rode `python3 tools/gerar-html-completo.py` para gerar os arquivos de novo.
- **Minificados:** os arquivos da pasta `dist/` saem compactados, sem comentários e com o JavaScript embaralhado, o que dificulta ler e reaproveitar o código publicado. Na primeira vez, instale o minificador com `cd tools && npm install` (precisa do Node.js). Sem ele, os arquivos saem normais, sem minificar. Publique sempre os arquivos da pasta `dist/`, e não o `index.html` de trabalho.
- **Vídeo do Trabalhe Conosco:** `assets/video/time-vero.mp4` também é embutido no arquivo único (~0,5 MB). Para trocar, mantenha o nome e reduza o arquivo com: `ffmpeg -i original.mp4 -an -vf "scale=576:-2" -r 24 -c:v libx264 -crf 30 -preset slow -movflags +faststart time-vero.mp4`; atualize também a capa `assets/img/time-vero.webp`.
- **Vídeo da LP de planejamento:** é embutido no arquivo único (o atual tem ~0,9 MB). Um vídeo novo acima de 8 MB não é embutido: publique `assets/video/familia.mp4` junto com o arquivo. Para reduzir um vídeo: `ffmpeg -i original.mp4 -an -vf "scale=1280:-2" -c:v libx264 -crf 30 -preset slow -movflags +faststart familia.mp4`.

## Estrutura da página

| # | Seção | Conteúdo |
|---|-------|----------|
| 0 | **Cabeçalho** | Pílula de vidro flutuante com o menu: Quem Somos, Soluções, Contempladas, Ecossistema, Trabalhe Conosco e Blog. "Contempladas" leva à tabela de cartas contempladas, na mesma página. "Trabalhe Conosco" desce até o formulário de currículo, no fim da página. "Blog" abre o blog em nova guia (endereço em `CONFIG.blogUrl`) e dispara o evento `blog_clique`. "Como Funciona" saiu do menu, mas a seção e o botão "Como funciona" do banner continuam. No computador, o logo fica à esquerda, o menu no centro e, à direita, o botão de modo claro/escuro e o "Simular agora" (o WhatsApp saiu do cabeçalho). O "Simular agora" é claro no modo escuro e escuro no modo claro. **Ecossistema:** ao passar o mouse (ou tocar), abre um painel compacto com "Conheça também" e o logo da Vero Planejamento, na versão do modo atual; o clique abre a LP de planejamento em nova guia e dispara o evento `ecossistema_clique`. No celular, o logo aparece direto no menu. O link fica em `href="planejamento/index.html"`; no arquivo único, o gerador troca pelo endereço final `https://veroconsorciosbr.com.br/planejamento/`. |
| 1 | **Banner + Simulador** | Frase de impacto: "Conquiste seu patrimônio com estratégia e sem pagar juros." Acima, o slogan "ESTRATÉGIAS PARA CONSTRUIR PATRIMÔNIO" em caixa alta (também no título da página). Simulador no lado direito, em 2 etapas, com o cartão ajustando a altura a cada etapa. **Etapa 1:** para que é o crédito (Imóvel / Veículo / Investimento), simular pelo valor do crédito (R$ 0 a R$ 4 mi) ou da parcela (R$ 300 a R$ 20.000), com slider e valores sugeridos. Não mostra estimativa. **Etapa 2:** exclusiva para os dados do lead (nome, e-mail, celular, preferência de contato e melhor horário), com aceite da Política de Privacidade e das notificações. **Retorno:** apenas uma mensagem de que um especialista vai entrar em contato pelo canal e no período escolhidos. Nenhum valor aparece na tela; o CRM recebe a escolha do cliente e a estimativa. Os indicadores (R$ 20 mi+, 83 clientes, 5 anos) saíram do banner para não repetir o Quem Somos. |
| 2 | **Quem somos** | No topo, centralizados, o rótulo "Quem Somos" e o título. Abaixo, à esquerda, o cartão animado "Conheça a Vero" (Fundador, Espaço e Ecossistema; ver Animações em sequência), com a mesma altura do texto; à direita, o texto institucional de sempre e os diferenciais. Mais abaixo, os indicadores: R$ 20 mi+, 83 clientes, 5 anos e Regulamentação, com os logos do BACEN e da ABAC. Logo abaixo, o painel de **Cartas Contempladas** (ver seção própria). |
| 3 | **Como funciona** | Metodologia em 4 passos, em cards que se expandem: mapear o objetivo, estruturar o crédito, estratégia e acompanhamento. Cada card tem uma foto de fundo. Ao lado do título, o botão "Montar meu plano", em destaque. Com rolagem, o bloco percorre as 4 etapas antes de seguir (ver Animações em sequência). |
| 4 | **Nossas soluções** | Subtítulo: "Do primeiro imóvel à multiplicação do patrimônio: o consórcio certo usado como estratégia, para os objetivos que você procura." Meia-lua com as soluções Aquisição, Alavancagem Patrimonial, Alavancagem Financeira e Investimento, e o painel da solução escolhida (ver Animações em sequência). Ao lado do arco: "Por que escolher a Vero?". A Alavancagem Financeira leva o selo "Mais procurada". Os botões usam iniciais maiúsculas ("Simular Aquisição", "Simular Alavancagem", "Simular Investimento"). Abaixo dos cards fica o **Mecanismo de Alavancagem Financeira** (ver seção própria). |
| 5 | **Benefícios** | Continua na página (saiu só do menu, que agora mostra "Contempladas"). Carrossel com quatro cards visuais (ver Animações em sequência), cada um com uma frase ou taxa de impacto e três pontos curtos. **Compra à vista:** "Liquidez zero", com custo de oportunidade, dinheiro no tempo e poder de compra e negociação. **Financiamento:** 12% a 17% de juros ao ano, com juros altos, entrada de 20% a 30% e custos invisíveis. **Home Equity:** 18% a 23% de juros ao ano, com patrimônio em risco, juros todo mês e custos de contratação. **Consórcio** (por último, com a borda iluminada como melhor opção): 1% a 2% de taxa ao ano, sem juros, com quatro benefícios (sem juros e sem entrada, preserva o capital, alavancagem financeira, planejado e estruturado). |
| 6 | **Utilizações** | Aquisição, Construção, Reforma, Quitação de Financiamento, Capital de Giro e Imóveis de Leilão. Ao passar o mouse, o card cresce e fica azul. |
| 7 | **Depoimentos de clientes** | Três depoimentos **de exemplo**, de clientes do RS (imóvel), de SC (veículo) e de SP (investimento), com avatar de iniciais. Substitua por relatos reais e autorizados antes de publicar (ver Observações). |
| 8 | **Tire suas dúvidas** | Abas centralizadas e expandidas (Consórcio / Contemplação / Documentação / Formas de Utilização), com as perguntas abrindo e fechando. A aba Consórcio explica o que é o consórcio com base na Lei 11.795/2008 e nos materiais da ABAC. No celular, as abas ficam em 2 × 2. Termina com uma chamada para o WhatsApp e, logo abaixo, com o **Trabalhe Conosco** (ver seção própria): painel azul com vídeo e formulário de currículo, lado a lado. No celular, um fica embaixo do outro. O CTA final "Simular agora" saiu na rodada 2. |
| 9 | **Rodapé** | Soluções, atendimento e redes sociais, com o logotipo maior, os logos do BACEN e da ABAC e o aviso legal. Atendimento: WhatsApp, contato@veroconsorciosbr.com.br, seg. a sex. das 8h às 18h, Porto Alegre/RS. Redes: Instagram, Facebook, LinkedIn e YouTube (@veroconsorcios). |

## Cartas Contempladas

Painel logo abaixo do Quem Somos (dentro do mesmo bloco, para manter a alternância de cores entre as seções).

- **Segmento:** o visitante escolhe pelo ícone: Imóvel ou Veículo.
- **Tabela:** 8 cotas por segmento, com Administradora, Crédito, Entrada, % Entrada (calculada, com uma casa decimal, ex.: 42,6%), Parcela e Prazo. Sem filtros, busca ou ordenação, e sem textos acima ou abaixo da tabela: só os dados.
- **Grade em escala crescente de crédito:** cada linha corresponde a um degrau da escala (`CONFIG.contempladas.escala`):

  | Segmento | Escala |
  |---|---|
  | Imóvel | R$ 100 mil · 200 mil · 300 mil · 400 mil · 500 mil · 800 mil · 1 milhão · 2 milhões ou mais |
  | Veículo | R$ 40 mil · 60 mil · 80 mil · 100 mil · 130 mil · 160 mil · 200 mil · 300 mil ou mais |

  - Para cada degrau entra uma cota de até 12% do valor (o último degrau vale "daquele valor para cima").
  - Se não houver cota para um degrau, ele é trocado pelo próximo valor de `reservas`. No estoque atual não há imóveis de R$ 2 milhões ou mais, então a grade de imóvel usa R$ 600 mil no lugar e termina na faixa de R$ 1 milhão ou mais.
  - Entre duas cotas vizinhas há sempre pelo menos 12% de diferença no crédito, e a grade sai do menor para o maior.
- **Renovação diária:** a cada dia (meia-noite, horário de Brasília) é sorteada outra cota dentro de cada degrau, mantendo a escala.
- **Tenho interesse:** abre o WhatsApp com a mensagem "Olá, vim por meio do seu site e estou interessado na carta contemplada com a configuração abaixo:", seguida do segmento, **código da cota**, administradora, crédito, entrada (e %), parcela e prazo. Dispara o evento `contemplada_interesse`.
- **No celular:** cada cota vira um cartão, com o botão em largura total.

**Estoque.** Fica em `CONFIG.contempladas.estoque` (no fim do `index.html`), entre os marcadores `CONTEMPLADAS:INICIO` e `CONTEMPLADAS:FIM`. O estoque atual veio da planilha `estoque-cotas-2026-11-07.xlsx`: 328 cotas com status "Disponível" (201 de imóvel, de R$ 62 mil a R$ 1,23 milhão, e 127 de veículo, de R$ 20 mil a R$ 412 mil). As 73 cotas reservadas ficaram de fora. Para atualizar com uma planilha nova:

```
python3 tools/importar-contempladas.py estoque.xlsx    # ou .csv (para .xlsx: pip install openpyxl)
python3 tools/gerar-html-completo.py
```

O importador lê as colunas **Código, Administradora, Segmento, Crédito, Entrada, Prazo restante e Parcela** (aceita variações nos nomes e valores com ou sem "R$"), usa só as cotas com **Status "Disponível"**, junta "Veículo" e "Veículo AF" em Veículo e ignora outros segmentos. A escala de créditos não é alterada pela importação.

## Proteção de conteúdo (todas as LPs)

- **Na página:** sem botão direito, sem selecionar ou copiar textos, sem arrastar imagens e sem os atalhos de ver código, salvar, imprimir e abrir as ferramentas do desenvolvedor (Ctrl/Cmd+U, S, P, F12, Ctrl+Shift+I/J/C). Os campos dos formulários continuam funcionando, inclusive copiar e colar.
- **No código publicado:** os arquivos da pasta `dist/` saem minificados, sem comentários e com o JavaScript embaralhado.
- **Limite:** nenhum site consegue impedir 100% a cópia. Quem souber usar as ferramentas do navegador por outros caminhos ainda consegue ver o código. A proteção afasta a cópia casual e dificulta muito o reaproveitamento.

## Mecanismo de Alavancagem Financeira

Fica no bloco Nossas Soluções, logo abaixo dos cards.

- **Topo:** o título "Mecanismo de Alavancagem Financeira" fica centralizado e ocupa a largura do painel. Logo abaixo vem a analogia da semente: com um investimento inicial baixo, a meia parcela, o cliente conquista a primeira carta; contemplada, ela é vendida com ágio e o valor da venda contrata novas cartas, sem tirar mais dinheiro do bolso.
- **Entrada:** o cliente informa o **crédito desejado** (slider, valor digitado ou sugestões) e responde se quer **repetir o ciclo**.
- **Destaque principal:** o **investimento inicial**, isto é, a meia parcela por mês (R$ 832 para R$ 300 mil), com o total dos 12 meses.
- **Gráfico:** patrimônio em 1, 3, 5 e 10 anos. Mostra só a barra e o valor acima, sem informações ao passar o mouse.
- **Características do plano:** taxa, fundo de reserva e prazo não aparecem na tela. Ficam só em `CONFIG.alavancagem`.

**Premissas** (em `CONFIG.alavancagem`):

| Premissa | Valor |
|---|---|
| Plano | imóvel, 220 meses, taxa de administração 20%, fundo de reserva 2%, meia parcela |
| 1ª carta | contemplada por sorteio em 12 meses e vendida com ágio de 20% do crédito |
| Ciclos seguintes | 27% de chance de contemplação ao ano por carta ativa (`probContemplacao`) |
| Poupança | 7,8% a.a., média de 2023 (8,04%), 2024 (7,09%) e 2025 (8,26%) (`poupanca`) |
| Renda fixa | 14% a.a. nos anos 1 a 3, 10% nos anos 4 e 5 e 8% nos anos 6 a 10 (`rendaFixa`) |

**Não repetir o ciclo.** No ano 1, o patrimônio é o valor da venda da carta. Depois, esse valor rende na poupança até os 10 anos.

**Repetir o ciclo (projeção "pé no chão").**
1. **Ano 1:** uma carta, contemplada em 12 meses e vendida.
2. **A cada ano seguinte:** o valor das vendas paga a meia parcela das cartas ativas e contrata até N novas cartas (N = cartas que uma venda paga até contemplar; com estas premissas, 6). Nada sai do bolso do cliente.
3. **Contemplação:** só cerca de 27% das cartas ativas são contempladas e vendidas no ano, e não 100%. As demais continuam no grupo, pagando meia parcela, e concorrem no ano seguinte.
4. **Patrimônio:** é o valor em caixa. As cartas ainda não contempladas não entram na conta, o que deixa a projeção conservadora.

**Comparativo com a renda fixa** (só quando repete o ciclo, ao lado dos 10 anos). Aplica a mesma meia parcela na renda fixa por 12 meses, com juros compostos mensais. O 1º aporte não rende no mês em que entra; no 2º mês, rende sobre o 1º, e assim por diante. Depois do 12º mês, não há novos aportes e o saldo segue só com a rentabilidade de cada período.

**Exemplo com R$ 300 mil** (meia parcela de R$ 832, R$ 9.982 em 12 meses e venda de R$ 60 mil):

| Cenário | 1 ano | 3 anos | 5 anos | 10 anos |
|---|---|---|---|---|
| Repetindo o ciclo | R$ 60 mil | R$ 155,6 mil | R$ 331,2 mil | R$ 930,9 mil |
| Sem repetir (poupança) | R$ 60 mil | R$ 69,7 mil | R$ 81 mil | R$ 118 mil |
| Renda fixa, mesmo investimento | | | | R$ 24,5 mil |

Abaixo do gráfico ficam o botão e um aviso curto. Ele explica que a simulação é ilustrativa e varia de acordo com o plano selecionado e a adoção da estratégia. Também informa as premissas: sem repetir o ciclo, o valor da venda rende conforme a poupança, considerando o histórico dos últimos três anos; para a renda fixa, a rentabilidade bruta considerada como projeção é de 14% a.a. do ano 1 ao 3, 10% do ano 3 ao 5 e 8% do ano 5 ao 10.

**Pop-up "Montar estratégia de alavancagem".** O botão abre um cadastro rápido por cima da página, no mesmo visual. O formulário pede:
- nome, telefone/WhatsApp e e-mail;
- crédito desejado, já preenchido com o valor simulado e ajustável pelo slider ou digitando;
- quando pretende iniciar: De imediato, 1 a 3 meses, 6 a 12 meses ou Apenas pesquisando;
- preferência de contato (Ligação ou WhatsApp, que vem marcado) e melhor horário (Manhã, Tarde ou Noite);
- aceite da Política de Privacidade.

Ao enviar, o lead vai para o mesmo CRM e aparece uma confirmação com o nome do cliente, o canal e o período escolhidos.

## Trabalhe Conosco

Fica no fim da página, no lugar do antigo CTA final. O item "Trabalhe Conosco" do menu desce até o formulário.

- **À esquerda, painel azul com vídeo:** o vídeo `assets/video/time-vero.mp4` roda ao fundo, sem som e em câmera lenta (0,7×), com uma máscara Azul-noite que escurece a imagem e fica mais densa embaixo, onde está o texto. O painel continua escuro também no modo claro. Texto: "Carreira na Vero", "Conheça o ecossistema Vero por dentro." e o convite para fazer parte do time, com um único botão, "Acessar nosso LinkedIn". O vídeo só carrega quando o bloco se aproxima da tela, pausa fora dela e, com "reduzir movimento", fica só a capa (`assets/img/time-vero.webp`).
- **À direita, formulário:** o selo "Trabalhe Conosco" e o título "Faça parte do time Vero." ficam centralizados e maiores, com o texto de apoio logo abaixo. O botão "Enviar currículo" é azul (Ardósia → Marinho) e centralizado.
- **Campos:** nome completo, telefone/WhatsApp (com máscara), e-mail, expectativa salarial, currículo e aceite da Política de Privacidade. Todos são obrigatórios.
- **Expectativa salarial:** valor mensal bruto, em reais inteiros. O campo aceita só números e formata enquanto o candidato digita (ex.: R$ 4.500).
- **Currículo:** PDF, DOC ou DOCX, até 5 MB. O candidato clica para escolher o arquivo ou arrasta para a área tracejada. Formato errado ou arquivo grande demais mostram o erro na hora.
- **LinkedIn:** o botão "Acessar nosso LinkedIn" fica no painel azul. Depois do envio, aparece "Acompanhe a Vero no LinkedIn". Os dois abrem a página da empresa em nova guia.
- **Envio com endereço configurado** (`CONFIG.trabalheConosco.endpoint`): o formulário faz um `POST` `multipart/form-data` com os campos `nome`, `telefone`, `email`, `expectativa_salarial` (só números, em reais), `curriculo` (o arquivo), `aceite_privacidade`, `origem` ("LP Trabalhe Conosco"), `pagina`, `data` e as UTMs. O serviço precisa responder com status 2xx e liberar CORS para o domínio da página. Se falhar, o candidato vê uma mensagem com o e-mail para envio direto, e os dados ficam no formulário.
- **Serviços que recebem arquivo:** serviços de formulário como Formspree e Getform, ou um webhook próprio (n8n, Make, Google Apps Script salvando no Drive).
- **Sem endereço configurado (situação atual):** o botão abre o e-mail do candidato, já com o destinatário (`CONFIG.trabalheConosco.email`), o assunto e os dados preenchidos, incluindo a expectativa salarial. O navegador não permite anexar o arquivo sozinho, então a confirmação pede para o candidato anexar o currículo no e-mail antes de enviar.
- **Privacidade:** os eventos não levam dados pessoais, e o envio de currículo não dispara as conversões de anúncio (`generate_lead` e `Lead`).

## Configurações

Ficam no objeto `CONFIG`, no início do `<script>`, perto do fim do `index.html`:

```js
whatsapp: '5551989121113',   // WhatsApp comercial (51) 98912-1113: DDI + DDD + número
leadEndpoint: '',            // vazio aqui: o gerador liga ao CRM nos arquivos do dist/ (veja "Leads no CRM")
blogUrl: 'https://veroconsorciosbr.com.br/blog/', // endereço do blog (item "Blog" do menu)
trabalheConosco: { endpoint: '', email: 'contato@veroconsorciosbr.com.br', maxMB: 5 }, // currículos
categorias: { imovel: { prazo, taxaAdm, fundoReserva, reducao, ... }, ... }
```

- **Cálculo do resultado:** a parcela é `crédito × (1 + taxaAdm + fundoReserva) ÷ prazo`. Ajuste `prazo`, `taxaAdm` e `fundoReserva` conforme a tabela da administradora.
- **Valores sugeridos:** as listas `chipsCredito` e `chipsParcela` definem as sugestões de cada categoria.

## Leads no CRM (todas as LPs)

Todo arquivo da pasta `dist/` sai ligado ao CRM (`https://crm.veroconsorciosbr.com.br/api/publico/lp/leads`), sem configurar nada na hospedagem. O gerador embute no `<head>` o bloco `vero-lp` (o mesmo formato do `scripts/preparar-lp.js` do CRM) e troca o `leadEndpoint` vazio da LP pelo endereço do CRM.

- **A LP se identifica pela pasta.** O lead chega ao CRM com o identificador da página de onde veio: `veroconsorciosbr.com.br/planejamento/` → `planejamento`; `lp.veroconsorciosbr.com.br/troca-facil/` → `troca-facil`; `lp.veroconsorciosbr.com.br/afiliados/joao-silva/` → `afiliados-joao-silva`. Na raiz do site, vale o identificador padrão da LP (`consorcios`). O mesmo arquivo pode ser publicado em várias pastas (ex.: uma por afiliado), e cada uma chega ao CRM separada. No CRM, o lead entra com origem LP, a LP, o formulário, a área, a página, as UTMs, o primeiro e o último toque e os identificadores de clique (gclid, fbclid…), e a roleta distribui.
- **Nome amigável no CRM:** em Ferramentas › LPs e rastreio, cadastre o identificador (ex.: `afiliados-joao-silva`) com nome e área. Sem cadastro, o lead chega como "LP Afiliados joao silva", com a área da LP.
- **Identificador e área de cada LP:** tabela `LPS` do `tools/gerar-html-completo.py` (consórcios → `consorcios`/`consorcio`; planejamento → `planejamento`/`planejamento`; Troca Fácil → `troca-facil`/`consorcio`; venda de carta → `venda-carta`/`consorcio`). Um arquivo solto também se identifica pelo nome: `lp.veroconsorciosbr.com.br/venda-carta.html` → `venda-carta`. Uma LP nova entra nessa tabela, e o gerador recusa uma LP sem `leadEndpoint`, para nenhuma sair desligada do CRM.
- **LP de venda de carta:** não gera lead. Ela envia a carta para a **compra de contempladas** do CRM (`/api/publico/compra-contemplada`), com o extrato anexado (envio "compra" na tabela `LPS`; o gerador confere essa rota em vez do `leadEndpoint`). Veja a seção [LP Venda de Carta](#lp-venda-de-carta).
- **Sites autorizados no CRM:** o CRM grava o lead de qualquer endereço, mas só libera a resposta ao navegador para os sites da lista `LP_ALLOWED_ORIGINS` (variável do CRM na Vercel). Inclua `https://lp.veroconsorciosbr.com.br` na lista, junto com `https://veroconsorciosbr.com.br` e `https://www.veroconsorciosbr.com.br`. **Na LP de venda de carta isso é obrigatório:** ela envia em JSON, e o navegador pergunta ao CRM antes de enviar; sem o site na lista, a carta não é enviada (o visitante vê o aviso com a opção do WhatsApp).
- **Testes:** abrir o arquivo do `dist/` no computador e enviar o formulário cria um lead de verdade no CRM. Use dados de teste e apague o cadastro depois.
- **Rastreio:** o `tools/vero-lp/vero-rastreio.js` é cópia do `public/lp/vero-rastreio.js` do repositório do CRM. Quando o CRM mudar esse arquivo, copie de novo e gere os arquivos.

## Integração com CRM e anúncios

**Formato do envio.** Os formulários enviam o lead por `POST` (JSON, como texto simples para o navegador não fazer a pré-checagem) para `CONFIG.leadEndpoint`. Se o CRM demorar mais de 4 segundos, a confirmação aparece mesmo assim.

Campos do **simulador** (etapa 2):
- `nome`, `email`, `celular`, `preferencia_contato`, `melhor_horario`
- `categoria`, `modo`, `credito`, `parcela`, `prazo`
- aceites, `origem` ("LP Simulador"), `pagina`, `data`
- `utm` (`utm_*`, `gclid`, `fbclid`)

Campos do **pop-up de alavancagem**:
- `tipo` ("alavancagem_financeira"), `nome`, `telefone`, `email`, `credito`
- `inicio`, `preferencia_contato`, `melhor_horario`
- `simulacao` (`credito_simulado`, `repetir_ciclo`, `investimento_inicial_mensal`, `patrimonio_projetado_10_anos`)
- `aceite_privacidade`, `origem` ("LP Mecanismo de Alavancagem"), `pagina`, `data`, `utm`

**Eventos.** Estes eventos são enviados ao `window.dataLayer` (Google Tag Manager), sem dados pessoais. Os de acesso, rupturas de sessão e segurança estão em [Google Tag Manager e GA4](#google-tag-manager-e-ga4-lp-principal).

| Evento | Quando |
|--------|--------|
| `simulacao_iniciada` | primeira interação com o simulador |
| `simulacao_etapa1` | clique em "Simular agora" |
| `lead_simulacao` | lead do simulador enviado (use como conversão no Google Ads e no Meta) |
| `alavancagem_popup_aberto` | clique em "Montar estratégia de alavancagem" |
| `lead_alavancagem` | lead do pop-up de alavancagem enviado (conversão) |
| `tema_alterado` | troca entre modo claro e escuro |
| `whatsapp_clique` | clique em qualquer botão de WhatsApp, com a `origem` (ver tabela acima) |
| `contempladas_segmento` | troca de segmento na tabela de cartas contempladas |
| `contemplada_interesse` | clique em "Tenho interesse" (segmento, administradora e crédito) |
| `curriculo_enviado` | currículo enviado no Trabalhe Conosco, com o `metodo` (`endpoint` ou `email`) |
| `linkedin_clique` | clique no LinkedIn do Trabalhe Conosco, com a `origem` (`trabalhe_conosco`, no painel azul, ou `trabalhe_conosco_envio`, depois do envio) |
| `blog_clique` | clique em "Blog" no menu |

As conversões do GA4 e do Google Ads saem do GTM, a partir de `lead_simulacao` e `lead_alavancagem`. Se o Meta Pixel (`fbq`) estiver na página, os dois leads também disparam `Lead`. O envio de currículo não dispara essas conversões.

## Google Tag Manager e GA4 (LP principal)

A LP principal (`index.html` → `dist/lp-consorcios.html` → `public_html/index.html`) tem o **Google Tag Manager, contêiner `GTM-WD26V7W4`**, com o código de instalação atual do Google, o mais alto possível no `<head>`. O GA4 é configurado dentro do GTM, não na página. As marcas `<!-- htmlmin:ignore -->` em volta do código deixam ele fora da minificação do gerador.

### O que a página envia

Tudo vai para o `window.dataLayer`, **sem nome, e-mail, telefone nem o que foi digitado**: só nomes de seções e de campos, números e códigos. Cada evento zera os parâmetros do evento anterior, para o GA4 não receber valores antigos.

**Acessos e rupturas de sessão**

| Evento | Quando | Parâmetros |
|--------|--------|-----------|
| `secao_vista` | a seção chega ao meio da tela pela primeira vez (o rodapé, quando 1/4 dele aparece) | `secao`: `inicio`, `quem-somos`, `contempladas`, `como-funciona`, `solucoes`, `alavancagem`, `beneficios`, `utilizacoes`, `depoimentos`, `duvidas`, `trabalhe-conosco`, `rodape` |
| `rolagem` | a rolagem passa de 25, 50, 75 e 90% da página (uma vez cada) | `percentual` |
| `saida_pagina` | a pessoa fecha a página, sai dela ou troca de aba ou de app (uma vez por visita; de novo se ela voltar pelo botão Voltar) | `ultima_secao` (onde ela estava), `rolagem_max` (%), `tempo_s` (segundos na página) |

**Formulários** (`formulario`: `simulacao`, `alavancagem` ou `trabalhe_conosco`)

| Evento | Quando | Parâmetros |
|--------|--------|-----------|
| `form_inicio` | primeira interação com os campos do formulário | `formulario` |
| `form_erro` | tentativa de envio com campos inválidos (no simulador, também o valor zerado) | `formulario`, `campos` (ex.: `email,celular`) |
| `form_falha` | o CRM (ou o endereço do Trabalhe Conosco) recusou o envio ou não respondeu | `formulario`, `http` (código da resposta; `0` = sem conexão) |
| `form_abandono` | a pessoa saiu da página com o formulário começado e não enviado | `formulario`, `etapa` (`simulador` ou `popup` = só abriu; `dados` = chegou aos dados pessoais), `ultimo_campo` (o último campo em que mexeu), `tempo_s` |

O `form_abandono` vai na primeira saída da página. Se a pessoa voltar depois e enviar, o lead também aparece. Para a taxa de abandono, use o funil (`form_inicio` → `lead_simulacao`); o `form_abandono` mostra **onde** ela parou.

**Segurança: `alerta_seguranca`**, com `tipo` e `detalhe` (e `formulario`, quando houver):

| `tipo` | O que indica |
|--------|--------------|
| `iframe` | a página foi aberta dentro de outro site (`detalhe`: o site) — cópia ou golpe |
| `dominio_nao_oficial` | a página está publicada num endereço que não é `veroconsorciosbr.com.br` (`detalhe`: o endereço) — cópia da página |
| `automacao` | navegador controlado por programa (robô, teste automatizado, ferramentas como o PageSpeed) |
| `inspecao_codigo` | atalho para abrir o código ou as ferramentas do desenvolvedor (F12, Ctrl+U, Ctrl+Shift+I…) — uma vez por visita |
| `entrada_suspeita` | texto com cara de ataque num campo (código, SQL, caminho de arquivo); o `detalhe` é só o **nome** do campo, nunca o texto |
| `envio_rapido` | formulário enviado menos de 3 segundos depois de a página abrir |
| `envio_sem_digitacao` | formulário enviado com os campos de texto preenchidos sem nenhuma digitação (por programa) |
| `envio_bloqueado` | o CRM recusou por excesso de envios (`429`) ou bloqueio (`403`) |

São sinais, não provas: um teste com ferramenta automatizada aparece como `automacao`, e quem aperta F12 por curiosidade aparece como `inspecao_codigo`. O que importa é a repetição: muitos alertas do mesmo tipo, da mesma cidade ou da mesma origem, no mesmo dia.

**Limites.** O GA4 só vê quem abre a página no navegador. Ataques que vão direto ao servidor (robôs que enviam ao CRM sem abrir a página, varreduras de pastas, tentativas de senha) **não aparecem no GA4**. Para esses, use:
- **HostGator** (cPanel › Métricas): *Visitantes* e *Erros* mostram os acessos e as tentativas a páginas que não existem (ex.: `/wp-login.php`, `/.env`), com o IP; em *Segurança › Bloqueador de IP* dá para bloquear um endereço.
- **Vercel** (projeto do CRM › Logs): os envios recusados com `429` (muitos envios do mesmo IP) e as origens recusadas.

### Configurar o GA4 no GTM (uma vez)

1. **GA4**: em [analytics.google.com](https://analytics.google.com), *Administrador › Coleta e modificação de dados › Fluxos de dados › Web* (crie o fluxo para `veroconsorciosbr.com.br`, se não existir) e copie o **ID de medição** (`G-XXXXXXXXXX`).
2. **Importar no GTM**: em [tagmanager.google.com](https://tagmanager.google.com), contêiner `GTM-WD26V7W4` › *Administrador › Importar contêiner* › arquivo `tools/gtm/gtm-lp-consorcios.json` › espaço de trabalho *Existente* › **Mesclar** › *Renomear tags, acionadores e variáveis conflitantes* › *Confirmar*. Isso cria:
   - a variável **`GA4 - ID de medição`** (constante);
   - a tag **`GA4 - Google tag`** (todas as páginas: carrega o GA4 e envia o `page_view`);
   - a tag **`GA4 - Eventos da LP`**, que envia cada evento da tabela acima com o mesmo nome e os parâmetros dele;
   - o acionador **`CE - Eventos da LP (rastreio da página)`** e uma variável `DLV - …` por parâmetro.
3. Abra a variável `GA4 - ID de medição` e troque `G-XXXXXXXXXX` pelo seu ID.
4. Se o contêiner **já tinha** uma tag do Google com o mesmo ID `G-`, apague uma das duas (senão as visitas contam em dobro).
5. **Visualizar** (Tag Assistant) com o endereço do site: role a página, abra o simulador e confira os eventos e a tag `GA4 - Eventos da LP` disparando. Depois, **Enviar › Publicar**.

Sem importar: crie as mesmas peças à mão. Uma tag *Evento do Google Analytics* com nome do evento `{{Event}}`, os parâmetros da tabela como *Variável da camada de dados* e o acionador *Evento personalizado* com a expressão regular `^(secao_vista|rolagem|saida_pagina|form_inicio|form_erro|form_falha|form_abandono|simulacao_iniciada|simulacao_etapa1|lead_simulacao|alavancagem_popup_aberto|lead_alavancagem|whatsapp_clique|blog_clique|ecossistema_clique|linkedin_clique|tema_alterado|contemplada_interesse|contempladas_segmento|curriculo_enviado|alerta_seguranca)$`.

### Depois, no GA4

1. **Retenção de dados**: *Administrador › Coleta e modificação de dados › Retenção de dados* › **14 meses**. O padrão é 2 meses, e as explorações (funil, forma livre) só enxergam esse período.
2. **Dimensões personalizadas** (*Administrador › Exibição de dados › Definições personalizadas › Criar dimensão personalizada*, escopo *Evento*), com o mesmo nome do parâmetro: `secao`, `ultima_secao`, `percentual`, `formulario`, `etapa`, `ultimo_campo`, `campos`, `http`, `tipo`, `detalhe`, `origem`, `categoria`. **Métricas personalizadas**: `tempo_s` (segundos), `rolagem_max` e `credito` (moeda). O GA4 só mostra os parâmetros a partir do dia em que eles são registrados.
3. **Eventos principais** (as antigas conversões; *Administrador › Exibição de dados › Eventos principais › Novo evento principal*): `lead_simulacao` e `lead_alavancagem` (e `whatsapp_clique`, se quiser contar o contato pelo WhatsApp), com o nome exato. Depois importe-os no Google Ads como conversões.
4. **Medição otimizada** (*Administrador › Coleta e modificação de dados › Fluxos de dados › Web*): pode desligar *Interações com formulários*, que fica duplicada com `form_inicio` e os leads. As outras podem ficar ligadas.
5. **Relatórios** (*Explorar*):
   - **Onde as visitas se interrompem**: *Forma livre* com a dimensão `ultima_secao` e a contagem do evento `saida_pagina`.
   - **Funil do simulador**: *Exploração de funil* com `simulacao_iniciada` → `simulacao_etapa1` → `form_inicio` (formulario = simulacao) → `lead_simulacao`. Faça o mesmo com `alavancagem_popup_aberto` → `form_inicio` → `lead_alavancagem`.
   - **Campos que travam**: `form_erro` por `campos`, e `form_abandono` por `ultimo_campo` e `etapa`.
   - **Segurança**: `alerta_seguranca` por `tipo` e `detalhe`, com país, cidade, navegador e origem do tráfego.

**LGPD.** A Política de Privacidade (modal `#privacy`) ganhou o item *Cookies e medição de acessos*. O GTM e o GA4 usam cookies; para pedir consentimento antes de medir, recomenda-se um aviso de cookies com o *Modo de consentimento* do Google (ainda não instalado).

## O que falta preencher
- [x] WhatsApp comercial: (51) 98912-1113 (botão flutuante, Dúvidas e rodapé)
- [x] Envio dos leads ao CRM (gerador, em todos os arquivos do `dist/`)
- [ ] Incluir `https://lp.veroconsorciosbr.com.br` em `LP_ALLOWED_ORIGINS` no CRM (Vercel) — sem isso a LP de venda de carta não envia
- [x] Estoque de cartas contempladas do parceiro (planilha de 07/11/2026)
- [ ] Atualizar o estoque de contempladas sempre que o parceiro enviar a planilha nova (`tools/importar-contempladas.py`)
- [x] Logos das 11 administradoras parceiras
- [ ] Confirmar com cada administradora o uso do logo na versão monocromática
- [x] Logotipo Vero Consórcios (versões para modo escuro e claro)
- [ ] Logotipo em arquivo vetorial (SVG) e arquivos da fonte Famels
- [x] Foto do escritório (seção Quem somos)
- [x] Foto do fundador colorida (cartão "Conheça a Vero")
- [x] Símbolo "V" sem sombra (meia-lua das Nossas Soluções)
- [x] Fotos dos 4 passos da Metodologia (Pexels)
- [ ] Confirmar a grafia do nome do fundador na legenda do cartão ("Gabriel Bavresco") e o cargo ("Fundador da Vero Consórcios")
- [ ] Revisar o texto do painel azul do Trabalhe Conosco ("Conheça o ecossistema Vero por dentro.")
- [ ] Trocar os depoimentos de exemplo por três depoimentos reais, autorizados, com nome, cidade e foto
- [x] E-mail, cidade, horário e redes sociais, com YouTube (rodapé)
- [ ] CNPJ no aviso legal do rodapé, quando a alteração na Junta for concluída
- [ ] Texto da Política de Privacidade (modal `#privacy`), revisado pelo jurídico
- [ ] Incluir na Política de Privacidade o uso de dados e currículos em processos seletivos (Trabalhe Conosco)
- [ ] Endereço de envio dos currículos (`CONFIG.trabalheConosco.endpoint`) e o e-mail que recebe (hoje contato@veroconsorciosbr.com.br)
- [ ] Publicar o blog em https://veroconsorciosbr.com.br/blog/ (hoje o endereço responde "página não encontrada") ou trocar `CONFIG.blogUrl` pelo endereço certo
- [ ] Revisar as premissas do Mecanismo de Alavancagem (27%, poupança e renda fixa) e as taxas do bloco Benefícios quando a Selic mudar
- [ ] Confirmar o uso dos logos do BACEN e da ABAC (a ABAC tem regras para associados)
- [x] Google Tag Manager (`GTM-WD26V7W4`) na LP principal, com os eventos de acesso, rupturas de sessão e segurança
- [ ] GA4 dentro do GTM: importar `tools/gtm/gtm-lp-consorcios.json`, pôr o ID `G-` e publicar (ver [Google Tag Manager e GA4](#google-tag-manager-e-ga4-lp-principal))
- [ ] No GA4: retenção de 14 meses, dimensões personalizadas, eventos principais (`lead_simulacao`, `lead_alavancagem`) e conversões no Google Ads
- [ ] Aviso de cookies com o Modo de consentimento do Google (recomendado pela LGPD)

## LP Vero Planejamento

Página separada (`planejamento/index.html`), com a mesma base visual da LP de consórcios e o logotipo da **Vero Planejamento** (versão negativa no modo escuro e original no modo claro, em `planejamento/assets/img/logo/`).

```
planejamento/index.html                         página
planejamento/assets/img/logo/                   logotipo (positivo e negativo) e favicon
planejamento/assets/img/dashplan.webp           tela do Dashplan (com o logotipo corrigido)
planejamento/assets/img/planejadores/           fotos dos planejadores
planejamento/assets/video/familia.mp4           vídeo de fundo do topo (1280 px, sem áudio, ~0,9 MB)
planejamento/assets/video/familia-poster.webp   quadro de capa, mostrado enquanto o vídeo carrega
```

| # | Seção | Conteúdo |
|---|-------|----------|
| 0 | **Cabeçalho** | Benefícios, Como Começar, Jornada, Soluções, Planejadores, WhatsApp, botão "Solicitar Atendimento" (abre o pop-up) e ícone de modo claro/escuro. |
| 1 | **Topo** | Vídeo da família do lado esquerdo, atrás do texto, com leve desfoque e uma máscara de opacidade azul-noite que some em direção ao formulário (`.hero-video`). Frase de efeito à esquerda e formulário em 2 etapas à direita. No celular, o vídeo fica atrás do texto e some antes do formulário. |
| 2 | **Benefícios do Planejamento** | Seis cartões com o título e o "Benefício com Planejamento": Organização da Vida Financeira e Patrimonial, Proteção e Sucessão Familiar, Otimização de Investimentos, Concretização de Objetivos e Desejos, Expansão Patrimonial e Eficiência Fiscal e Tributária. Entram em cascata, com um brilho que segue o cursor. |
| 3 | **Passo a passo** | Esteira com trilha clicável (1 a 5) e setas: Agendamento, Reunião de Diagnóstico, Plano de Planejamento Financeiro, Reunião de Consultoria e Acompanhamento. Avança sozinha até o visitante interagir; no celular, dá para deslizar. |
| 4 | **Jornada** | As cinco etapas do processo (Mapear e Organizar, Proteger, Expansão de Patrimônio, Investimento e Conscientização), com a mesma trilha animada da metodologia da LP de consórcios. Expansão de Patrimônio tem só a etiqueta "Alavancagem Patrimonial", e Conscientização usa um ícone de educação com passagem de bastão. |
| 5 | **Ferramentas e Soluções** | Tela do Dashplan em um notebook (dois terços do bloco) e, ao lado, as seis soluções: Planejamento Financeiro 360º, Revisão Tributária e Fiscal, Aposentadoria, Expansão de Patrimônio, Planejamento Sucessório e Sucessão Familiar e Patrimonial. O botão "Solicitar Atendimento" fica centralizado no fim do bloco. |
| 6 | **Planejadores da Vero** | Cartão com foto, nome em destaque e, logo abaixo, o cargo (Gabriel Bavaresco, Planejador Financeiro). A foto fica em tons de cinza e ganha cor ao passar o mouse. Para incluir outro planejador, copie o `<article class="person">`. |
| 7 | **Dúvidas** | FAQ em abas: Planejamento, Como Funciona e Segurança e Privacidade. |
| 8 | **Depoimentos** | Três depoimentos **de exemplo** no formato da LP de consórcios (ver Observações). |
| 9 | **Encerramento** | Painel final com "Solicitar Atendimento" e "Falar com um planejador" (WhatsApp), e o rodapé. |

**Formulário em 2 etapas (topo e pop-up).** O mesmo formulário aparece no topo e no pop-up "Solicitar Atendimento", aberto pelos botões do cabeçalho, do passo a passo, da jornada, das soluções, dos planejadores, das dúvidas, do encerramento, do rodapé e da barra fixa do celular.
- **Etapa 1 (objetivo):** escolhas de um toque, em linhas curtas.
  - Objetivo, com 6 ícones: Sair das dívidas, Controle de gastos, Proteção familiar, Adquirir um imóvel, Fazer uma viagem e Começar a investir.
  - Prazo: Até 6 meses · 1 a 3 anos · Mais de 3 anos.
  - Renda familiar mensal: Até R$ 7 mil · R$ 7 a 10 mil · R$ 10 a 15 mil · + R$ 15 mil.
  - Consegue guardar ou investir todo mês: Sim · Não.
- **Etapa 2 (dados):** os mesmos campos da LP de consórcios: nome, e-mail, celular, preferência de contato, melhor horário e os dois aceites.

**Envio para o CRM.** POST JSON para `CONFIG.leadEndpoint` (no fim do `planejamento/index.html`), com `tipo` "planejamento_financeiro", `nome`, `email`, `celular`, `preferencia_contato`, `melhor_horario`, `objetivo`, `prazo`, `renda_familiar`, `consegue_guardar`, aceites, `origem` (ex.: "LP Planejamento · topo" ou "LP Planejamento · popup_jornada"), `pagina`, `data` e `utm`.

**Eventos (dataLayer).** `planejamento_iniciado`, `planejamento_etapa1`, `lead_planejamento` (conversão), `atendimento_popup_aberto` (com o botão de origem), `whatsapp_clique` e `tema_alterado`.

**O que falta na LP de planejamento**
- [x] Vídeo de fundo da família
- [ ] E-mail de contato (`contato@veroplanejamento.com.br` está provisório) e redes sociais
- [x] Envio dos leads ao CRM (gerador)
- [x] Endereço da LP (`veroconsorciosbr.com.br/planejamento/`), usado no menu Ecossistema da LP de consórcios
- [ ] Trocar os depoimentos de exemplo por relatos reais e autorizados
- [ ] Fotos de outros planejadores, se houver

## LP Troca Fácil

Página separada (`troca-facil/index.html`) para anúncios de consórcio de veículos no **Instagram**. É pensada primeiro para o celular (o navegador interno do Instagram) e também funciona no computador. Usa a marca e a identidade da Vero Consórcios, **sempre no modo escuro**, e não tem menu: o único objetivo é a simulação.

| # | Seção | Conteúdo |
|---|-------|----------|
| 0 | **Cabeçalho** | Logo (leva à LP principal da Vero Consórcios: `../index.html`, ou `https://veroconsorciosbr.com.br/` no arquivo único), WhatsApp e botão "Simular agora", que leva direto ao formulário. |
| 1 | **Topo** | Foto de banner no alto (família no carro novo), que esmaece no fundo escuro; o texto e a simulação começam sobre a parte que esmaece, sem cobrir os rostos. No celular, tudo centralizado: "Troca Fácil · Consórcio de Veículos", "Troque de carro sem juros e sem entrada.", a subheadline, os três itens com ícone (avaliação pela FIPE, estratégia de lance, carro novo ou seminovo) e o botão "Simular troca", que leva ao formulário logo abaixo. No computador, o formulário fica à direita. |
| 1b | **Planos por modelo** | Carrossel de modelos Volkswagen (Tera, Polo, Virtus, Saveiro, T-Cross, Nivus, Taos, Tiguan, ID.4 e Amarok) com foto, **valor na Tabela FIPE 0 km** e a **parcela inicial por mês**, os dois em destaque. Ao chegar no cartão, o carro "vira": a foto de lado dá lugar à de frente (no computador, ao passar o mouse). Desliza com o dedo, com as setas, com o teclado ou arrastando com o mouse; os pontos mostram a posição. "Simular este carro" leva o crédito, que não aparece no cartão, para a simulação. |
| 2 | **Como Funciona** | Linha do tempo que acompanha a rolagem: a linha se preenche, um carrinho desce por ela e cada etapa acende ao passar pelo meio da tela (Avaliação do Carro, Oferta de Lance, Validação da Contemplação, Faturamento do Bem). |
| 3 | **Consórcio x Financiamento** | O cliente escolhe o valor do carro no slider, digitando ou nos atalhos de R$ 60, 100, 150 e 200 mil. Dois cartões resumidos lado a lado (Financiamento x Consórcio, com o selo "Melhor escolha"), com o **valor final** em destaque em cada um e a economia no cartão do consórcio. Abaixo, "Com o consórcio, você economiza R$ X" e o botão "Simular minha troca". |
| 4 | **Dúvidas** | Oito perguntas sobre troca com consórcio, em lista única. |
| 5 | **Encerramento e rodapé** | Painel final com "Simular minha troca" e WhatsApp; rodapé com BACEN, ABAC, atendimento e redes. |

**Simulação, etapa 1.**
- **O que você quer fazer?** "Trocar meu carro" (já vem marcado) ou "Comprar um carro".
- **Valor do novo veículo:** slider de R$ 30 mil a R$ 500 mil, campo para digitar e quatro valores fixos numa linha só (R$ 60, 100, 150 e 200 mil).
- **Trocar meu carro:** o visitante informa o carro atual pela **Tabela FIPE**, como no site da FIPE:
  - **Marca:** campo de busca com as marcas mais buscadas no topo.
  - **Modelo:** campo de busca (ex.: "onix 1.0"), porque algumas marcas têm mais de 500 modelos.
  - **Ano e modelo:** lista com os anos daquele modelo ("Zero KM" para os 0 km).
  - Ao escolher o ano, aparece o **valor FIPE**, o mês de referência, o código FIPE e quanto o carro representa do valor do novo veículo.
  - **Seu carro está quitado?** Sim ou Não. No "Não", aparece a explicação de que o especialista calcula o saldo do financiamento.
  - **Não encontrou o carro?** Um link troca a busca por um campo para digitar o valor aproximado. Se a consulta à FIPE falhar, esse campo aparece sozinho.
- **Comprar um carro:**
  - **Em quanto tempo pensa em comprar?** 6, 12, 18 ou 24 meses.
  - **Qual a parcela ideal para você?** Valor em reais por mês.
  - **Você tem algum recurso para dar de lance?** Sim ou Não. No "Sim", abre o campo "Quanto você tem disponível para o lance?".

**Simulação, etapa 2.** Nome, e-mail, celular, preferência de contato (Ligação ou WhatsApp), melhor horário (Manhã, Tarde ou Noite) e um único aceite da Política de Privacidade.

**Resultado: análise prévia.** Depois do cadastro aparece a análise prévia: crédito desejado, o carro como lance (na troca), prazo do plano e, na compra, quando pretende comprar, a parcela ideal e o recurso para lance. A **parcela inicial aparece sempre borrada**, com um cadeado, para despertar a curiosidade. O botão **"Quero receber minha proposta"** abre o WhatsApp da Vero com a mensagem pronta:

> Olá! Vim pela LP Troca Fácil e quero receber a minha proposta de consórcio. Código da simulação: TF-XXXXXX

O código (`TF-` + 6 letras e números, sem caracteres parecidos como 0/O e 1/I) é criado a cada simulação e enviado ao CRM no campo `codigo_simulacao`. O robô do WhatsApp lê o código na mensagem, busca a simulação no banco e responde na hora com o crédito e a parcela inicial (`analise.parcela_inicial`). Para isso, o CRM precisa receber o lead (`CONFIG.leadEndpoint`). A frase fica em `CONFIG.mensagemProposta`.

**Cálculo da parcela inicial** (`CONFIG.plano`: taxa de administração de 16%, fundo de reserva de 1,98%, prazo de 100 meses e redutor de 50%; vale para a análise prévia, o carrossel e o comparativo):
- **Troca:** (crédito × 1,1798 − valor do carro) ÷ 100 × 0,5. Ex.: carro novo de R$ 150 mil e carro atual de R$ 79.987 na FIPE: (176.970 − 79.987) ÷ 100 × 0,5 = **R$ 485**.
- **Carta nova (compra):** crédito × 1,1798 ÷ 100 × 0,5. Ex.: R$ 100 mil: 117.980 ÷ 100 × 0,5 = **R$ 590**.

**Planos por modelo (carrossel).** Cada cartão mostra o valor do carro na **Tabela FIPE 0 km** (versão de entrada de cada modelo, sem as versões para frotistas e PCD) e a **parcela inicial por mês**. O **crédito** não aparece: é o valor FIPE arredondado para baixo em múltiplos de R$ 5 mil (`CONFIG.carrossel.arredondar`), usado no cálculo da parcela (crédito × 1,1798 ÷ 100 × 0,5) e levado ao simulador em "Simular este carro". Valores de dezembro de 2026:

| Modelo | FIPE 0 km | Crédito (oculto) | Parcela inicial |
|---|---|---|---|
| Tera 1.0 MPI | R$ 105.496 | R$ 105.000 | R$ 619 |
| Polo 1.0 TSI | R$ 107.089 | R$ 105.000 | R$ 619 |
| Virtus 1.0 TSI | R$ 117.936 | R$ 115.000 | R$ 678 |
| Saveiro Trendline 1.6 | R$ 121.046 | R$ 120.000 | R$ 708 |
| T-Cross 200 TSI | R$ 138.566 | R$ 135.000 | R$ 796 |
| Nivus Comfortline 200 TSI | R$ 145.811 | R$ 145.000 | R$ 855 |
| Taos Comfortline 250 TSI | R$ 194.726 | R$ 190.000 | R$ 1.121 |
| Tiguan Allspace R-Line | R$ 291.424 | R$ 290.000 | R$ 1.711 |
| ID.4 Pro (elétrico) | R$ 299.933 | R$ 295.000 | R$ 1.740 |
| Amarok Comfortline V6 | R$ 350.746 | R$ 350.000 | R$ 2.065 |

**Atualização mensal automática.** Quando o visitante chega perto do carrossel, a página consulta a Tabela FIPE de cada modelo (códigos em `data-fipe-marca`, `data-fipe-modelo` e `data-fipe-ano` de cada cartão) e troca o valor, a parcela e o mês da frase "Valores de referência da Tabela FIPE (carro 0 km, mês de ano). Imagens ilustrativas." pela referência mais recente. Se a consulta falhar, ficam os valores gravados no cartão (`data-fipe`). Para desligar, use `CONFIG.carrossel.atualizarFipe: false`. Se a FIPE deixar de listar um modelo 0 km, troque os códigos do cartão.

**Fotos dos carros.** Ficam em `troca-facil/assets/img/carros/`, duas por modelo, com fundo transparente (640 × 272): `modelo-lado.webp` e `modelo-frente.webp`. A foto do topo fica em `troca-facil/assets/img/topo/familia-carro-novo.webp`.

**Tabela FIPE.** A consulta é feita pelo navegador do visitante na API pública `parallelum.com.br/fipe/api/v1/carros` (marcas → modelos → anos → valor). Ela permite até 500 consultas por dia por visitante, e cada simulação usa 4. As respostas ficam guardadas durante a visita, para não repetir consultas.

**Comparativo** (premissas em `CONFIG.plano` e `CONFIG.comparativo`, no fim do `troca-facil/index.html`). Os dois caminhos usam o **mesmo prazo de 100 meses**, para a comparação ser justa:

| Premissa | Financiamento | Consórcio |
|---|---|---|
| Entrada | 20% | R$ 0 |
| Taxa | 1,97% a.m. de juros (média de mercado para veículos, Banco Central, outubro/2026) | 16% de taxa de administração + 1,98% de fundo de reserva, diluídos no prazo |
| Custos extras | IOF de ~3% e R$ 1.200 em tarifas, financiados | sem juros |
| Prazo | 100 meses | 100 meses |
| Parcela inicial | parcela fixa | com redutor de 50% até a contemplação |

Exemplos com os atalhos (o slider calcula qualquer valor de R$ 30 mil a R$ 500 mil, `CONFIG.comparativo.min` e `max`):

| Carro | Financiamento: parcela / valor final | Consórcio: parcela inicial / valor final | Economia |
|---|---|---|---|
| R$ 60 mil | R$ 1.163 / R$ 128.292 | R$ 354 / R$ 70.788 | R$ 57.504 |
| R$ 100 mil | R$ 1.920 / R$ 211.983 | R$ 590 / R$ 117.980 | R$ 94.003 |
| R$ 150 mil | R$ 2.866 / R$ 316.597 | R$ 885 / R$ 176.970 | R$ 139.627 |
| R$ 200 mil | R$ 3.812 / R$ 421.210 | R$ 1.180 / R$ 235.960 | R$ 185.250 |

O CET do financiamento fica em torno de 28% a.a. No consórcio, a taxa aparece como 0,18% a.m. ((16% + 1,98%) ÷ 100 meses) e o CET como 2,2% a.a. (o mesmo custo dividido pelos anos do plano). Abaixo dos cartões fica uma frase única: "Simulação meramente ilustrativa, para comparar os dois caminhos no mesmo prazo, com taxas e juros pela média de mercado."

**Envio para o CRM.** POST JSON para `CONFIG.leadEndpoint`, com `tipo` "troca_facil", `codigo_simulacao`, `mensagem_whatsapp`, `objetivo` ("Troca do carro" ou "Compra de carro"), `valor_novo_veiculo`, `veiculo_atual` (na troca: marca, modelo, ano, combustível, código FIPE, valor FIPE, mês de referência e quitado, ou o valor informado pelo cliente), `compra` (na compra: `comprar_em_meses`, `parcela_ideal`, `recurso_lance`, `valor_recurso_lance`), `analise` (`credito`, `taxa_adm`, `fundo_reserva`, `valor_total_plano`, `abatimento_carro`, `saldo`, `prazo_meses`, `parcela_cheia`, `redutor`, `parcela_inicial`), `nome`, `email`, `celular`, `preferencia_contato`, `melhor_horario`, `aceite_privacidade`, `origem` ("LP Troca Fácil"), `pagina`, `data` e `utm` (inclui `fbclid` dos anúncios do Instagram).

**Eventos (dataLayer).** `troca_iniciada`, `fipe_consultada`, `fipe_erro`, `troca_etapa1`, `lead_troca` (conversão), `proposta_whatsapp` (clique em "Quero receber minha proposta"), `plano_simular` (clique em "Simular este carro", com o modelo e o crédito), `comparativo_valor` e `whatsapp_clique`. O lead também dispara `fbq('track', 'Lead')` com o valor do novo veículo, para otimizar as campanhas do Meta. Cole o Meta Pixel no `<head>` da página.

**Campanhas no Instagram.** Use links com UTM, por exemplo `https://lp.veroconsorciosbr.com.br/troca-facil/?utm_source=instagram&utm_medium=paid&utm_campaign=troca-facil`. No celular há uma barra fixa "Simular troca" ao rolar.

**O que falta na LP Troca Fácil**
- [x] Envio dos leads ao CRM (gerador): o robô do WhatsApp encontra a simulação pelo código
- [ ] Robô do WhatsApp: reconhecer a frase com "LP Troca Fácil" e o código `TF-XXXXXX` e responder com a proposta
- [ ] Meta Pixel e Google Tag Manager no `<head>`
- [ ] Imagem de compartilhamento (`og:image`) para quando o link for enviado no WhatsApp ou no Direct
- [ ] Confirmar a taxa de administração (16%), o fundo de reserva (1,98%), o prazo (100 meses) e o redutor (50%) com a administradora parceira
- [ ] Confirmar a autorização de uso das fotos dos carros e da foto do topo: vieram do site do Consórcio Volkswagen (Volkswagen/Embracon). Se a Vero não tiver essa autorização, troque pelos arquivos do kit da administradora ou por fotos próprias, com os mesmos nomes
- [ ] Uma vez por mês, conferir se o carrossel mostra o mês de referência novo da FIPE (a atualização é automática; se não mudar, atualize os `data-fipe` dos cartões)

## LP Venda de Carta

Página separada (`venda-carta-contemplada/index.html`) para quem quer **vender a carta de consórcio** para a Vero: o foco é a carta contemplada, e a página também recebe cartas em andamento e canceladas. Segue o modelo LiquidGlass da LP principal (`index.html`): o mesmo CSS, o mesmo cabeçalho, as mesmas fontes (Famels/Manrope e Poppins) e o modo claro/escuro, sem cores, fontes, vídeos ou redes sociais da LP de referência. Publicada como `dist/venda-carta.html` em `https://lp.veroconsorciosbr.com.br/venda-carta.html`; o título da aba é "Venda de Carta | Vero Consórcios".

**Base visual.** O `<style>` da página começa com uma cópia do CSS da LP principal (tokens, LiquidGlass, cabeçalho, botões, rodapé e modo claro) e depois traz só os componentes da venda de carta. Ao mudar o visual da LP principal, repita a mudança nesta página para as duas continuarem iguais.

| # | Seção | Conteúdo |
|---|-------|----------|
| 0 | **Cabeçalho** | O mesmo da LP principal: pílula de vidro com o logo (leva à LP principal), Como funciona, Cartas que compramos, Dúvidas, Ecossistema (Vero Planejamento), Blog, o seletor de modo claro/escuro e "Vender minha carta", que leva ao formulário. No celular, o menu abre no botão ☰. |
| 1 | **Topo + formulário** | Título focado na carta contemplada e o formulário em 2 etapas. Logo abaixo, o bloco "Não tem o extrato em mãos agora?", que explica como pedir o extrato e oferece o botão "Falar com um especialista no WhatsApp" (link exato da especificação). |
| 2 | **Como funciona** | Três etapas: envio dos dados e do extrato, triagem da carta e retorno da análise (se a Vero compra ou não). |
| 3 | **Quais Consórcios Compramos** | Carta contemplada (foco principal, na largura toda), em andamento e cancelada, com o texto da especificação. O botão de cada tipo já marca a situação no formulário. |
| 4 | **Perguntas Frequentes** | Nove perguntas em acordeão acessível (teclado e leitor de tela). O `<head>` traz o mesmo conteúdo em JSON-LD (`FAQPage`). |
| 5 | **Chamada final e rodapé** | "A sua carta pode valer mais do que você imagina" e o rodapé com atendimento e os ícones das redes sociais (Instagram, Facebook, LinkedIn e YouTube). A antiga seção com os celulares das redes saiu da página. |

**Formulário em 2 etapas** (um único envio no fim, com o extrato):
- **Etapa 1 · a carta:** situação (Contemplada, Em andamento ou Cancelada, nos botões da LP principal), origem (carta própria ou intermediação), quanto deseja receber (R$), o extrato (**obrigatório**: PDF ou foto até 3 MB) e observações. Não há escolha de administradora: o time identifica a administradora pelo extrato. Sem o extrato, a Etapa 1 não avança e o campo mostra "Anexe o extrato atualizado da carta.".
- **Etapa 2 · contato:** nome, e-mail, celular, preferência de contato, melhor horário e o aceite da Política de Privacidade (o envio registra a versão do termo, a data e a hora).
- Ao voltar da Etapa 2 para a 1, as respostas e o arquivo continuam lá. Sem o aceite, o envio não sai.

**Leitura do extrato.** O PDF é lido no próprio navegador pelo PDF.js 5.6.205 (pasta `assets/pdfjs/` ou, se ela não for publicada, o CDN jsDelivr), com as regras de leitura da LP de referência: grupo, cota, bem, crédito, parcela, saldo devedor, data da contemplação e outros campos. Para o cliente, o retorno é simples: "Extrato lido com sucesso", a frase "Deu tudo certo na leitura do seu extrato." e uma caixa só com o **grupo** e a **cota**; logo abaixo vem o campo de observações. Os demais campos lidos não aparecem na página e seguem para o CRM com o arquivo. Foto, PDF com senha ou PDF sem grupo e cota identificados aparecem como "Extrato recebido" e seguem anexados para a triagem. Na carta própria, o nome e o telefone do titular já preenchem a Etapa 2. Foto acima de 3 MB é reduzida no navegador; PDF acima de 3 MB, arquivo vazio ou de outro tipo (conferido pelo conteúdo, não pelo nome) é recusado com a explicação.

**Para onde vai.** Direto para o CRM, em Contemplada › Compras (`/api/publico/compra-contemplada`). A carta entra como "Aguardando aprovação", com um código `CP-000000`, e o CRM manda aos aprovadores o e-mail com os dados, o extrato anexado e os botões **Aprovar** e **Recusar**. Aprovada, a compra vai para "Em análise"; recusada, fica registrada com o motivo. O link vale 15 dias, e um segundo clique só mostra a decisão já tomada. O cliente vê o código do envio e como será o retorno. Se o envio falhar, a página explica o motivo e oferece o WhatsApp com o resumo da carta (sem dados pessoais).

**Confirmação e aviso (CRM no ramo `claude/magical-knuth-g409xu`, ainda não publicado).** Quem informa o e-mail recebe "Recebemos a sua carta", com o logo da Vero, o código, a situação, a origem, o valor pedido, se o extrato veio, os próximos passos, o e-mail de contato da Vero, "Acompanhe a Vero nas redes sociais" (Instagram, Facebook, LinkedIn e YouTube) e o site. O e-mail sai do endereço `noreply@veroconsorciosbr.com.br` (Resend), e uma resposta do cliente vai para `admin@veroconsorciosbr.com.br`. A página só diz "Enviamos a confirmação com o código para …" quando o CRM confirma o envio (`confirmacao_email: true`), então funciona igual com o CRM antigo. No máximo 3 confirmações por endereço em 24 horas. Cada carta também gera uma mensagem no grupo de WhatsApp escolhido (ex.: "VERO Notificações"), enviada pelo WhatsApp Lite do próprio CRM, sem telefone nem e-mail do vendedor e com o link para aprovar. Se o envio falhar, o CRM tenta de novo até 3 vezes em 6 horas, registra cada tentativa em Integrações › Avisos por WhatsApp e avisa os administradores no sino. O histórico da compra mostra "Confirmação ao vendedor" e "Aviso no WhatsApp". Não depende de endereço externo.

**No CRM (uma vez):**
- `LP_ALLOWED_ORIGINS` com `https://lp.veroconsorciosbr.com.br` (sem isso a página não consegue enviar).
- Configurações › aprovadores: `admin@veroconsorciosbr.com.br` (sem a lista, o e-mail vai para os administradores).
- E-mail do CRM pelo Resend (Integrações › E-mail): servidor `smtp.resend.com`, porta 465 (SSL/TLS), usuário `resend`, senha = a chave da API do Resend, remetente `noreply@veroconsorciosbr.com.br` e "Respostas vão para" `admin@veroconsorciosbr.com.br`. Depois, "Enviar e-mail de teste para mim". Sem isso, o e-mail de aprovação e a confirmação ao vendedor não saem.
- Aviso no grupo (depois de publicar o ramo do CRM): Contemplada › Parceiros › Configuração do módulo › **Aviso das cartas da LP no WhatsApp**. Escolha o número do WhatsApp Lite que participa do grupo, cole o link de convite do grupo, clique em **Reconhecer**, depois em **Enviar mensagem de teste** e em **Salvar configuração**.

**Configurações da página** (objeto `CONFIG`, no início do `<script>`): `whatsapp`, `crm` (no arquivo do `dist/` vale o endereço do bloco `vero-lp`), `termoVersao` (mude junto com o texto da Política de Privacidade), `extratoMaxBytes`, `pdfjs`, `tempoMinimo` e `textoSemExtrato`.

**Eventos** (`window.dataLayer`, sem dados pessoais, todos com `origem_lp`):

| Evento | Quando |
|--------|--------|
| `venda_carta_iniciada` | primeira interação com o formulário |
| `extrato_anexado` | arquivo aceito, com `tipo` (pdf ou imagem), `leitura` (ok, parcial, senha, sem_leitura) e `paginas` |
| `extrato_erro` | arquivo recusado, com o `motivo` (formato, tamanho, vazio, leitura) |
| `extrato_removido` | arquivo removido |
| `venda_carta_etapa1` | Etapa 1 concluída |
| `lead_venda_carta` | carta enviada (use como conversão); dispara também `generate_lead` e `Lead` quando `gtag` e `fbq` existirem |
| `venda_carta_erro` | falha no envio, com o `status` (429, 400, rede, tempo) |
| `whatsapp_sem_extrato` | clique no WhatsApp do bloco "Não tem o extrato", com a `posicao` e a `pagina` |
| `whatsapp_clique` | outros botões de WhatsApp, com a `origem` |
| `faq_item_expand` | pergunta aberta, com `question_id` e `question` |
| `social_click` | clique numa rede do rodapé, com `network` (instagram, facebook, linkedin, youtube) e `posicao` (`rodape`) |
| `tema_alterado` | troca do modo claro/escuro, com o `tema` |
| `ecossistema_clique` | clique na Vero Planejamento, no menu Ecossistema |
| `blog_clique` | clique no Blog do menu |

**Segurança.**
- **Na página:** confere o tipo do arquivo pelos primeiros bytes e o tamanho; campo invisível contra robôs e tempo mínimo de preenchimento; envio em JSON com verificação de origem (CORS); tempo máximo de 60 s; eventos sem dados pessoais.
- **No CRM (já existe):** valida os campos de novo, confere tipo e conteúdo do arquivo (até 3 MB), aceita só os sites da lista, limita 6 envios a cada 10 minutos por IP e o corpo a 4,4 MB, e a compra só passa de "Aguardando aprovação" para "Em análise" ou "Recusada". Os links de aprovação são aleatórios, guardados só como hash (SHA-256), valem 15 dias e não repetem a decisão.
- **Na hospedagem:** `venda-carta-contemplada/.htaccess`, publicado na raiz do `lp.` junto com a `venda-carta.html` (só HTTPS e cabeçalhos de segurança na `venda-carta.html`, sem listagem de pasta e o tipo certo para o leitor de PDF). O redirecionamento e os cabeçalhos valem só para essa página: as outras LPs da pasta continuam como estão. Se a raiz já tiver um `.htaccess`, acrescente o conteúdo no fim.
- **Testes:** enviar pelo arquivo do `dist/` cria uma compra de verdade no CRM. Use dados de teste e recuse ou apague a compra depois.

**O que falta na LP de venda de carta**
- [ ] `LP_ALLOWED_ORIGINS`, aprovadores e SMTP no CRM (acima)
- [x] E-mail de confirmação para o vendedor (CRM, ramo `claude/magical-knuth-g409xu`)
- [x] Aviso no WhatsApp a cada carta, com novas tentativas e registro das falhas (CRM, mesmo ramo; pelo WhatsApp Lite, sem depender de endereço externo)
- [ ] Publicar o ramo do CRM (juntar ao ramo principal) e configurar o aviso no grupo (acima)
- [ ] Firewall/CDN com bloqueio de robôs na frente do domínio (ex.: Cloudflare), antivírus/quarentena dos extratos e fila com novas tentativas no e-mail de aprovação (hoje a falha fica registrada na compra e aparece no sino do CRM)
- [ ] Meta Pixel e Google Tag Manager no `<head>`; imagem de compartilhamento (`og:image`)
- [ ] Endereço: a tarefa cita `lp.veroconsorcios.com.br/venda-carta.html`; o domínio configurado (CRM, `LP_ALLOWED_ORIGINS` e links) é `lp.veroconsorciosbr.com.br`. Confirme qual vale antes de publicar
- [ ] Texto da Política de Privacidade revisado pelo jurídico (versão 1.0)

## Observações
- **Resultado só depois do cadastro.** O simulador mostra a estimativa apenas após o cadastro, para que o cliente deixe os dados antes de ver o valor.
- **BACEN e ABAC.** Quem é regulado pelo Banco Central é a administradora de consórcio, e a ABAC é a associação do setor. Por isso os textos usam "consórcio regulamentado".
- **Aceite de notificações.** Está como obrigatório, conforme o briefing, e foi redigido como consentimento para receber o resultado da simulação. Valide com o jurídico (LGPD).
- **Tela do Dashplan.** O print enviado tinha "PLANEJAMENTTO" no logotipo; a imagem usada na LP recebeu o logotipo oficial por cima, com a grafia certa. Vale corrigir também no próprio Dashplan.
- **Selo CFP®.** A jornada fala em "boas práticas internacionais de planejamento financeiro" e não usa a marca CFP®, que só pode ser usada por profissionais certificados pela Planejar.
- **Depoimentos de exemplo.** Os três depoimentos (nomes, textos e valores) são ilustrativos, para mostrar o formato. Publicar depoimento fictício como se fosse real pode ser considerado propaganda enganosa (Código de Defesa do Consumidor e CONAR). Por isso, troque pelos relatos reais, com autorização do cliente, antes de colocar a página no ar. Pelo mesmo motivo, os avatares usam iniciais, e não fotos de pessoas.
- **Botão flutuante de WhatsApp.** Usa o Marinho da marca com ícone em Névoa, e não o verde do WhatsApp, para respeitar a paleta e ficar visível tanto nos blocos claros quanto nos escuros.
