# briefings/assets/

Imagens de produto referenciadas por `briefings/*.yaml` no campo `produto.imagem`.

**Convenção:**
- Path no YAML é **relativo ao próprio briefing.yaml** (não ao cwd, não ao repo root).
- Exemplo: `briefings/example-cristina-creatina.yaml` aponta para `./assets/creatina-frente.jpg` → resolve em `briefings/assets/creatina-frente.jpg`.
- Formato preferido: JPG ou PNG, retrato ou quadrado, ≥1024px no menor lado, fundo neutro (label legível).
- Tamanho máximo: 50MB (limite Luma `image_ref` base64).

**Pipeline:**
- Etapa 2 (Upload produto) faz upload pro catbox.moe; URL pública vai em `state.product.public_url`.
- Etapa 6 (Boards) passa essa URL como `ref_position 2` no payload Luma quando o board mostra o produto.

**Validação (Etapa 0):** pipeline aborta se o arquivo não existir no disco — mensagem
canônica `[ABORT 0.2] produto.imagem='<path>' não resolve para arquivo existente`.

**Não versionar imagens grandes no git** sem necessidade — assets de produto típicos
têm 1-5MB, ok no repo. Tudo acima de 10MB: usar Git LFS ou referenciar URL externa
(extensão futura do schema; v1 só aceita path local).
