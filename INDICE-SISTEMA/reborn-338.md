# Reborn 338 — detalhe do ÍNDICE DO SISTEMA

Resumo parcial das skills do Reborn. A lista completa e atual é `skill-master-reborn/SKILL.md`; o trabalho do Reborn vive no chat do Reborn, não no da MiMi.

## 13. Reborn 338 — skills fora do escopo MiMi (só no chat do Reborn)

Mapa completo no `skill-master-reborn/SKILL.md` (72 skills do ramo, incl. os 2 masters); hub da Reborn AI em `ia-master/SKILL.md`; master de desenvolvimento em `skill-master-desenvolvimento/SKILL.md`. A tabela abaixo é um resumo parcial (histórico) — a lista completa e atual é o master do Reborn. Todas vivem no chat do Reborn, não no da MiMi:

| Skill | O que cobre |
|---|---|
| `ia-master` | Hub da Reborn AI — roteia as 20 skills `ia-*` + `qc-reborn-338` |
| `ia-arquitetura` | Arquitetura: skills no GitHub, via jsDelivr sob demanda, com cache |
| `ia-patterns` | Motor de geração de patterns e de MÚSICA COMPLETA, offline-first |
| `ia-pattern` | Gerador de patterns no standalone e na web (fusão, 13/12/2026) |
| `ia-303-completa` | TB-303 completa (o som, os knobs, o acid) |
| `ia-tb303-roland` | TB-303 oficial da Roland |
| `ia-synth-303` | TB-303 em si + variantes acid |
| `ia-synth-analog-mono` | Synths analógicos mono na TB-303 (Minimoog e outros) |
| `ia-synth-analog-poly` | Synths analógicos poly na TB-303 (Juno-106 e outros) |
| `ia-synth-digital` | Synths digitais/FM na TB-303 (DX7 e outros) |
| `ia-estilos` | Estilos de música eletrônica (acid house, acid techno e outros) |
| `ia-manual-rebirth` | Manual do ReBirth RB-338 original |
| `ia-mcps` | MCPs integradas no motor de IA |
| `ia-mp3-midi` | MP3 → MIDI, remix e músicas inspiradas |
| `ia-apis-opcionais` | APIs free opcionais (extra; o motor é offline-first) |
| `qc-reborn-338` | QC do Reborn 338 — certificação + gates (fusão com `reborn-qc-gates`, 13/12/2026) |
| `reborn-criacao-mods-songs` | SKILL CONSOLIDADA de criar mods e música RBS (mapa dos 46 slots + slot correto, harmonia, volume, sem repetição, estilos, demo, fluxo de trabalho) |
| `reborn-samples` | Tipos de samples e harmonia dentro de um mod (46 slots, 5 slots duplos, teto −6 dBFS) |
| `reborn-teoria-musical` | Teoria musical para criar mods e demo songs (escalas, acordes, harmonia, estrutura) |
| `reborn-707-kits-biblioteca` | Biblioteca de kits harmônicos da RBR 707 (144 kits Camelot hospedados no GitHub desde 13/12/2026, análise sample a sample, gerador determinístico, índice/download/cache, licenças, QC) |
| `reborn-musica-eletronica` | Síntese, sound design e mixagem para pista |
| `reborn-psicologia-musical` | Como a música afeta quem ouve e a pista (tensão, drops, euforia, arco de energia) |
| `mixxx` | Skill master do Mixxx (v2.5.6, GPL-2.0) — referência de DJ para o Live PA |
| `mixxx-djing` | DJing com Mixxx (decks, sync, waveform, hotcues, loops, crossfader) |
| `mixxx-effects` | Efeitos do Mixxx (FX units, metaknobs, EQ, medidores, loudness) |
| `mixxx-library` | Biblioteca do Mixxx (crates, playlists, Auto DJ, rádio) |
| `mixxx-controlling` | Controlando o Mixxx (mouse, teclado, MIDI/HID, BCD3000/BCD2000) |
| `ia-techno` | Techno aprofundado (Detroit, Berlin, minimal, dub, industrial, acid; harmonização por slot) |
| `ia-hard-techno` | Hard Techno aprofundado (hard techno, schranz, hardgroove, industrial, hardcore; kick como baixo + rumble; harmonização por slot) |
| `ia-drum-and-bass` | Drum and Bass aprofundado (14 subestilos dos 250 mods DnB; sound design de sub/reese/break; harmonia por subestilo; checklist por slot) |
| `reborn-masterizacao` | Masterização — tutorial completo + presets para o motor (strip por voz 808/909, strip por máquina, master bus por estilo; 14 presets em `estilos/` + `vozes/808-909.md` + `tutoriais/` + `glossario.md` + `loudness-metering.md` + DEV em `dsp-implementacao.md`/`dsp-medidores-testes.md`; mapa do que existe/falta no motor; Decides D-MST-1 a D-MST-8) |
| `reborn-erros-acertos` | Erros e acertos — o que funcionou e o que não funcionou, alimentada no desenvolvimento constante (97 entradas com evidência: revisor/QC, motor, plugins, webapp, mods, skills, backup, VM; processo de alimentação da skill viva) |
| `reborn-plugins-opensource` | Plugins open-source hoje (2026): frameworks JUCE/iPlug2/DPF/nice-plug, formatos VST3/CLAP/AU/LV2/WAM, UI, MIDI ao vivo (accent/slide/bend/learn/MPE/MIDI 2.0), validadores/CI/assinatura, exemplos notáveis e síntese P0/P1 p/ o nosso plugin |
| `ia-motores-externos` | Motores externos → baixo MIDI → `.rbs` e mods perfeitos (13/12/2026) |
| `ia-producao-musical` | Produção musical com IA adaptada ao Reborn (prompt/curadoria, stems locais) |
| `named_step_authorization` | Transversal — autorização por passo nomeado após bloqueio de segurança (também no master MiMi) |
| `reborn-707-skin-sampler` | RBR 707 fiel ao Roland + diagnóstico sampler/kit |
| `reborn-colecoes` | Mods e banco de RBS do Elton linkados; diagnóstico de `.rbs` rejeitado |
| `reborn-controladoras` | Biblioteca massiva de controladoras MIDI (mapas, reconhecimento, download/cache) |
| `reborn-copiar-patterns` | Copiar patterns de uma música RBS para outra |
| `reborn-defesa-prompt-injection` | Defesa contra prompt injection/jailbreak no Reborn |
| `reborn-desenvolvimento-continuo` | Varredura periódica upstream/forks/ecossistema; propostas priorizadas |
| `reborn-design-audio` | Layout/design de áudio (alvos, contraste, tipografia, skins) |
| `reborn-dj-live` | Live PA / DJ LIVE (dois decks/instâncias, sync, mapas MIDI) |
| `reborn-rust-dev-correcao` | Rust dev/correção (RT, debug, performance, gates) |
| `reborn-timbres` | Timbres em projetos paralelos no GitHub; catálogo de timbres |
| `reborn-usabilidade-audio` | UX plugin/DAW (status, erro com saída, toque/celular, paridade) |
| `reborn-vst-rust-docs` | Documentação de plugins VST em Rust mapeada p/ nossa stack |

## 14. Separação MiMi × Reborn — vista por projeto (13/12/2026)

Vista física por projeto em `~/workspace/skills-por-projeto/{mimi,reborn,transversais}/` (symlinks para `../../custom-skills/<skill>`; gerar/conferir: `python3 ~/workspace/tools/skills-por-projeto/gerar_vista.py [--check]` — falha se skill atual não estiver classificada no mapa embutido). Contagens em 13/12/2026: **164 skills = 90 MiMi + 72 Reborn (incl. `skill-master-reborn` e `skill-master-desenvolvimento`) + 2 transversais** (`conselho-decisao`, `named_step_authorization` — ponteiro nos dois masters, moram em `transversais/` na vista). **Regra: a raiz plana `~/workspace/custom-skills/<skill>/SKILL.md` é o contrato de descoberta do runtime — NÃO mover pastas para subpastas por projeto** (quebraria descoberta, ~425 referências, 12 crons e os syncs; auditoria em `~/workspace/proactivity/separacao-skills-2026-12-13/`). A vista é só navegação: editar por ela edita a original; apagar a vista não apaga skill nenhuma.
