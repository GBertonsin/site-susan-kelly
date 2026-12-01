# Escola de Artes Susan Kelly — Site institucional e agendamento

Projeto de extensão da disciplina **Qualidade de Software Aplicada**
(UniEVANGÉLICA), desenvolvido para a Escola de Artes Susan Kelly: um novo
site institucional, com um sistema de agendamento de aulas mais confiável
do que o processo manual atual (WhatsApp + Google Drive).

## Equipe

- Gabriel Bertonsin Silva Brito

## O que este projeto entrega

- Site institucional estático (HTML/CSS/JS), com as seções Início, Sobre,
  Portfólio da Susan, Cursos, Galeria dos alunos, Agendamento e Contato.
- Agendamento de aulas via **Agenda de Compromissos do Google Calendar**,
  embutida na página (hoje aponta para a agenda de testes do desenvolvedor; a troca pela agenda real da Susan é a etapa da publicação final, feita por ela ou com ela presente, seguida de uma rodada de teste).
- Botão de confirmação via WhatsApp (`wa.me`) como reforço opcional.
- Publicação na Hostinger por envio manual dos arquivos (ver "Publicação"); o deploy automático por Git não foi configurado.

O detalhamento completo de requisitos, escopo do MVP, arquitetura e
planejamento das sprints está no relatório técnico do projeto (entregue
separadamente à disciplina).

## Estrutura do repositório

```
.
├── index.html          # página única do site (todas as seções)
├── css/
│   └── style.css       # estilos do site
├── js/
│   └── main.js         # script do site (por enquanto, mínimo)
├── favicon.svg         # ícone do site (símbolo da marca)
├── tests/
│   ├── t04_chromium.py        # teste T04 parcial: navegação, imagens e contraste
│   ├── t05_responsividade.py  # teste T05 (360 a 1920 px)
│   ├── t06_privacidade.py     # teste T06: dados pessoais no código
│   └── checklist_manutenibilidade.py  # checklist C1, C2 e C4
├── docs/
│   └── registro-rodadas-t02-t03.md    # modelo de registro por rodada (T02/T03)
├── assets/
│   ├── img/            # imagens do portfólio e da galeria de alunos
│   └── logo/           # logotipos da marca em SVG
└── README.md
```

## Identidade visual

Segue o livro de identidade visual entregue pela proprietária (designer
Rafael Marques). O marfim ocupa cerca de 60% da página; as demais cores são
acentos.

- **Cores:** `#F4EFE6` (tela, marfim — fundo), `#C17B5C` (escultura, terracota),
  `#9B7653` (tradição, ocre), `#6B7C5E` (natureza, verde sálvia), `#3D4F5C`
  (pigmento, azul slate — títulos, botões e seções escuras) e `#3A3A3A`
  (traço, grafite — texto corrido). Terracota, ocre e verde não têm contraste
  suficiente para texto corrido sobre o marfim (de 2,9:1 a 3,9:1), por isso só
  são usados em texto grande e detalhes.
