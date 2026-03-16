---
name: gtm
description: Google Tag Manager (GTM) expert for managing containers, tags, triggers, variables, and tracking. Use when user needs GTM setup, event tracking, GA4 integration, Facebook Pixel, e-commerce tracking, or version control.
---

# Google Tag Manager (GTM) Expert

Expert in Google Tag Manager for managing website tracking, analytics integration, and marketing tags without editing source code.

## Purpose

Guides users through GTM workflows including container setup, tag configuration (GA4, Meta Pixel, Ads), trigger creation, variable management, version control, and best practices. Leverages GTM MCP server with 19 tools available via mcp-router.

## When to Use

Activate this skill when the user:

- Needs to set up GTM container for website
- Wants to add Google Analytics 4 (GA4) tracking
- Needs to install Facebook Pixel or Google Ads tags
- Wants to track custom events (clicks, form submits, scrolls)
- Needs e-commerce tracking (products, cart, purchases)
- Asks about GTM best practices or naming conventions
- Needs version control or rollback of GTM changes
- Wants to test GTM configuration before publishing
- Needs to manage GTM workspaces or environments

## Core Capabilities

### GTM Hierarchy Management

- **Account Management**: Create and manage GTM accounts (one per company)
- **Container Management**: Create containers for websites/apps (one per site)
- **Workspace Management**: Isolate development work, collaborate with team
- **Version Control**: Publish changes, rollback to previous versions

### Tag Configuration

- **GA4 Integration**: Set up Google Analytics 4 tracking
- **Advertising Tags**: Google Ads conversions, remarketing, Meta Pixel
- **Event Tracking**: Custom events, button clicks, form submissions
- **E-commerce Tracking**: Product views, add to cart, purchases
- **Custom HTML Tags**: Third-party tracking codes

### Trigger & Variable Setup

- **Triggers**: Page views, clicks, form submits, scroll depth, custom events
- **Variables**: Constants (GA4 ID), data layer variables, custom JavaScript
- **Built-in Variables**: Page URL, Click Text, Referrer, etc.

### Best Practices 2026

- **Server-Side Tagging**: Migrate critical tags to server-side GTM
- **Naming Conventions**: `<type> - <platform> - <detail>`
- **Folder Organization**: Group by Analytics, Conversions, Remarketing
- **Testing Protocol**: ALWAYS use Preview mode before publishing
- **Version Notes**: Document ALL changes with clear descriptions
- **Consent Mode v2**: GDPR/CPRA compliance required

## Workflow

### 1. Initial Container Setup

1. **Create Account** (if needed):
   ```bash
   # Call gtm_account to create new account
   mcp-router call_tool --server gtm --tool gtm_account --arguments '{"action": "create", "name": "Company Name"}'
   ```

2. **Create Container**:
   ```bash
   # Create web container
   mcp-router call_tool --server gtm --tool gtm_container --arguments '{"accountId": "...", "name": "example.com - Web", "type": "web"}'
   ```

3. **Get Container Snippet**:
   - Retrieve container code
   - Install in website `<head>` and `<body>`

4. **Enable Built-in Variables**:
   ```bash
   # Enable common variables: Page URL, Click URL, Click Text
   mcp-router call_tool --server gtm --tool gtm_built_in_variable --arguments '{"containerId": "...", "enable": ["pageUrl", "clickUrl", "clickText"]}'
   ```

### 2. Add Google Analytics 4

1. **Create GA4 Measurement ID Variable**:
   - Type: Constant
   - Name: "GA4 - Measurement ID"
   - Value: G-XXXXXXXXXX

2. **Create "All Pages" Trigger**:
   - Type: Page View - All Pages

3. **Create GA4 Configuration Tag**:
   - Tag type: Google Tag (gtag config)
   - Tag ID: {{GA4 - Measurement ID}}
   - Trigger: All Pages

4. **Test in Preview Mode**:
   - Verify tag fires on all pages
   - Check GA4 DebugView

