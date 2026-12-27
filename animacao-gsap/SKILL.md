---
name: animacao-gsap
display_name: GSAP MiMi
description: Animações GSAP para as páginas e a landing da loja MAISON de MiMi (fabiana.eu.org) — tweens, timelines, ScrollTrigger, plugins e performance, em vanilla JS, React, Vue ou Svelte. Foco web (site da loja), não vídeo de post — para reels use video-remotion, stop-motion ou reels-transicoes. Use quando o dono pedir animação no site, entrada de seções ao rolar, carrossel de produtos animado ou micro-interação na loja.
---

# Animação GSAP — MAISON de MiMi (site fabiana.eu.org)

> **Leia primeiro:** `~/workspace/custom-skills/mimi-criativos/BRAND-CONTEXT.md` (regras 0–12). Em conflito, valem as regras da marca.
> **Fonte:** 8 skills oficiais GSAP, auditadas e liberadas em 09/12/2026, consolidadas aqui numa só skill. GSAP é biblioteca de animação de baixo risco (só anima o DOM).

## 1. O que é (e quando usar)

GSAP anima DOM/SVG no site da loja: entradas de seção, vitrine de perfumes, banners, micro-interações. É framework-agnóstico (vanilla, React, Vue, Svelte, Nuxt) e tem ScrollTrigger para animação ligada à rolagem.

**Use quando:** animação numa página da loja; seção que entra ao rolar; vitrine/carrossel de produtos; contador, banner ou CTA animado; SVG (ex.: frasco desenhado, selo) animado.

**Não use para:** vídeo de Instagram (isso é `video-remotion`, `stop-motion`, `reels-transicoes`); animação de imagem de produto (Python-first, foto real — Regra 0); animação dentro de arte de carrossel (isso é imagem estática + `legendas-instagram`).

## 2. Regras da marca no site

- **Identidade visual:** base azul forte escuro #1A2E5A, sistema 60-30-10 (`sistema-cores-60-30-10`); bege só como secundária. Personalidade de movimento **Premium** (ver `motion-design`): durações 350–600 ms, `cubic-bezier(0.4,0,0.2,1)`, overshoot 0% — elegante, sem bouncy.
- **Conteúdo:** preços, ml, notas e estoque SÓ do catálogo (`~/workspace/custom-skills/catalogo-perfumes/CATALOGO.json`). **Perfume sem estoque: sem preço em lugar nenhum**; CTA "chama no DM ou no WhatsApp (11) 95854-6078". Nunca nome de marca designer em Brand Collection. Nunca "comenta X que eu te mando". Voz da Fabiana quando houver texto falado.
- **Links:** toda página/post da MiMi termina com os 4 links (Instagram, loja, Marketplace, Facebook) — ver BRAND-CONTEXT regra 12.
- **Acessibilidade:** respeitar `prefers-reduced-motion` (ver §7) — quem prefere movimento reduzido vê a página sem animação.
- **Foto do produto:** no site, a foto é a foto real do produto; GSAP anima a **apresentação** (entrada, posição, opacidade), nunca deforma, corta ou "recria" o frasco.

## 3. Core — tweens

```javascript
gsap.to(".produto", { x: 100, duration: 1 }); // do estado atual até vars
gsap.from(".card", { y: 40, autoAlpha: 0, duration: 0.6 }); // entrada (de vars até o atual)
gsap.fromTo(".selo", { scale: 0.8 }, { scale: 1, duration: 0.5 });
gsap.set(".badge", { autoAlpha: 0 }); // aplica na hora
```

- Propriedades em camelCase (`backgroundColor`, `rotationX`). Preferir os aliases de transform (`x`, `y`, `scale`, `rotation`, `xPercent`, `yPercent`) à string `transform` — ordem consistente e mais performático.
- `autoAlpha` em vez de `opacity` para fade: em 0 também põe `visibility: hidden` (não bloqueia clique).
- Eases embutidos: `"power1.out"` (padrão), `"power3.inOut"`, `"back.out(1.7)"`, `"elastic.out(1, 0.3)"`, `"none"` (linear — só para spinners/progresso, nunca para movimento espacial).
- `stagger: 0.1` ou `{ amount: 0.3, from: "center" }` para listas (ex.: grade de perfumes entrando em cascata).
- Valores relativos: `x: "+=20"`, `rotation: "-=30"`. Valores por função: `(i, target) => i * 50`.
- Guardar o retorno para controlar: `tween.pause / .play / .reverse / .kill / .progress(0.5)`.
- Padrões do projeto: `gsap.defaults({ duration: 0.6, ease: "power2.out" })`.

