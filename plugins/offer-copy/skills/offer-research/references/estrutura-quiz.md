# Estrutura de copy — Quiz de diagnóstico → oferta

> **Esqueleto reutilizável** de um funil de quiz (tipo inlead/typeform) que
> diagnostica a pessoa respondendo e entrega uma **oferta personalizada** no fim.
> Sequência de fases + função de cada uma + padrões de copy com `{{variáveis}}`.
> Extraído de um funil real — exemplo completo em [exemplo-quiz-durinha.md](exemplo-quiz-durinha.md).
> **Template HTML pronto** (engine orientada a dados, standalone, as 13 fases já montadas):
> [../../../references/template-quiz.html](../../../references/template-quiz.html) — edite o array `STEPS` e as variáveis `{{...}}`.

**Lógica do funil:** micro-compromissos crescentes → a pessoa se auto-diagnostica
→ o quiz "prova" que precisa da solução → oferta sob medida com urgência. É uma
VSL interativa: cada resposta é um "sim" que aproxima da compra.

**Mecânicas-chave (o que faz o quiz converter):**
- **Auto-advance:** perguntas de escolha avançam ao clicar (sem botão) → fricção zero, mais respostas.
- **Personalização com `{{nome}}`:** captura o nome cedo e usa no resto ("{{nome}}, o que espera alcançar?").
- **Ramificação:** a resposta muda a próxima etapa (dor no joelho → tela "vamos te ajudar com o joelho").
- **Diagnóstico numérico:** altura/peso/idade → IMC com alerta ("seu IMC é sobrepeso") = urgência com cara de saúde.
- **Opções com imagem** e barra de progresso.

---

## FASE 1 — Entrada + segmentação (etapa 1)
**Função:** headline de promessa + segmentar (baixa fricção, começa clicando).
- **Promessa:** `{promessa} em {tempo}` — ex.: "Plano de 21 dias pra deixar o corpo durinho e dar adeus à flacidez 💪".
- **Segmentação:** `Escolha sua {faixa etária / segmento}:` (opções com imagem, auto-advance).
- Microcopy de consentimento (termos/privacidade/CNPJ) no rodapé da 1ª tela.

## FASE 2 — Prova social + mecanismo (etapa 2)
**Função:** credibilidade antes de pedir esforço.
- `+{número} {avatar} já {resultado} com nosso {nome do mecanismo}.` — ex.: "+20 mil mulheres depois dos 40 já tonificaram o corpo com nosso protocolo de Reativação Muscular."
- Botão `CONTINUAR`.

## FASE 3 — Micro-compromisso + educação do mecanismo (etapas 3–5)
**Função:** primeiro "sim" fácil + ensinar por que o método funciona (ramifica pela resposta).
- Pergunta: `Você já experimentou {mecanismo} antes?` (Sim/Não).
- Tela de explicação do mecanismo: `O {mecanismo} é {benefício}, trabalha {áreas}, em casa, sem equipamento.`

## FASE 4 — Captura de nome + qualificação (etapas 6–7)
**Função:** personalizar o resto do quiz.
- Qualificador demográfico (ex.: `Você está na menopausa?`).
- `Qual o seu nome?` → campo `{{nome}}`.

## FASE 5 — Objetivo / desejo (etapa 8)
**Função:** a pessoa declara o que quer (vira munição da oferta).
- `{{nome}}, o que mais espera alcançar? escolha todos que se aplicam:` (multi-select).
- Opções = os benefícios do produto (tonificar, eliminar barriga, reduzir stress…).

## FASE 6 — Auto-diagnóstico do corpo (etapas 9–13)
**Função:** fazer a pessoa admitir o estado atual vs. desejado (gap = dor).
- `De que forma descreveria seu físico?` · `Qual corpo você deseja?` · `Como seu peso muda?` · `Última vez que ficou feliz com o corpo?` · `Principais áreas pra mudar` (multi).

