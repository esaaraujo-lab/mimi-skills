---
name: video-remotion
display_name: Remotion MiMi
description: Vídeo programático com Remotion para reels da MAISON de MiMi — criar e renderizar reels 9:16 a partir da foto real do produto e dos dados do catálogo, com legendas animadas, templates por perfume e movimento dentro da Regra 4 (sem balanço/tremor). Use quando o Elton pedir um reel gerado por código, um template de reel reutilizável por perfume, legendas animadas ou renderização programática de vídeo. Não gera foto de perfume (Python-first continua valendo para imagem) e não substitui as rotas ffmpeg/stop-motion já existentes — complementa-as.
---

# Vídeo Remotion — MAISON de MiMi

> **Leia primeiro:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` (regras 0–12) e `~/workspace/qc/REGRAS.md` (QC 0–4). Em conflito, valem as regras da marca.
> **Fonte:** 14 skills oficiais Remotion v4.0.549, auditadas e liberadas em 09/12/2026, consolidadas aqui numa só skill. Não executar scripts das fontes — só o texto foi adaptado.

## 1. O que é (e quando usar)

Remotion é vídeo escrito em React: a composição é código, o render é MP4. Serve para **reels programáticos e repetíveis** — o mesmo template, um perfume diferente por vez, via props.

**Use quando:** o Elton pedir um reel gerado por código; um template reutilizável por perfume (capa → notas → causa → CTA); legendas animadas palavra por palavra; render em lote de vários perfumes; ainda (still) de capa a partir do vídeo.

**Não use quando:** o formato já tem rota própria e mais simples — stop motion (`stop-motion`), reels com transições ffmpeg (`reels-transicoes`), reels narrados (`reels-narrados`), cortes de vídeo longo (`reels-cortes-legendas`). Remotion é a rota de **template programático**, não de montagem de clipes.

## 2. Regras da marca aplicadas ao Remotion (inegociáveis)

- **Regra 0 — foto real como base:** a imagem hero do reel é SEMPRE a foto real do produto anexada. No Remotion ela entra como asset em `public/` e é referenciada com `staticFile()` + `<CanvasImage>`. Nunca gerar frasco por IA, nunca inventar frasco, nunca alterar rótulo/cor/formato. Sem foto modelo, parar e avisar.
- **Regra 2 — nunca colagem:** a foto NÃO é colada menor sobre um fundo. Ou a foto preenche o quadro em full-bleed 9:16 (crop de cobertura), ou o fundo é estendido a partir da própria foto (mesma técnica do `estender_fundo` do stop motion). Fundo desfocado da própria foto também é colagem e reprova.
- **Regra 4 — movimento (dinâmico sim, balançando não):** todo movimento é deliberado, contínuo, numa direção só, definido no roteiro. Limites: deriva total ≤ 32 px OU zoom ≤ 5% no filme todo; nunca zoom-out; nunca vai-e-vem lateral; nunca tremor/jitter; nunca pulo de enquadramento no corte; o movimento não reinicia na troca de cena. **Velocidade padrão dos vídeos: 0.75x** (decisão do Elton, 03/12/2026) — a velocidade só define quanto tempo cada cena fica na tela. Em Remotion isso significa: `interpolate()` monotônico com `extrapolateLeft/Right: "clamp"`, sem `yoyo`, sem `repeat: -1` em movimento de câmera.
- **Legendas:** seguir `legendas-instagram` — corpo mínimo 40 px a 720x1280, bold, texto nunca nu sobre a foto (bloco amarelo #FFF3C6, contorno ou faixa), máx. 2 linhas por legenda, zona do meio só do produto. Texto é composto no vídeo (não na imagem gerada).
- **Dados do perfume:** só do catálogo real — `~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json` (nome, preço, ml, notas, estoque). **Perfume sem estoque vai SEM PREÇO em lugar nenhum** (nem no vídeo, nem na legenda, nem na narração); no lugar do preço, CTA "chama no DM ou no WhatsApp (11) 95854-6078". Nunca inventar preço, ml, notas ou estoque. Nunca nome de marca designer em post de Brand Collection. Nunca "comenta X que eu te mando".
- **Voz:** a narração/legenda é da Fabiana, a Moça dos Perfumes, em primeira pessoa. Tom: luxuoso e misterioso para árabes noturnos; leve e acessível para diurnos/cremes.
- **Cores:** base azul forte escuro #1A2E5A, sistema 60-30-10 (`sistema-cores-60-30-10`); bege só como secundária (30%) e no padrão J'adore explícito. Cada peça precisa de padrão visual novo — conferir `postados` (POSTADOS.json) antes de criar, nada se repete.
- **Metadados (Regra 3):** o MP4 renderizado não carrega EXIF de foto; os metadados MiMi valem para as imagens (capa/still) extraídas do vídeo — aplicar `qc_check.py --fix` nelas antes de entregar. Nunca deixar metadado de IA.
- **QC:** toda peça passa pelo QC (`qc`) antes de ir ao Elton. Rascunho espera aprovação dele — nenhuma skill publica sozinha.

## 3. Formato MiMi (padrão de toda composição)

| Item | Valor |
|---|---|
| Dimensões | 720x1280 (preview) / 1080x1920 (final) |
| Proporção | 9:16 |
| FPS | 30 |
| Duração | 15–30 s (reel curto); cada cena 2–4 s a 0.75x |
| Fonte | Poppins Bold para legenda (ver `legendas-instagram`); serifada para nome do perfume no padrão J'adore |
| Áudio | narração da Fabiana ou trilha; volume com fade |

## 4. Criar o projeto (uma vez)

```bash
npx create-video@latest --yes --blank --no-tailwind mimi-reels
cd mimi-reels
```

- Inspecionar a pasta antes de scaffoldar; não apagar `.env` nem `.git`.
- Abrir o Remotion Studio (`npx remotion studio`) assim que o projeto rodar e mantê-lo aberto enquanto trabalha, para o Elton ver e guiar.
- Não preservar edições do usuário por cima: se detectar mudança feita fora da conversa, não sobrescrever sem confirmar.

## 5. Escrever a composição (regras do markup)

- Animar SÓ com `useCurrentFrame()` + `interpolate()` (+ `Easing.bezier()` / `Easing.spring()`). **CSS `transition`/`animation` e classes de animação do Tailwind NÃO renderizam** — refatorar para `interpolate()`.
- Manter `useCurrentFrame()` no menor componente que precisa dele; extrair títulos/overlays em componentes próprios.
- Pegar `fps` de `useVideoConfig()` em todo cálculo segundos→frames (ex.: `trimBefore={4 * fps}`).
- Manter o `interpolate()` inline na prop `style`; preferir as propriedades `scale`, `translate`, `rotate` a strings de `transform`. Para `scale`, usar `output: 'perceptual-scale'`.
- Assets em `public/`, referenciados com `staticFile()`. Imagem: `<CanvasImage>`; vídeo/áudio: `<Video>`/`<Audio>` de `@remotion/media`; GIF/APNG/WebP animado: `<AnimatedImage>`.
- Instalar pacotes com `npx remotion add @remotion/media` (vale para `@remotion/*`, `mediabunny`, `zod`).
- Multi-cena: cada cena é um `<Sequence>` com seu `from`/`durationInFrames`; a foto base é UMA só e a janela do crop deriva monotonicamente — nunca reiniciar o movimento no corte.
- Legendas animadas: tipo `Caption` (`{ text, startMs, endMs, timestampMs, confidence }`, de `@remotion/captions`); gerar por transcrição, importar de `.srt` ou escrever o JSON à mão para narração curta.
- Texto em árabe (perfumes árabes): direção base RTL, animar por palavra, nunca quebrar letras ligadas.
- Fontes: Google Fonts é o caminho recomendado; fontes locais conforme a doc.
- Deixar o markup editável no Studio por padrão: usar `Interactive.*` com nome descritivo, estilos inline, texto inline (não em variáveis fora do JSX).

```tsx
import { useCurrentFrame, useVideoConfig, Easing, interpolate, Interactive } from "remotion";

// Deriva lenta e contínua da foto, numa direção só (Regra 4): 0 → 32 px no filme todo
export const HeroDrift = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <Interactive.Div
      name="Foto hero"
      style={{
        translate: interpolate(frame, [0, durationInFrames], ["0px 0px", "0px -32px"], {
          extrapolateLeft: "clamp", extrapolateRight: "clamp",
          easing: Easing.bezier(0.16, 1, 0.3, 1),
        }),
      }}
    >
      {/* <CanvasImage src={staticFile("foto-real.jpg")} ... /> */}
    </Interactive.Div>
  );
};
```

## 6. Template por perfume (parametrizado)

Uma composição, um perfume por render — via props, nunca hardcodando o perfume no código:

```tsx
// RemotionRoot.tsx
<Composition
  id="ReelPerfume"
  component={ReelPerfume}
  durationInFrames={30 * 24}
  fps={30}
  width={720}
  height={1280}
  defaultProps={{ nome: "", preco: null, ml: "", notas: [], emEstoque: false }}
