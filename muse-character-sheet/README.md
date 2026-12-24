# Muse Character Sheet

[Krea 2](https://huggingface.co/krea/Krea-2-Turbo) é o modelo de edição de imagens baseado em instruções da Krea AI. O **Muse Character Sheet** é um único node do ComfyUI que gera um turnaround completo de personagem com 5 poses (retrato, frente, perfil esquerdo, perfil direito, costas) a partir de um guia de poses de manequim + uma foto de referência do personagem, usando o Krea 2 Edit com LoRAs de preservação de identidade.

Em vez de montar manualmente cinco cadeias Krea2Edit separadas, o node executa as cinco internamente e oferece um botão **Confirmar** / **Nova seed** por pose, em um painel próprio. O botão Confirmar é um travamento puramente local — ele não envia nada para execução por si só. Quando todas as poses estiverem confirmadas, clique em **Montar folha final agora** para montar a folha final de 4096x2304.

Como o Krea2Edit é um modelo de edição, cada pose também ganha uma caixa **Aplicar edição** para correções pontuais (ex.: "adicionar sapatos de salto alto") sem uma regeneração completa, além de uma caixa **Editar todas as poses** para aplicar uma única instrução a todas as poses não confirmadas de uma vez. A "Nova seed" em uma pose com uma edição ativa re-sorteia *essa edição*, não a imagem original. Um widget **seed_mode** (`random`/`fixed`) controla se re-executar com as mesmas fotos depois de uma folha concluída gera um conjunto aleatório novo ou um conjunto reproduzível.

## ⚠️ Nodes customizados obrigatórios — instale-os ANTES de executar qualquer coisa

**O "Install Missing Custom Nodes" do próprio ComfyUI pode não detectar todos estes** — alguns são usados internamente pelo código do próprio node, e não como nodes separados no canvas.

**Instale pelo [ComfyUI Manager](https://github.com/ltdrdata/ComfyUI-Manager) se puder** — ele instala as dependências Python de cada pacote automaticamente. Se você instalar algum deles manualmente (`git clone` dentro de `custom_nodes`), essa etapa NÃO acontece sozinha; você também precisa rodar o `requirements.txt` do pacote você mesmo, ou ele vai falhar na importação durante a inicialização com algo como `ModuleNotFoundError: No module named 'piexif'` (um erro real e comum, especificamente do ComfyUI-Impact-Pack), e todos os nodes que ele oferece (ex.: `FaceDetailer`) vão aparecer como "not registered" (não registrado) na primeira vez em que você tentar usá-los. Para corrigir isso depois de um clone manual:
```
<caminho do ComfyUI>\python_embeded\python.exe -m pip install -r <caminho da pasta do node>\requirements.txt
```
depois reinicie o ComfyUI e confira no log de inicialização uma linha limpa `### Loading: <nome do pacote>` sem nenhum `[ERROR]` logo abaixo.

- **[comfyui-krea2edit](https://github.com/lbouaraba/comfyui-krea2edit)** — codificação de instruções ancorada na imagem para o Krea 2 (`Krea2EditGroundedEncode`). Obrigatório sem exceção.
- **[ComfyUI-Krea2-NAG](https://github.com/iljung1106/ComfyUI-Krea2-NAG)** — Normalized Attention Guidance para o Krea2Edit (`Krea2EditNormalizedAttentionGuidance`). Obrigatório sem exceção.
- **[ComfyUI-RMBG](https://github.com/1038lab/ComfyUI-RMBG)** — necessário para a limpeza com fundo branco executada em cada pose. O modelo RMBG-2.0 que ele usa é baixado automaticamente no primeiro uso.
- **[ComfyUI-Impact-Pack](https://github.com/ltdrdata/ComfyUI-Impact-Pack)** + **[ComfyUI-Impact-Subpack](https://github.com/ltdrdata/ComfyUI-Impact-Subpack)** — necessários apenas se você ativar a passada de **Face Detail** do node (desativada por padrão).
- **[Muse Model Loader](https://github.com/muse-collective-26/muse-model-loader)** — Este é um node opcional que está no workflow.

Este repositório também inclui o **Muse Sheet: Align Figure Height** (`MuseSheetAlignFigure`), usado internamente para dimensionar/alinhar cada painel da folha final — não precisa de instalação separada.

## Links dos modelos

### Modelo de difusão (usado pelo widget `unet_name`)

[🤗 Comfy-Org/Krea-2](https://huggingface.co/Comfy-Org/Krea-2)

**diffusion_models**
- [krea2_turbo_int8_convrot.safetensors](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/diffusion_models/krea2_turbo_int8_convrot.safetensors) (13.5 GB)

### Codificador de texto (`clip_name`, tipo `krea2`)

- [qwen3vl_4b_fp8_scaled.safetensors](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors) (5.24 GB) — mesmo repositório acima, subpasta `text_encoders/`

### VAE (`vae_name`)

- [qwen_image_vae.safetensors](https://huggingface.co/Comfy-Org/Krea-2/resolve/main/vae/qwen_image_vae.safetensors) (254 MB) — mesmo repositório, subpasta `vae/`

### LoRAs

[🤗 conradlocke/krea2-identity-edit](https://huggingface.co/conradlocke/krea2-identity-edit)
- [krea2_identity_edit_v1_2.safetensors](https://huggingface.co/conradlocke/krea2-identity-edit/resolve/main/krea2_identity_edit_v1_2.safetensors) — widget `identity_lora`. O LoRA Identity Edit oficial por trás do `comfyui-krea2edit`.

[🤗 ivanlf98/DetailerKrea](https://huggingface.co/ivanlf98/DetailerKrea)
- [Detailer-KREA2.safetensors](https://huggingface.co/ivanlf98/DetailerKrea/resolve/main/Detailer-KREA2.safetensors) — usado como `lora_3` na instância do Muse Model Loader que alimenta este node.

[🤗 uzumix/krea2filterbypass3.safetensors](https://huggingface.co/uzumix/krea2filterbypass3.safetensors)
- [krea2filterbypass3.safetensors](https://huggingface.co/uzumix/krea2filterbypass3.safetensors/resolve/main/krea2filterbypass3.safetensors) — widget `filter_bypass_lora` (salve-o localmente como `krea2filterbypass3_fp32.safetensors`, ou simplesmente mantenha o nome do arquivo baixado e aponte o widget para o nome que você der a ele).

## Locais de armazenamento dos modelos

- `ComfyUI/models/diffusion_models/` — `krea2_turbo_int8_convrot.safetensors`
- `ComfyUI/models/text_encoders/` — `qwen3vl_4b_fp8_scaled.safetensors`
- `ComfyUI/models/vae/` — `qwen_image_vae.safetensors`
- `ComfyUI/models/loras/Krea2/` — `krea2_identity_edit_v1_2.safetensors`, `krea2filterbypass3_fp32.safetensors`, `Detailer-KREA2.safetensors`
- `ComfyUI/models/ultralytics/bbox/` — `face_yolov8m.pt` *(necessário apenas se você ativar o Face Detail; já vem/baixa automaticamente com o Impact-Subpack)*

## Links
- [Krea 2 no Hugging Face](https://huggingface.co/krea/Krea-2-Turbo)
- [🤗 Comfy-Org/Krea-2 (pesos prontos para o ComfyUI)](https://huggingface.co/Comfy-Org/Krea-2)
- [Muse Character Sheet no GitHub](https://github.com/muse-collective-26/muse-character-sheet)
- [Muse Model Loader no GitHub](https://github.com/muse-collective-26/muse-model-loader)

## Licença

Distribuído sob a **GPL-3.0** — ver [`LICENSE`](../LICENSE) na raiz do monorepo. A autoria do node continua com o muse-collective-26 (sem licença upstream declarada); os modelos e LoRAs de terceiros (Krea 2, Qwen, Impact-Pack) seguem os termos de seus próprios donos.
