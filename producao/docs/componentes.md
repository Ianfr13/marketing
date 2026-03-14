# Componentes — Douravita

## O Que É Este Doc

Referência de componentes reutilizáveis para landing pages e peças de marketing da Douravita. Carregue este doc ao construir (Stage 03). Não precisa carregar no Stage de spec.

---

## Componentes de Conversão

### Hero Section
**Quando usar:** Topo de toda landing page de vendas.
**Elementos obrigatórios:**
- Headline principal (dor ou promessa)
- Subheadline (especificidade ou prova)
- Imagem ou vídeo de hero (preferencialmente com pessoa do avatar)
- CTA botão principal
- Indicador de prova social (ex: "Mais de 10.000 pessoas já transformaram sua energia")

---

### Card de Depoimento
**Quando usar:** Seção de prova social em landing pages, posts de carrossel.
**Elementos:**
- Foto da pessoa (real, com rosto)
- Nome + idade + cidade
- Texto do depoimento (máximo 3-4 linhas no card)
- Resultado específico ("perdi 8cm de circunferência em 2 meses" > "emagreci")
- Estrelas (opcional)

**Regra:** Depoimentos DEVEM ter nome real + foto real. O avatar é desconfiado — depoimentos genéricos reforçam ceticismo.

---

### Bloco de Benefício
**Quando usar:** Seção de benefícios do produto.
**Estrutura:**
- Ícone simples (relacionado ao benefício)
- Título do benefício (benefício, não feature)
- Descrição de 1-2 linhas

**Exemplo correto:**
> ✓ **Mais energia para o dia inteiro**
> Sinta a diferença desde a primeira semana — para as atividades que mais importam para você.

**Exemplo errado:**
> ✓ **3g de creatina monohidratada**
> Contém composto de alta pureza certificado...

---

### Bloco de Garantia
**Quando usar:** Sempre. Em toda landing page de vendas. Destaque visual.
**Elementos:**
- Ícone ou badge de garantia (cadeado, escudo, ou similar)
- Prazo específico (ex: "30 dias")
- Condições simples e claras
- Instrução de como acionar

**Tom:** Remover o risco financeiro explicitamente. O avatar tem medo de perder dinheiro.

---

### FAQ Accordion
**Quando usar:** Seção de objeções em landing pages.
**Regra:** Cada FAQ item deve responder uma objeção real do avatar. Usar `docs/objecoes.md` como fonte.
**Perguntas padrão para Douravita:**
1. "Funciona mesmo para minha idade?"
2. "Posso tomar com meus medicamentos?"
3. "Em quanto tempo vou sentir resultado?"
4. "E se não funcionar para mim?"
5. "Como recebo meu produto?"

---

### Banner de Urgência / Escassez
**Quando usar:** Apenas em campanhas com urgência real (prazo ou estoque verdadeiro). Nunca urgência falsa.
**Elementos:**
- Countdown timer (se prazo de verdade)
- Mensagem clara do porquê da urgência
- CTA com ação clara

---

### Bloco de Prova Científica
**Quando usar:** Seção de credibilidade — após apresentar o produto.
**Elementos:**
- Nome do estudo/pesquisa (com ano)
- Dado principal em destaque (número em grande)
- Tradução em linguagem simples
- Logo de instituição parceira (se aplicável)

---

## Componentes de Conteúdo

### Header de Página
- Logo Douravita
- Menu simplificado (em landing pages: sem menu de navegação — mantenha o foco)
- Barra de progresso opcional para VSL

### Footer de Landing Page
- Links legais (Política de Privacidade, Termos)
- ANVISA e certificações
- Contato (WhatsApp / email de suporte)
- Copyright

---

## Checklist de QA Antes de 04-output

- [ ] Hero carrega em < 2s no mobile
- [ ] CTA principal visível sem scroll (above the fold) no mobile
- [ ] Depoimentos com foto e nome real
- [ ] Garantia destacada visualmente
- [ ] FAQ cobre as principais objeções
- [ ] Todos os botões/links funcionam
- [ ] Formulário testado (envio, mensagens de erro, confirmação)
- [ ] Font-size mínimo 16px em todo conteúdo
- [ ] Contraste aprovado em todos os textos
- [ ] Testado em iPhone SE (375px) e Android médio (360px)