/>
```

- Props vêm de um JSON gerado a partir do `CATALOGO.json` (nome, preço, ml, notas, estoque). `preco: null` quando sem estoque → o template omite o preço e mostra o CTA de DM/WhatsApp.
- Estrutura de cenas sugerida (espinha de vendas): gancho (frase da Fabiana) → foto hero com deriva → notas (topo/coração/fundo) → o que ele causa → CTA + 4 links (a legenda do post leva os 4 links; no vídeo, CTA curto).
- Conferir `postados` antes de criar: gancho, cores e CTA novos para este perfume.

## 7. Renderizar

```bash
npx remotion compositions            # listar IDs
npx remotion render ReelPerfume out/reel.mp4 --props=./props.json
npx remotion still ReelPerfume out/capa.png   # still da capa
```

- Usar o navegador embutido do Remotion para renderizar; não trocar `--browser-executable` sem pedido expresso.
- Só renderizar quando o Elton pedir explicitamente ("renderiza", "exporta", "me dá o MP4"). O preview no Studio já basta para revisar.
- Licença: passar `--license-key=free-license` (licença gratuita) ou a chave própria do projeto; **nunca colar chave de licença no repo nem no chat**. Render de teste: `--is-production=false` (não é faturado). Telemetria do Remotion pode ser desativada (ver doc de telemetry) — desativar nos renders da MiMi.
- Exportar frames: `npx remotion render ReelPerfume out/frames --frames=0,30,90 --image-format=png`.
- Timeline editável para DaVinci/Premiere (só se pedido): exportar OpenTimelineIO.

## 8. Elementos prontos e mapas

- **Elements** (`npx remotion elements use`): componentes reutilizáveis (títulos, fundos, gráficos, estilos de legenda) de bibliotecas de Elements — só instalar a partir de URL de página/biblioteca indicada; conferir o visual contra o padrão MiMi antes de usar.
- **Mapas:** fora do escopo MiMi (loja não usa mapa em reel). Se um dia pedir, a fonte tem Static map, Mapbox, MapLibre, MapTiler e CesiumJS.
- **Multimídia (Mediabunny):** obter duração/dimensões de áudio e vídeo no navegador antes de compor; aparar/cortar com ffmpeg quando for mais simples (rotas MiMi existentes).
- **SaaS/Player:** fora do escopo — a MiMi não publica app Remotion; `<Player>` só se o Elton pedir preview embutido na loja.

## 9. Checklist antes de entregar

1. Foto real do produto como base, full-bleed, sem colagem.
2. Movimento dentro da Regra 4 (deriva ≤ 32 px ou zoom ≤ 5%, uma direção só, sem yoyo/repeat).
3. Legenda legível pelo padrão `legendas-instagram` (tamanho, contraste, posição).
4. Dados do perfume conferidos no catálogo; sem preço se sem estoque; sem marca designer; sem "comenta X".
5. Gancho/cores/CTA novos (conferido em `postados`).
6. Preview visto no Studio; render só se pedido; still da capa com metadados MiMi (`qc_check.py --fix`).
7. QC aprovado antes de ir ao Elton.

## 9.1 Armadilhas encontradas no teste Narciso Pink (09/12/2026)

- **`loadFont()` do `@remotion/fonts` 4.x retorna `Promise<void>`** — não tem
  `.fontFamily`. O template original fazia `loadFont({...}).fontFamily` e as
  fontes caíam para fallback sem erro visível. Correto: `await loadFont(...)`
  no topo do módulo e usar a família como string simples (`"Poppins"`).
  Conferir no frame renderizado se a fonte é mesmo a esperada — o `tsc`
  acusa o erro, o render não.
- **Cena de notas com layout fixo estoura quando uma nota quebra em 2
  linhas.** O 2º `Centro` era fixo em `top=930`; com CORAÇÃO em 2 linhas o
  bloco FUNDO era cortado na borda inferior e invadia o rodapé. Correção
  (09/12): topo do 2º Centro calculado do conteúdo (base 150 px/bloco de
  1 linha, +55 px por linha extra, ~28 caracteres/linha, conjunto termina
  em y ≤ 1195). Medir os blocos amarelos no frame assentado (ex.: frame
  440) antes de aprovar — o frame do meio da entrada (spring) engana.
- **Extrair quadros de MP4 com ffmpeg:** `-ss` recebe SEGUNDOS, não nº do
  quadro; e o encoder mjpeg falha com o YUV do Remotion — extrair em PNG.

## 10. O que ficou de fora da fonte (e por quê)

- **Remotion SaaS / Lambda / Vercel / `<Player>` em produção:** a MiMi não tem app Remotion; só Studio local + render local.
- **Mapas (Mapbox/MapLibre/Cesium):** nenhum reel da loja usa mapa.
- **MCP do Remotion e Studio WebMCP:** não conectar servidores remotos; trabalho local.
- **Upgrade de versão:** manter a versão instalada; atualizar só por pedido, conferindo breaking changes.
- **Docs online como fonte de verdade:** a doc oficial (remotion.dev) é consultada quando a skill não cobre um caso — nunca inventar API.

## Ver também / Combina com

- [motion-design](../motion-design/SKILL.md) — a identidade de movimento Premium (curva assinatura, durações, Regra 4) que o Remotion executa: decidir o movimento aqui antes de escrever a composição.
- [qc](../qc/SKILL.md) — Regras 0–4 por cima de tudo (foto real, nunca colagem, metadados MiMi, movimento sem balanço); todo reel passa pelo QC antes de ir ao Elton.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — os dados do perfume (nome, preço, ml, notas, estoque) que alimentam as props do template; sem estoque, preço nulo e CTA de DM/WhatsApp.
- [legendas-instagram](../legendas-instagram/SKILL.md) — o padrão de legenda legível (Poppins Bold, bloco amarelo #FFF3C6, máx. 2 linhas, meio do quadro só do produto) aplicado às legendas animadas do reel.
- [ganchos-virais](../ganchos-virais/SKILL.md) — o gancho que abre o reel nos 3 primeiros segundos (falado + escrito na tela), conforme a matriz de adaptação para reels.
- [carrossel-perfume-v5](../carrossel-perfume-v5/SKILL.md) — a espinha de 4 beats do reel (capa → notas → detalhe → causa) espelha os 4 slides do carrossel v5 do mesmo perfume.
- [reels-transicoes](../reels-transicoes/SKILL.md) — a outra rota de reel (ffmpeg, xfade + Ken Burns); usar quando o formato já tem essa rota mais simples, em vez de um template programático.
- [stop-motion](../stop-motion/SKILL.md) — a outra rota de filme a partir de UMA foto (Pillow + ffmpeg, GIF em loop); usar quando o roteiro pede filme quadro a quadro, não template por props.
- [edicao-video](../edicao-video/SKILL.md) — a montagem multi-clipes e a espinha de vendas (gancho → dor → demonstração → prova → CTA) quando o reel nasce de vários clipes/material real, não de um template.
- [mimi-criativos](../mimi-criativos/SKILL.md) — o hub de criação que roteia o pedido de reel para a rota certa (Remotion, stop-motion ou reels-transicoes) e guarda as regras da marca.

## Enriquecimento operacional (13/12/2026)

### Template por perfume sem hardcodar nem furar a Regra 4
1. Rota certa primeiro: Remotion é template programático repetível; stop motion, transições ffmpeg, narrado e cortes têm donos próprios. Escolher Remotion pelo reuso, não por novidade.
2. Props geradas do catálogo pelo slug (nome, preço, ml, notas, estoque); sem estoque, `preco: null` e o template omite preço e mostra CTA DM/WhatsApp. Perfume nunca hardcodado na composição.
3. Movimento só com `useCurrentFrame()` + `interpolate()` monotônico com clamp: deriva ≤32px ou zoom ≤5% no filme todo, sem yoyo/repeat em câmera, sem reiniciar no corte, 0.75x define tempo de cena. CSS transition/animation não renderiza.
4. Preview no Studio antes de render; render só quando o Elton pedir. Conferir frame assentado (não o meio do spring), fonte real no frame (fallback silencioso já enganou), blocos de notas sem estourar o rodapé.

### Exemplo da casa
Teste Narciso Pink (25ml, R$75, em estoque — conferir catálogo; lavanda/pêra/bergamota, chantilly/pralinê/coco, almíscar) é a referência das armadilhas §9.1: `loadFont()` sem `.fontFamily`, cena de notas com topo calculado pelo conteúdo, extração de quadros em PNG com `-ss` em segundos.

### Erros a evitar
- Foto colada menor sobre fundo ou fundo desfocado (colagem), frasco gerado por IA, texto nu sobre a foto.
- Chave de licença no repo/chat, render sem pedido, still de capa sem metadados MiMi (`qc_check.py --fix`).

### Aceite
Props do catálogo, movimento dentro dos limites medido no frame, legenda legível, QC ok, aprovação do Elton.

## QC de render barato + talking-head (iart-ai/motion-skills, MIT, auditado 14/12/2026)

- Antes de entregar render: contact-sheet de frames + probe do MP4 (duração/resolução/fps/LUFS) + seek-shot nos frames críticos. Método shell/ffmpeg simples, sem instalar o studio/MCP pago da fonte.
- Gráfico de apoio cronometrado palavra a palavra sobre a Fabiana falando, longe do rosto e fora da foto do perfume (Regra 0), movimento dentro da Regra 4.
- Direção/easing: ver `motion-design` (seção 09/10/11/14) — não duplicar aqui.