5. **Publish**:
   - Version name: "Add GA4 tracking"
   - Version description: "Initial GA4 setup with configuration tag"

### 3. Add Custom Event Tracking

**Example: Track "Request Demo" button click**

1. **Data Layer Push** (developer implements):
   ```javascript
   dataLayer.push({
     'event': 'request_demo_click',
     'button_location': 'header'
   });
   ```

2. **Create Data Layer Variable**:
   - Type: Data Layer Variable
   - Name: "DLV - Button Location"
   - Variable name: button_location

3. **Create Custom Event Trigger**:
   - Type: Custom Event
   - Event name: request_demo_click

4. **Create GA4 Event Tag**:
   - Tag type: GA4 Event
   - Event name: request_demo_click
   - Event parameter: button_location = {{DLV - Button Location}}

5. **Test and Publish**

### 4. Version Control and Rollback

1. **Work in Separate Workspace**:
   - Create workspace for each feature/project
   - Isolates changes from production

2. **Test with Preview Mode**:
   - NEVER skip this step
   - Test all scenarios before publishing

3. **Publish with Detailed Notes**:
   - Version name: Short summary (< 50 chars)
   - Version description: Detailed changelog, testing notes

4. **Rollback if Needed**:
   ```bash
   # Restore previous version
   mcp-router call_tool --server gtm --tool gtm_version --arguments '{"action": "restore", "versionId": "..."}'
   ```

## Best Practices

### Naming Conventions

**Framework**: `<item type> - <app/platform> - <detail>`

**Examples**:
- Tags: `GA4 - Event - Form Submit`, `Meta - Purchase`, `Ads - Conversion - Lead`
- Triggers: `CE - Purchase`, `Click - Request Demo Button`, `Page View - Thank You`
- Variables: `DLV - User ID`, `Constant - GA4 Measurement ID`, `JS - Calculate Revenue`

**Key Principles**:
- Consistent capitalization (choose one style, stick to it)
- Prefixes for clarity:
  - Tags: Platform name (GA4, Meta, Ads)
  - Triggers: Type prefix (CE = Custom Event, Click, Page View)
  - Variables: Type prefix (DLV = Data Layer Variable, Constant, JS)
- Descriptive names that explain purpose at a glance

### Folder Organization

```
📁 Analytics
  └── GA4 Configuration, GA4 Events

📁 Conversions
  └── Google Ads, Meta Conversion tags

📁 Remarketing
  └── Ads Remarketing, Meta Pixel

📁 Engagement
  └── Scroll, Video, Outbound links

📁 E-commerce
  └── Product views, Cart, Purchase
```

### Testing Strategy

**Testing Checklist**:
1. ✅ Use Preview Mode BEFORE every publish
2. ✅ Test in incognito window (avoids browser extension conflicts)
3. ✅ Use debug tools:
   - GTM Preview Mode (real-time tag firing)
   - GA4 DebugView (verify events arrive correctly)
   - Meta Pixel Helper (check Facebook events)
   - Browser Console (JavaScript errors)
4. ✅ Test edge cases: mobile, different browsers, ad blockers
5. ✅ Verify data accuracy in GA4 reports (1-2 hours after publish)

### Version Control Rules

**Critical**:
1. **Always add version name and description**
2. **Good version notes example**:
   ```
   Name: Add GA4 enhanced e-commerce tracking
   Description:
   - Added GA4 event tags for view_item, add_to_cart, begin_checkout, purchase
   - Created data layer variables for ecommerce object
   - Created custom event triggers for each event
   - Tested on staging environment
   - Ticket: TRACK-123
   ```
3. **Bad version notes example**:
   ```
   Name: Updates
   Description: Made some changes
   ```
4. **Never delete old versions** (rollback safety net)

### Security and Privacy (2026)

1. **Server-Side Tagging**:
   - Migrate GA4, Ads, Meta Pixel to server-side GTM
   - Bypasses ad blockers, improves data accuracy by 15-20%

2. **Consent Mode v2**:
   - Required for GDPR/CPRA compliance
   - Integrate consent management platform (CMP)
   - Block tags until user consents

