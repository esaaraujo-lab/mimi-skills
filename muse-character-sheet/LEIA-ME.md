# muse-character-sheet — pacote externo original (não adaptado)

- **Fonte:** https://github.com/muse-collective-26/muse-character-sheet (repositório original SEM arquivo LICENSE).
- **Integrado em:** 23/12/2026, a pedido do Elton, a partir da unificação dos três repositórios de vídeo IA (monorepo "cine-studio"). Conteúdo copiado integralmente, sem adaptação.
- **Licença desta cópia:** GPL-3.0, por decisão do mantenedor deste repositório (ver `LICENSE` na raiz). A autoria do conteúdo continua sendo dos autores originais; antes de qualquer redistribuição pública ampla, confirmar licenciamento com eles.
- **Idioma:** documentação traduzida para PT-BR (`README.md`) e strings de UI dos códigos em PT-BR (verificação `py_compile`/`node --check` OK). O cartão `SKILL.md` desta pasta também está em PT.
- **O que é:** node do ComfyUI que gera a folha de personagem com 5 poses (retrato, frente, perfil esquerdo, perfil direito, costas) a partir de uma foto de referência + guia de pose (manequim), usando Krea 2 Edit com LoRAs de identidade. Painel próprio com Confirm / New seed por pose, Apply edit para correção pontual, Edit all poses e montagem final 4096×2304. Instalação: copiar esta pasta para `ComfyUI/custom_nodes/` (o `__init__.py` na raiz é o que o ComfyUI carrega; o nome da pasta não deve mudar). Requisitos e modelos no `README.md`; workflow pronto em `workflows/Muse Character Sheet.json`.
- **Não é uma skill da casa:** não segue BRAND-CONTEXT/QC e não passou pela auditoria de segurança. Modelos de 13,5 GB e LoRAs de terceiros só com ordem do Elton.
- **Versão da casa:** `../character-sheet-mimi/SKILL.md` (clean-room, MIT, sem ComfyUI, a partir de foto real) — rota oficial de produção MiMi. Esta pasta é material de referência técnica.