- **Tipografia:** as fontes da marca (Arpona, Redonda e Bickham Script) são do
  Adobe Fonts e exigem assinatura. O site usa equivalentes gratuitas do Google
  Fonts, para manter o custo zero: [Fraunces](https://fonts.google.com/specimen/Fraunces)
  nos títulos, [Figtree](https://fonts.google.com/specimen/Figtree) no texto
  corrido e [Pinyon Script](https://fonts.google.com/specimen/Pinyon+Script)
  nos destaques. Para usar as originais, troque as três variáveis `--font-*`
  em `css/style.css` e o link de fontes no `index.html`.
- **Logo:** arquivos SVG em `assets/logo/` (horizontal e símbolo, em versão
  escura e branca). Não altere as proporções nem as cores do logo.

## Como visualizar localmente

Não há build nem dependências. Basta abrir `index.html` num navegador, ou
servir a pasta com qualquer servidor estático, por exemplo:

```bash
python3 -m http.server 8000
```

e acessar `http://localhost:8000`.

## Como executar o teste de responsividade (T05)

Requer Python 3 e o Playwright (`pip install playwright` e `playwright install chromium`).
Na raiz do repositório, rode:

```bash
python3 tests/t05_responsividade.py
```

O script abre o `index.html` em 8 larguras (360 a 1920 px), verifica rolagem
horizontal, elementos fora da janela, sobreposição do menu, alvos de toque
menores que 44 px e texto menor que 14 px, e salva uma captura de tela de cada
largura em `tests/saida/` (pasta ignorada pelo Git). O código de saída é 0 quando
todas as larguras passam.

## Como executar o teste de navegação e contraste (T04, parte do Chromium)

Mesmos requisitos do T05. Na raiz do repositório, rode:

```bash
python3 tests/t04_chromium.py
```

O script confere se os links de navegação levam à seção certa (desktop e
mobile), se toda imagem tem texto alternativo e carrega, se o contraste do
texto atinge 4,5:1 (3:1 para texto grande) e se não há erros no console.
Cobre apenas o Chromium: Safari, Edge e aparelhos reais são testados à mão na
Sprint 04.

## Critérios de aceite das páginas institucionais

Referência para a revisão da Sprint 02. Cada página (seção) só é considerada
concluída quando atende aos critérios abaixo. *Status: critérios propostos em
11/10/2026, a confirmar com a proprietária.*

| Página / seção | Critério de aceite (verificável) |
| --- | --- |
| Início | Título principal e botão "Ver horários e agendar" visíveis; o botão leva à seção `#agendamento`; os 5 links da navegação rolam até a seção correta. |
| Sobre | Texto institucional confirmado pela Susan; foto real dela no lugar do placeholder; público-alvo confirmado; nenhum texto "(a inserir)" visível. |
| Portfólio | Os quadros substituídos por fotos reais das obras da Susan, cada uma com texto alternativo; nenhum placeholder "obra 0X" visível. |
| Cursos | Nome, descrição e nível/faixa etária de cada curso confirmados pela Susan; nenhum curso de exemplo restante. |
| Galeria | Apenas trabalhos reais de alunos com autorização de uso de imagem confirmada por escrito; nenhum placeholder "trabalho" visível. |
| Todas | Sem sobreposição de elementos nem rolagem horizontal entre 360 px e 1920 px de largura; nenhum link quebrado; nenhum `TODO` no código publicado fora dos registrados nas Pendências. |

## Pendências conhecidas (marcadas como `TODO` no código)

Todos os 5 comentários `TODO` de `index.html` estão registrados abaixo e
vinculados ao card correspondente do quadro Kanban (Trello). Para conferir,
rode `grep -n TODO index.html` e compare com a tabela: o resultado deve ser
exatamente os 5 itens listados.

| # | Onde (seção) | Pendência | Card no Trello |
| --- | --- | --- | --- |
| 1 | Sobre | Confirmar com a Susan a foto de retrato (inserida) e revisar com ela os textos propostos pela equipe. | Validar conteúdo (textos e imagens) com a Susan |
| 2 | Portfólio | Confirmar com a Susan quais obras entram no portfólio e a ordem final (8 fotos inseridas). | Validar conteúdo (textos e imagens) com a Susan |
| 3 | Cursos | Confirmar nomes, descrições e faixas etárias reais dos cursos. | Validar conteúdo (textos e imagens) com a Susan |
| 4 | Galeria | Confirmar por escrito a autorização de uso de imagem dos trabalhos exibidos (inclusive de menores de idade) e trocar pelos trabalhos finais escolhidos pela Susan. | Validar conteúdo (textos e imagens) com a Susan |
| 5 | Agendamento | O `<iframe>` da Agenda de Compromissos do Google Calendar já está embutido, mas aponta para a agenda de testes do desenvolvedor. Trocar pelo endereço da agenda real da Susan depois dos testes T02 e T03. | Implementar Agenda de Compromissos do Google Calendar |

Ao resolver uma pendência, remova o comentário `TODO` correspondente e a linha
da tabela no mesmo commit.

## Como executar a revisão de privacidade (T06) e o checklist de manutenibilidade

```
python3 tests/t06_privacidade.py
python3 tests/checklist_manutenibilidade.py
```

O primeiro confere que o código não grava nem envia dados do visitante e lista
os recursos externos carregados. O segundo verifica os itens C1, C2 e C4; o C3
é lido manualmente e o C5 exige um voluntário que não participou do projeto.
Os testes T02 e T03 usam o modelo `docs/registro-rodadas-t02-t03.md`.

## Como alterar o conteúdo

Todo o conteúdo está em `index.html`; a aparência está em `css/style.css`.

- **Textos:** abra `index.html` e localize a seção pelo `id` (`#sobre`,
  `#portfolio`, `#cursos`, `#galeria`, `#agendamento`, `#contato`). Edite o
  texto entre as tags e salve.
- **Imagens:** coloque o arquivo em `assets/img/` (nomes em minúsculas, com
  hífen, ex.: `obra-09.jpg`). Para trocar uma imagem existente, mantenha o
  nome do arquivo ou altere o `src` do `<img>` correspondente em `index.html`
  (portfólio: `.portfolio-tira`; galeria: `.galeria-grid`; foto da Susan:
  `.sobre-retrato`). Para acrescentar uma, copie um bloco
  `<figure><img src="assets/img/obra-09.jpg" alt="descrição da imagem"
  width="..." height="..." loading="lazy"></figure>` dentro da mesma seção.
  Todo `<img>` deve ter o atributo `alt` (o teste T04 verifica isso). Antes de
  publicar fotos de alunos, confirme por escrito a autorização de uso de
  imagem.
- **Cores e fontes:** estão como variáveis no início de `css/style.css`
  (`:root`: `--tela`, `--pigmento`, `--traco` etc.). Alterar o valor da variável
  muda o site inteiro.
- **Número de WhatsApp:** aparece no botão "Confirmar pelo WhatsApp" e no
  rodapé. Para trocá-lo, substitua `5562999432215` nos dois links
  `https://wa.me/...` pelo novo número no formato `55DDDNUMERO` (somente
  dígitos, sem espaços, `+` ou parênteses) e ajuste o texto exibido no rodapé.
- **Agenda de agendamento:** no Google Calendar, abra a agenda de
  compromissos, clique em Compartilhar, depois em Incorporar, e copie o
  endereço do `src` do código `<iframe ...>`. Em `index.html`, cole-o no
  atributo `src` do `<iframe>` que já está dentro de
  `<div class="agenda-embed">` e apague o comentário `TODO` dessa seção. O
  estilo do iframe já está no CSS; não use `style` inline.
- **Publicar:** salve, faça o commit e o push na branch `main` e envie os
  arquivos à Hostinger (ver "Publicação").

## Publicação (deploy)

O site é publicado por envio manual dos arquivos, e o deploy automático por
Git não foi configurado. Para publicar uma alteração:

1. Na raiz do repositório, gere o pacote com os arquivos do site:
   `git archive --format=zip -o site.zip HEAD index.html favicon.svg css js assets`
2. No hPanel da Hostinger, abra o site, vá em Arquivos → Gerenciador de
   Arquivos → `public_html`, apague o conteúdo anterior e envie o conteúdo
   do zip (o `index.html` deve ficar direto em `public_html`).
3. Abra o endereço do site e confira a página.

Se o plano da Hostinger oferecer a integração Git (Avançado → Git), é
possível conectá-la a este repositório e à branch `main` para publicar a
cada push.

## Licença

Projeto acadêmico/extensionista. Conteúdo e imagens da Escola de Artes
Susan Kelly pertencem à instituição.