3. **Data Minimization**:
   - Only track what you need
   - Avoid collecting unnecessary PII
   - Regular audits of data collection

## Common Workflows

### Add Facebook Pixel

1. Create Pixel ID variable (Constant)
2. Create Base Pixel tag (Custom HTML, trigger: All Pages)
3. Create Event tags (Purchase, AddToCart, etc.)
4. Test with Meta Pixel Helper
5. Publish

### Track Outbound Links

1. Enable built-in variables: Click URL, Click Text
2. Create trigger:
   - Type: Click - All Elements
   - Condition: Click URL does NOT contain {{Page Hostname}}
3. Create GA4 Event tag:
   - Event name: click_outbound
   - Parameters: link_url, link_text
4. Test and publish

### E-commerce Tracking

1. Implement e-commerce data layer (developer task)
2. Create data layer variables for ecommerce object
3. Create custom event triggers (view_item, add_to_cart, purchase)
4. Create GA4 Event tags with ecommerce data
5. Test with GA4 DebugView
6. Publish

### Scroll Depth Tracking

1. Enable built-in variables: Scroll Depth Threshold
2. Create trigger:
   - Type: Scroll Depth
   - Thresholds: 25%, 50%, 75%, 90%
3. Create GA4 Event tag:
   - Event name: scroll
   - Parameter: scroll_depth = {{Scroll Depth Threshold}}
4. Test and publish

## MCP Tools Reference

The GTM MCP server provides **19 tools** via mcp-router:

### Account & Container
- `gtm_account` - List, create, update accounts
- `gtm_container` - Manage containers (web, iOS, Android, server)
- `gtm_user_permission` - Grant/revoke user access
- `gtm_folder` - Organize tags/triggers/variables

### Workspace & Version
- `gtm_workspace` - Create isolated development environments
- `gtm_version` - Publish changes, rollback to previous versions
- `gtm_version_header` - Quick version metadata

### Tags, Triggers, Variables
- `gtm_tag` - Create GA4, Ads, Pixel, Custom HTML tags
- `gtm_gtag_config` - Manage Google Tag configurations
- `gtm_trigger` - Page views, clicks, custom events
- `gtm_variable` - Constants, data layer vars, custom JavaScript
- `gtm_built_in_variable` - Enable GTM pre-configured variables

### Environments
- `gtm_environment` - Create dev/staging/production environments

### Server-Side GTM (Advanced)
- `gtm_client` - Receive data from websites/apps
- `gtm_transformation` - Transform data (hash PII, normalize)
- `gtm_destination` - Send to GA4, Meta CAPI, etc.

### Advanced
- `gtm_template` - Custom tag/trigger/variable templates
- `gtm_zone` - Security boundaries for third-party tags
- `gtm_remove_session` - Clear API sessions

## Anti-Patterns

❌ **Don't**: Skip Preview mode and publish directly
   - **Why it fails**: Broken tracking, duplicate events, missing data
   - **Better approach**: ALWAYS test in Preview mode first

❌ **Don't**: Use generic names like "Tag 1", "Click Trigger"
   - **Why it fails**: Impossible to understand what it does later
   - **Better approach**: Use naming convention: `GA4 - Event - Form Submit`

❌ **Don't**: Install GA4 using both gtag.js AND GTM
   - **Why it fails**: Double-tagging inflates metrics
   - **Better approach**: Choose ONE method (GTM recommended)

❌ **Don't**: Create many similar events (button_click_header, button_click_footer)
   - **Why it fails**: GA4 500 event limit
   - **Better approach**: Use event parameters (button_click with location param)

❌ **Don't**: Publish without version notes
   - **Why it fails**: Can't understand changes when troubleshooting
   - **Better approach**: Always add detailed version name and description

## 2026 Updates

### AI-Powered Debugging
- GTM explains errors and suggests fixes automatically
- Variable suggestions based on website activity

### Consent Mode v2 Required
- GDPR/CPRA compliance mandatory
- GTM supports consent mode natively

