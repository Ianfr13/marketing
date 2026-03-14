# Padrões Técnicos — Douravita

## Stack Atual

> **ATENÇÃO:** Confirme com o time técnico os detalhes específicos da infraestrutura Douravita. Este documento serve como padrão de referência.

---

## Landing Pages

### Tecnologia
- HTML/CSS/JS puro para landing pages simples e rápidas
- Ou framework leve (confirmar com time: Next.js, Astro, ou similar)
- Sem dependências desnecessárias — cada KB conta para velocidade mobile

### Performance
- **Meta:** < 3 segundos de carregamento em 3G (o avatar pode ter internet mais lenta)
- **Core Web Vitals:** LCP < 2.5s, FID < 100ms, CLS < 0.1
- Imagens em WebP sempre que possível
- Lazy loading para imagens abaixo da dobra
- CSS e JS minificados no build de produção

### Acessibilidade (Obrigatório — Avatar 55+)
- **Fonte mínima:** 16px para qualquer texto de conteúdo
- **Contraste:** WCAG AA mínimo (4.5:1 texto normal, 3:1 texto grande)
- **Botões:** Área de toque mínima 44x44px
- **Alt text:** Em todas as imagens
- **Formulários:** Labels visíveis (não só placeholder), mensagens de erro claras
- **Sem auto-play de vídeo com som**

### Mobile First
- Design começa em 375px (iPhone SE)
- Breakpoints: 375px → 768px → 1024px → 1280px
- Testar em mobile ANTES de testar em desktop

---

## Emails HTML

### Padrões
- Largura máxima: 600px
- Compatível com: Gmail, Outlook, Apple Mail (os mais usados pelo avatar)
- Inline CSS sempre — clientes de email não respeitam stylesheets externos
- Fontes web com fallback para fontes do sistema (Arial, Georgia)
- Font-size mínimo 14px no email (16px preferido)

### Testes Obrigatórios
- [ ] Gmail (desktop e mobile)
- [ ] Outlook 2016+
- [ ] Apple Mail
- [ ] Gmail app (iOS e Android)
- Usar Litmus ou Email on Acid para teste multi-cliente

---

## Ferramentas e Integrações

| Ferramenta | Uso | Status |
|------------|-----|--------|
| [Plataforma de e-mail] | Envio de newsletters e automações | Confirmar com time |
| [Plataforma de anúncios] | Facebook Ads, Instagram Ads | Confirmar com time |
| [CRM/Checkout] | Gestão de pedidos e clientes | Confirmar com time |
| Google Analytics 4 | Tracking de conversões | Confirmar com time |
| Facebook Pixel | Tracking de anúncios | Confirmar com time |

---

## Versionamento e Deploy

- Código-fonte em `producao/src/`
- Entregáveis finais em `producao/workflows/04-output/`
- Versionar com `v1`, `v2`, etc.
- Staging antes de produção — nunca direto para live sem teste

---

## Qualidade de Código

- HTML semântico (usar `<section>`, `<article>`, `<nav>` corretamente)
- CSS bem organizado e comentado para manutenção
- Sem inline styles excessivos (exceto em emails HTML)
- Comentários em código para partes complexas
- Sem código morto (CSS/JS não usado)
