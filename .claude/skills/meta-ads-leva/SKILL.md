---
name: meta-ads-leva
description: Workflow completo para subir levas de vídeos no Meta Ads da Douravita — desde o download do Google Drive até criação de criativos, conjuntos e anúncios. Também cria campanhas novas do zero. Use sempre que o Ian mencionar "leva", "subir anúncios", "nova campanha Meta", "upload de vídeos no Meta", "criar conjuntos", ou qualquer tarefa de publicação de criativos no Meta Ads.
---

# Meta Ads Leva — Douravita

## Contexto

Workflow para publicar levas de criativos de vídeo no Meta Ads, organizando por conjuntos de anúncios (um por grupo de AD). Suporta dois modos:

- **Nova campanha**: cria campanha CBO OUTCOME_SALES + sobe a leva
- **Campanha existente**: adiciona conjuntos e anúncios numa campanha ativa

## Credenciais

As credenciais Meta ficam no **Infisical projeto marketing**:
- Project ID: `c523d6f9-25e0-414e-bd40-d6826b2dc87d`
- Env: `dev`
- Domain: `https://sec.douravita.com.br/api`

Variáveis disponíveis:
- `FACEBOOK_ACCESS_TOKEN`
- `FACEBOOK_ACCOUNT_ID` (ex: `act_2037345873390378`)
- `FACEBOOK_APP_ID`
- `FACEBOOK_APP_SECRET`

Para carregar na sessão:
```bash
infisical run --projectId c523d6f9-25e0-414e-bd40-d6826b2dc87d --env dev --domain https://sec.douravita.com.br/api -- env | grep FACEBOOK
```

## CLI

O CLI oficial é `cli-anything-meta-ads`. Instalar via:
```bash
uv tool install "git+https://github.com/Ianfr13/Douravita-cli.git#subdirectory=meta-ads/agent-harness"
```

Configurar (uma vez):
```bash
infisical run --projectId c523d6f9-25e0-414e-bd40-d6826b2dc87d --env dev --domain https://sec.douravita.com.br/api -- bash -c '
  cli-anything-meta-ads config set-token "$FACEBOOK_ACCESS_TOKEN"
  cli-anything-meta-ads config set-account "$FACEBOOK_ACCOUNT_ID"
  cli-anything-meta-ads config set-app --app-id "$FACEBOOK_APP_ID" --app-secret "$FACEBOOK_APP_SECRET"
'
```

O CLI usa python3.8 do sistema, mas o pacote precisa de 3.10+. Sempre usar `python3.11` para os scripts.

## Tracking (url_tags)

Tracking deve ir no campo `url_tags` do criativo — **nunca** concatenado ao link de destino. Isso mantém o link limpo e os parâmetros dinâmicos do Meta funcionam:

```
utm_source=facebook&utm_medium={{adset.id}}&utm_campaign={{campaign.id}}&utm_content={{ad.id}}&utm_term={{ad.name}}
```

Os placeholders `{{adset.id}}`, `{{campaign.id}}`, etc. são preenchidos automaticamente pelo Meta na entrega.

## Parâmetros fixos (Douravita)

| Campo | Valor |
|-------|-------|
| Page ID | `372944632577582` |
| Instagram User ID | `17841451101782893` |
| Pixel ID | `1044348157865003` |
| Evento de conversão | `PURCHASE` |
| Objetivo | `OUTCOME_SALES` |
| Budget type | CBO (definido na campanha) |
| billing_event | `IMPRESSIONS` |
| optimization_goal | `OFFSITE_CONVERSIONS` |
| Targeting | BR, 18-65, home+recent, Advantage Audience |
| CTA | `LEARN_MORE` |

## Parâmetros variáveis (coletar do usuário)

Sempre perguntar antes de executar:

1. **Drive URL** — pasta do Google Drive com os vídeos
2. **Link de destino** — URL da landing page (ex: `https://ab.douravita.com.br/9ce7dc0f`)
3. **Conta** (`act_XXXXX`) — qual das contas usar; listar com `cli-anything-meta-ads account list` se não souber
4. **Campanha** — ID da campanha existente, ou "nova" (com nome e daily budget em reais)
5. **Nome da leva** — ex: `LEVA 30/04/2026`
6. **Número inicial dos conjuntos** — ex: 29 (para gerar Conjunto 29, Conjunto 30, …)
7. **Bid cap** — valor em reais (ex: 190 → 19000 centavos)

## Workflow

### Passo 1 — Download do Drive

```bash
mkdir -p /tmp/leva-<data>
gdown --folder "<drive-url>" -O /tmp/leva-<data>/
```