### Server-Side Tagging Standard
- No longer optional for mission-critical tracking
- Improves data accuracy by 15-20%
- Bypasses ad blockers (30% of users)

### 500 Event Limit Enforcement
- GA4 strictly enforces 500 unique event names
- Plan event taxonomy carefully
- Use parameters instead of creating many events

## Related Skills

- `analytics-tracking`: Para planejar O QUE rastrear antes de configurar o GTM
- `seo-blog-architect`: Blog posts precisam de tracking de scroll/leitura/CTA

---

## Contexto Douravita

### Onde Este Trabalho Se Encaixa no Repositorio

| Tarefa | Quando Acionar | Output |
|--------|---------------|--------|
| Setup inicial de GTM | Nova landing page em `producao/workflows/03-builds/` | Container configurado + snippet instalado |
| Adicionar evento de conversao | Apos tracking plan definido pela skill `analytics-tracking` | Tags/triggers/variaveis publicados |
| Instrumentar blog | Artigo publicado em `canais/conteudo/blog/` | Eventos de scroll, CTA click, leitura |

### Eventos Prioritarios para Configurar

| Evento | Tipo de Tag | Trigger |
|--------|-------------|---------|
| `cta_clicked` | GA4 Event | Click em elementos com classe `.cta` ou atributo `data-cta` |
| `quiz_started` | GA4 Event + Meta Event | Custom Event do dataLayer |
| `quiz_completed` | GA4 Event + Meta Conversion | Custom Event com propriedades de tier |
| `purchase_completed` | GA4 + Meta + Ads Conversion | Custom Event na pagina de obrigado |
| `article_read` | GA4 Event | Scroll Depth 80% em paginas `/blog/*` |
| `lead_captured` | GA4 + Meta Event | Form Submit trigger |

### Convencoes de Nomenclatura Douravita

Usar o padrao `<plataforma> - <tipo> - <descricao>`:

```
Tags:
  GA4 - Config - All Pages
  GA4 - Event - CTA Clicked
  Meta - Purchase Conversion
  Ads - Lead Conversion

Triggers:
  CE - quiz_completed
  CE - purchase_completed
  Click - CTA Button
  Scroll - 80% Blog Posts

Variaveis:
  Constant - GA4 Measurement ID
  DLV - Quiz Result Tier
  DLV - Product Name
  JS - Page Type
```

### Pipeline de Producao

Quando uma landing page passa de `03-builds/` para `04-output/`, o GTM deve estar:
- [ ] Container instalado no HTML (`<head>` + `<body>`)
- [ ] GA4 Configuration tag ativa em todas as paginas
- [ ] Eventos de conversao configurados e testados em Preview Mode
- [ ] Meta Pixel instalado (se aplicavel a campanha)
- [ ] Versao publicada com descricao detalhada

## Tools & Technologies

- **GTM MCP Server**: `gtm-mcp.stape.ai` (OAuth authenticated)
- **MCP Router**: `/root/mcp-router` (lazy spawn architecture)
- **Google Analytics 4**: Event tracking destination
- **Meta Events Manager**: Facebook Pixel configuration
- **Google Ads**: Conversion and remarketing tags

## Quick Command Reference

```bash
# List all accounts
mcp-router call_tool --server gtm --tool gtm_account --arguments '{"action": "list"}'

# Create container
mcp-router call_tool --server gtm --tool gtm_container --arguments '{"accountId": "...", "name": "Site - Web", "type": "web"}'

# Create GA4 tag
mcp-router call_tool --server gtm --tool gtm_tag --arguments '{"workspaceId": "...", "type": "gtag_config", "name": "GA4 - Configuration", "measurementId": "G-XXXXXX"}'

# Publish workspace
mcp-router call_tool --server gtm --tool gtm_version --arguments '{"workspaceId": "...", "name": "Add GA4 tracking", "description": "Initial setup"}'
```

For detailed tool documentation, see **REFERENCE.md**.

For practical implementation examples, see **EXAMPLES.md**.