**Não fazer:** animar `width`, `height`, `top`, `left` quando `x`/`y`/`scale` resolvem; misturar `svgOrigin` e `transformOrigin` no mesmo SVG; empilhar vários `from`/`fromTo` no mesmo alvo sem `immediateRender: false` nos posteriores.

## 4. Timelines — sequenciar

```javascript
const tl = gsap.timeline({ defaults: { duration: 0.5, ease: "power2.out" } });
tl.to(".hero-foto", { autoAlpha: 1, y: 0 })
 .to(".hero-titulo", { autoAlpha: 1 }, "<0.2") // 0,2 s após o início da anterior
 .to(".hero-cta", { autoAlpha: 1 }, "+=0.3"); // 0,3 s após o fim da anterior
tl.addLabel("intro", 0);
tl.play("intro"); // tocar a partir do label
```

- Parâmetro de posição: absoluto (`1`), relativo (`"+=0.5"`, `"-=0.2"`), label (`"intro"`, `"intro+=0.3"`), `"<"` (junto com a anterior), `">"` (após a anterior, padrão).
- Timelines aninham (`master.add(child, 0)`); `paused: true`, `repeat`, `yoyo`, `onComplete` no construtor.
- **Preferir timeline a encadear com `delay`.** Não pôr ScrollTrigger em tween dentro de timeline — só no tween/timeline de nível superior.

## 5. ScrollTrigger — animação ao rolar (vitrine da loja)

```javascript
gsap.registerPlugin(ScrollTrigger);
gsap.to(".vitrine", {
 y: 0, autoAlpha: 1,
 scrollTrigger: { trigger: ".vitrine", start: "top 80%", end: "bottom 60%", scrub: 1 }
});
```

- `start`/`end`: `"top 80%"` (quando o topo do trigger chega a 80% da viewport). `scrub: true` (ou nº de segundos de suavização) liga a animação à rolagem; sem scrub, dispara uma vez.
- `pin: true` fixa a seção enquanto a animação rola (ex.: história do perfume). `markers: true` só em desenvolvimento.
- `ScrollTrigger.batch(".card", { onEnter: b => gsap.to(b, { autoAlpha: 1, stagger: 0.1 }) })` para grades.
- `containerAnimation` para rolagem horizontal.
- Sempre `ScrollTrigger.refresh` após imagens carregarem/mudarem o layout; limpar com `ScrollTrigger.getAll.forEach(t => t.kill)` ao desmontar.

## 6. Plugins (registrar antes de usar)

```javascript
gsap.registerPlugin(ScrollTrigger, SplitText, ScrollSmoother, Flip, Draggable);
```

| Plugin | Uso na loja |
|---|---|
| **SplitText** | animar título por palavra/letra (ex.: nome do perfume entrando palavra por palavra) |
| **ScrollSmoother** | rolagem suave na landing (usar com parcimônia; pode conflitar com pin) |
| **Flip** | animar mudança de layout (ex.: grade → detalhe do produto sem salto) |
| **Draggable** | arrastar carrossel de produtos / galeria |
| **ScrollToPlugin** | rolar até seção ("ver perfumes", "fale conosco") |
| **DrawSVG / MorphSVG / MotionPath** | selo, traço decorativo, caminho de animação em SVG |
| **CustomEase / EasePack** | curva própria da marca (a assinatura MiMi: `(0.4,0,0.2,1)`) |
| **Observer** | gestos/rodinha sem ScrollTrigger |
| **GSDevTools** | depurar timelines (só em desenvolvimento) |

Plugins Club (ScrollSmoother, SplitText, DrawSVG etc.) exigem licença GSAP — verificar a licença do projeto antes de usar em produção; os do núcleo (ScrollTrigger incluído) são gratuitos.

## 7. Frameworks e responsivo

- **React/Next.js:** usar o hook `useGSAP` (de `/react`) com `scope` e cleanup automático; ou `gsap.context` dentro de `useEffect`. Nunca criar tween no render.
- **Vue/Nuxt:** criar em `onMounted`, limpar em `onUnmounted`; **Svelte:** `onMount`/`onDestroy`. Escopar seletores ao componente.
- **Responsivo + acessibilidade — `gsap.matchMedia`:**