Se `gdown` não estiver instalado: `uv tool install gdown`

Após download, listar arquivos e agrupar por prefixo AD:
```
AD03/AD03 - H1.mp4
AD03/AD03 - H2.mp4
AD04/AD04 - H1.mp4
...
```
Cada pasta AD vira um conjunto.

### Passo 2 — Nova campanha (se solicitado)

```python
api_post(f"{ACCOUNT}/campaigns", data={
    "name": "<nome> — <data>",
    "objective": "OUTCOME_SALES",
    "status": "PAUSED",
    "special_ad_categories": [],
    "buying_type": "AUCTION",
})
# daily_budget vai nos adsets se ABO, ou na campanha se CBO — aqui é CBO então fica 0 nos adsets
```

### Passo 3 — Upload dos vídeos

Para cada vídeo, fazer POST multipart:
```python
with open(path, "rb") as fh:
    resp = api_post(f"{ACCOUNT}/advideos",
        data={"name": nome},
        files={"source": fh},
    )
video_id = resp["id"]
```

Após upload, buscar thumbnail para o criativo:
```python
r = requests.get(f"{BASE}/{video_id}", params={"fields": "picture", "access_token": TOKEN})
picture_url = r.json()["picture"]
```

### Passo 4 — Criar conjuntos (um por grupo AD)

```python
adset = api_post(f"{ACCOUNT}/adsets", data={
    "name": f"Conjunto {numero} — {nome_leva}",
    "campaign_id": campaign_id,
    "bid_amount": bid_cap_centavos,
    "billing_event": "IMPRESSIONS",
    "optimization_goal": "OFFSITE_CONVERSIONS",
    "targeting": json.dumps({
        "age_min": 18, "age_max": 65,
        "geo_locations": {"countries": ["BR"], "location_types": ["home", "recent"]},
        "targeting_automation": {"advantage_audience": 1},
    }),
    "promoted_object": json.dumps({
        "pixel_id": "1044348157865003",
        "custom_event_type": "PURCHASE",
    }),
    "status": "PAUSED",
})
```

### Passo 5 — Criar criativos e anúncios

Para cada vídeo no grupo:
```python
creative = api_post(f"{ACCOUNT}/adcreatives", data={
    "name": f"{nome_ad} — {data}",
    "url_tags": "utm_source=facebook&utm_medium={{adset.id}}&utm_campaign={{campaign.id}}&utm_content={{ad.id}}&utm_term={{ad.name}}",
    "object_story_spec": json.dumps({
        "page_id": "372944632577582",
        "instagram_user_id": "17841451101782893",
        "video_data": {
            "video_id": video_id,
            "image_url": picture_url,
            "call_to_action": {"type": "LEARN_MORE", "value": {"link": link}},
        },
    }),
})

ad = api_post(f"{ACCOUNT}/ads", data={
    "name": nome_ad,               # ex: "AD03-H1"
    "adset_id": adset_id,
    "creative": json.dumps({"creative_id": creative["id"]}),
    "status": "PAUSED",
})
```

### Passo 6 — Resumo final

Ao terminar, exibir tabela com:
- Conjuntos criados (nome + ID)
- Anúncios por conjunto (nome + ad_id)
- Bid cap aplicado
- Status: PAUSED (sempre — ativar manualmente)

## Helper function

```python
def api_post(path, data=None, files=None):
    TOKEN = json.load(open(os.path.expanduser("~/.config/cli-anything-meta-ads/config.json")))["access_token"]
    ACCOUNT_ID = json.load(open(os.path.expanduser("~/.config/cli-anything-meta-ads/config.json")))["ad_account_id"]
    r = requests.post(
        f"https://graph.facebook.com/v21.0/{path}",
        params={"access_token": TOKEN},
        data=data,
        files=files,
        timeout=600,
    )
    body = r.json()
    if "error" in body:
        raise RuntimeError(f"{path}: {body['error']['message']} — {body['error'].get('error_user_msg','')}")
    return body
```

## Erros comuns

| Erro | Causa | Fix |
|------|-------|-----|
| "Selecione um objeto promovido" | Faltou `promoted_object` no adset | Incluir pixel_id + custom_event_type |
| "precisa de miniatura de vídeo" | Criativo de vídeo sem thumbnail | Buscar `picture` do video_id antes de criar o criativo |
| "Falha ao atualizar o criativo" | Meta não permite editar `url_tags` em criativo existente | Deletar ad + criativo e recriar com url_tags |
| CLI requer Python ≥ 3.10 | Sistema tem 3.8 | Usar `python3.11` para scripts diretos |