## FASE 7 — Dor/objeção + reversão (etapas 14–17)
**Função:** trazer a objeção física e já resolvê-la (ramifica por área de dor).
- `Você sente desconforto em alguma parte do corpo?`
- Ramifica: `Nós iremos te ajudar! 😃 exercícios de baixo impacto pra {área} — {benefício cotidiano}.` (quebra "exercício vai me machucar").

## FASE 8 — Estilo de vida (etapas 18–30)
**Função:** aprofundar o diagnóstico + achar culpados externos (não-culpa).
- Atividade física, rotina de trabalho, dia típico, energia, água, sono, horários das refeições, dieta, maus hábitos.
- `Algum destes eventos te deixou {estado negativo} nos últimos anos?` (menopausa, gravidez, etc. = "a culpa não é sua").

## FASE 9 — Dados corporais + IMC (etapas 31–35)
**Função:** diagnóstico numérico = urgência com autoridade de "saúde".
- `Sua altura` / `Seu peso atual` / `Meta de peso` / `Sua idade` (inputs).
- Alertas de IMC calculado: `🚨 Seu IMC é considerado {sobrepeso/obesidade}… usaremos seu índice pra personalizar o desafio.`

## FASE 10 — Motivação / ancoragem emocional (etapa 36)
- `Tem alguma ocasião especial pra qual quer {resultado}?` (férias, casamento, praia…) — dá um "porquê" com prazo.

## FASE 11 — Loading + construção de expectativa (etapas 37–40)
**Função:** teatro do "montando seu plano" + prova social.
- `Analisando seu perfil…` · `Protocolo quase pronto! 💪 de acordo com suas respostas…` · carrossel de transformações · `Milhares de mulheres transformadas`.

## FASE 12 — Personalização final (etapas 39, 41)
- `Quantos dias por semana quer treinar?` (compromisso de execução).
- `{{nome}}, o seu {produto} está pronto!` + alerta do início da transformação.

## FASE 13 — Oferta / página de vendas (etapa 42)
**Função:** fechar. É a mini-página de vendas no fim do quiz.
- Headline: `{{nome}}, o seu {produto} está pronto!`
- **Preço com ancoragem:** `de ~~R${valor cheio}~~ por R${preço}` · `ou {N}x R${parcela}` · `Não é assinatura, você paga uma única vez`.
- **Stack — "O que você recebe":** lista ✅ (protocolo, treinos, bônus, plano alimentar…).
- **Bônus/tempo de acesso:** `🎁 ACESSO POR {período}`.
- **Garantia:** `GARANTIA INCONDICIONAL DE {N} DIAS — o risco é todo nosso.`
- **Prova social** (depoimentos) + **CTA repetido** com variações de desejo (`QUERO ELIMINAR A FLACIDEZ`, `QUERO FICAR DURINHA!`).

---

## Variáveis a preencher
`{promessa}` · `{tempo}` · `{faixa etária/segmento}` · `{avatar}` · `{número de prova}` ·
`{nome do mecanismo}` · `{{nome}}` · `{áreas do corpo}` · `{áreas de dor}` ·
`{eventos gatilho}` · `{ocasião}` · `{produto}` · `{valor cheio}` · `{preço}` ·
`{parcela}` · `{stack de entregáveis}` · `{bônus}` · `{período de acesso}` · `{garantia}`.

## Como mapeia no brief do plugin
- Promessa (fase 1) + mecanismo (fase 3) → **ângulo primário** + **UMS**.
- Fases 5–8 (objetivo, gap, dor, culpados) → **personas** (dor nº1, desejo, objeção, custo da inação) — as **opções** viram VoC pronta.
- IMC/diagnóstico (fase 9) → **prova/likelihood** da value equation.
- Oferta (fase 13: preço, stack, garantia, ancoragem) → **design da oferta** (Hormozi).
- CTAs por desejo (fase 13) → variações de **hook/ângulo** pros criativos.

> **Ética:** o modelo usa alerta de IMC e "diagnóstico" — no nicho Douravita 55+,
> manter compliance: sem diagnóstico médico, sem cura, sem medo (queda), framing
> de vitalidade. Reaproveitar a **mecânica**, não os claims que furam compliance.