```javascript
const mm = gsap.matchMedia;
mm.add({
 isDesktop: "(min-width: 800px)",
 reduceMotion: "(prefers-reduced-motion: reduce)"
}, (ctx) => {
 const { isDesktop, reduceMotion } = ctx.conditions;
 gsap.to(".hero", { y: reduceMotion ? 0 : 40, duration: reduceMotion ? 0 : 1 });
 return  => {}; // cleanup ao trocar de condição
});
```

Quando `reduceMotion` for verdadeiro: duração 0 ou pular a animação. `mm.revert` no desmonte. Não aninhar `gsap.context` dentro de `matchMedia`.

## 8. Utils e performance

- `gsap.utils`: `clamp`, `mapRange`, `interpolate`, `random`, `snap`, `toArray`, `wrap`, `pipe` — ex.: `gsap.utils.toArray(".card")` para animar listas.
- Performance: animar SÓ `transform` e `opacity` (nunca layout); `will-change` só no elemento animado e só durante a animação; agrupar leituras/escritas; stagger em vez de dezenas de tweens simultâneos; reduzir trabalho simultâneo em mobile.
- Regra de ouro: se a animação trava no celular do dono, reduzir duração/quantidade antes de trocar de técnica.

## 9. Checklist antes de entregar

1. Animação testada no celular (a loja vende pelo celular) e com `prefers-reduced-motion` ligado.
2. Conteúdo conferido no catálogo; sem preço de produto sem estoque; sem marca designer.
3. Personalidade Premium consistente (mesma curva, mesmas 3 durações).
4. ScrollTrigger com `refresh` após o carregamento; sem animação presa fora da tela.
5. Cleanup (kill/revert) ao desmontar — sem tween órfão.

## 10. O que ficou de fora da fonte (e por quê)

- **Physics2D/PhysicsProps, PixiPlugin, CustomWiggle/CustomBounce, ScrambleText, Inertia:** efeitos de física/jogo sem uso na loja; fora do padrão Premium.
- **Webflow:** a loja não é Webflow; a nota de que GSAP move Webflow Interactions só vale para depuração externa.
- **SaaS de animação:** fora do escopo — a skill é só a landing/páginas da loja.

## Ver também / Combina com

- [motion-design](../motion-design/SKILL.md) — a personalidade de movimento Premium (curva assinatura `(0.4,0,0.2,1)`, durações 350–600 ms, overshoot 0%) que o GSAP executa no site.
- [qc](../qc/SKILL.md) — Regras 0 e 2 no site: a animação só apresenta a foto real do produto, nunca a deforma, corta ou recria.
- [catalogo-perfumes](../catalogo-perfumes/SKILL.md) — preços, ml, notas e estoque exibidos nas páginas animadas vêm só do catálogo; sem estoque, sem preço em lugar nenhum.

## Enriquecimento operacional (13/12/2026)

**Procedimento (animação de site, não de post):**
1. Confirmar que é página da loja; vídeo de Instagram é de outra skill (`video-remotion`/`stop-motion`/`reels-transicoes`) e foto de produto não se deforma.
2. Um momento orquestrado por página/seção, personalidade Premium: 350–600ms, curva assinatura, overshoot 0% — movimento que responde a ação ou revela o herói, não enfeite em tudo.
3. Timeline em vez de delays encadeados; ScrollTrigger só no nível superior, com `refresh` após imagens/layout e cleanup ao desmontar.
4. Animar só transform/opacity (`x`, `y`, `scale`, `autoAlpha`); grade de produtos com stagger/`batch`, sem dezenas de tweens simultâneos no celular.
5. Testar no celular e com `prefers-reduced-motion` ligado; conteúdo conferido no catálogo (esgotado sem preço) e 4 links presentes.

**Exemplo da casa:** vitrine da loja entrando em cascata ao rolar (`ScrollTrigger.batch` nos cards, stagger curto) e herói da landing revelando foto real → título → CTA numa timeline só. Se travar no celular, reduz duração/quantidade antes de trocar de técnica.

**Erros registrados a evitar:** animar `width`/`height`/`top`/`left`; `from` empilhado sem `immediateRender: false`; ScrollTrigger dentro de timeline; plugin Club sem conferir licença; markers de depuração em produção; tween órfão sem kill/revert; bounce/elastic quebrando o Premium.

**Critério de aceite/QC:** fluida no celular, parada e legível com movimento reduzido, sem animação presa fora da tela, cleanup feito e dados da página batendo com o catálogo. Animação que atrapalha comprar reprova.

---
© Maison de MiMi · @maison.demimi · fabiana.eu.org — skill própria da casa. Quem usar mantém assinatura e metadados MiMi (@maison.demimi) em toda peça derivada.
