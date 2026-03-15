# GTM MCP Tools Reference

Complete documentation for all 19 Google Tag Manager MCP tools available via mcp-router.

## Table of Contents

- [Account & Container Management](#account--container-management)
  - [gtm_account](#gtm_account)
  - [gtm_container](#gtm_container)
  - [gtm_user_permission](#gtm_user_permission)
  - [gtm_folder](#gtm_folder)
- [Workspace & Version Control](#workspace--version-control)
  - [gtm_workspace](#gtm_workspace)
  - [gtm_version](#gtm_version)
  - [gtm_version_header](#gtm_version_header)
- [Tags, Triggers & Variables](#tags-triggers--variables)
  - [gtm_tag](#gtm_tag)
  - [gtm_gtag_config](#gtm_gtag_config)
  - [gtm_trigger](#gtm_trigger)
  - [gtm_variable](#gtm_variable)
  - [gtm_built_in_variable](#gtm_built_in_variable)
- [Environments](#environments)
  - [gtm_environment](#gtm_environment)
- [Server-Side GTM](#server-side-gtm)
  - [gtm_client](#gtm_client)
  - [gtm_transformation](#gtm_transformation)
  - [gtm_destination](#gtm_destination)
- [Advanced Features](#advanced-features)
  - [gtm_template](#gtm_template)
  - [gtm_zone](#gtm_zone)
- [Session Management](#session-management)
  - [gtm_remove_session](#gtm_remove_session)

---

## Account & Container Management

### gtm_account

Manage GTM accounts (top-level organizational unit, typically one per company).

**Purpose**: Create, list, update, or get GTM accounts.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | - | List all GTM accounts you have access to |
| `get` | `accountId` | Get details of a specific account |
| `create` | `name` | Create a new GTM account |
| `update` | `accountId`, `name` | Update account name |

**Examples**:

```bash
# List all accounts
mcp-router call_tool --server gtm --tool gtm_account \
  --arguments '{"action": "list"}'

# Get specific account
mcp-router call_tool --server gtm --tool gtm_account \
  --arguments '{"action": "get", "accountId": "123456"}'

# Create new account
mcp-router call_tool --server gtm --tool gtm_account \
  --arguments '{"action": "create", "name": "Acme Corporation"}'

# Update account name
mcp-router call_tool --server gtm --tool gtm_account \
  --arguments '{"action": "update", "accountId": "123456", "name": "Acme Corp (Rebranded)"}'
```

**Returns**:
- `list`: Array of accounts with `accountId`, `name`, `path`
- `get`: Single account object
- `create`: Newly created account object
- `update`: Updated account object

**Best Practices**:
- One account per company/organization
- Use descriptive names (company legal name)
- Don't create multiple accounts for the same organization

---

### gtm_container

Manage GTM containers (one per website or mobile app).

**Purpose**: Create, list, update, or get GTM containers within an account.

**Container Types**:
- `web` - Web container (JavaScript)
- `ios` - iOS app container
- `android` - Android app container
- `server` - Server-side GTM container

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `accountId` | List all containers in an account |
| `get` | `containerId` | Get container details |
| `create` | `accountId`, `name`, `type` | Create new container |
| `update` | `containerId`, `name` | Update container name |

**Examples**:

```bash
# List containers in account
mcp-router call_tool --server gtm --tool gtm_container \
  --arguments '{"action": "list", "accountId": "123456"}'

# Get container details
mcp-router call_tool --server gtm --tool gtm_container \
  --arguments '{"action": "get", "containerId": "GTM-XXXXXX"}'

# Create web container
mcp-router call_tool --server gtm --tool gtm_container \
  --arguments '{
    "action": "create",
    "accountId": "123456",
    "name": "example.com - Web",
    "type": "web"
  }'

# Create server-side container
mcp-router call_tool --server gtm --tool gtm_container \
  --arguments '{
    "action": "create",
    "accountId": "123456",
    "name": "Server-Side Container",
    "type": "server"
  }'
```

**Returns**:
- Container object with `containerId`, `publicId` (GTM-XXXXXX), `name`, `type`
- `publicId` is what you see in the GTM UI (e.g., GTM-ABC123)

**Naming Convention**:
- Format: `{domain} - {type}`
- Examples: `example.com - Web`, `example.com - iOS`, `Server-Side Container`

**Best Practices**:
- One container per website/app
- Include domain/app name in container name
- Use server-side container for enhanced tracking (2026 best practice)

---

### gtm_user_permission

Grant or revoke user access to GTM accounts and containers.

**Purpose**: Manage user permissions for collaboration.

**Permission Levels**:
- `read` - View only
- `edit` - Create and edit (cannot publish)
- `publish` - Full access (edit and publish)
- `admin` - Account administrator

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `accountId` or `containerId` | List all user permissions |
| `create` | `accountId`/`containerId`, `emailAddress`, `access` | Grant user access |
| `update` | `permissionId`, `access` | Update permission level |
| `delete` | `permissionId` | Revoke user access |

**Examples**:

```bash
# List account-level permissions
mcp-router call_tool --server gtm --tool gtm_user_permission \
  --arguments '{"action": "list", "accountId": "123456"}'

# Grant container edit access
mcp-router call_tool --server gtm --tool gtm_user_permission \
  --arguments '{
    "action": "create",
    "containerId": "GTM-XXXXXX",
    "emailAddress": "developer@example.com",
    "access": "edit"
  }'

# Upgrade to publish access
mcp-router call_tool --server gtm --tool gtm_user_permission \
  --arguments '{
    "action": "update",
    "permissionId": "987654",
    "access": "publish"
  }'

# Revoke access
mcp-router call_tool --server gtm --tool gtm_user_permission \
  --arguments '{"action": "delete", "permissionId": "987654"}'
```

**Access Levels Guide**:
- **Read**: External stakeholders, clients who want visibility
- **Edit**: Developers, marketers who configure tags
- **Publish**: Senior marketers, lead developers
- **Admin**: GTM administrators, account owners

---

### gtm_folder

Organize tags, triggers, and variables into folders for better management.

**Purpose**: Create folder structure to organize GTM entities.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all folders in workspace |
| `get` | `folderId` | Get folder details |
| `create` | `workspaceId`, `name` | Create new folder |
| `update` | `folderId`, `name` | Rename folder |
| `delete` | `folderId` | Delete folder (entities inside are NOT deleted) |

**Examples**:

```bash
# List folders
mcp-router call_tool --server gtm --tool gtm_folder \
  --arguments '{"action": "list", "workspaceId": "123"}'

# Create folder
mcp-router call_tool --server gtm --tool gtm_folder \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "name": "Analytics"
  }'

# Rename folder
mcp-router call_tool --server gtm --tool gtm_folder \
  --arguments '{
    "action": "update",
    "folderId": "456",
    "name": "Analytics (GA4)"
  }'
```

**Recommended Folder Structure**:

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

**Best Practices**:
- Group by business function, not by tag type
- Use consistent naming across containers
- Don't nest folders too deeply (GTM doesn't support subfolders)

---

## Workspace & Version Control

### gtm_workspace

Isolated development environment for making changes without affecting live container.

**Purpose**: Create separate workspaces for different features/projects to avoid conflicts.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `containerId` | List all workspaces |
| `get` | `workspaceId` | Get workspace details |
| `create` | `containerId`, `name`, `description` | Create new workspace |
| `update` | `workspaceId`, `name`, `description` | Update workspace metadata |
| `delete` | `workspaceId` | Delete workspace (unpublished changes are lost) |

**Examples**:

```bash
# List workspaces
mcp-router call_tool --server gtm --tool gtm_workspace \
  --arguments '{"action": "list", "containerId": "GTM-XXXXXX"}'

# Create workspace
mcp-router call_tool --server gtm --tool gtm_workspace \
  --arguments '{
    "action": "create",
    "containerId": "GTM-XXXXXX",
    "name": "Add GA4 Enhanced Ecommerce",
    "description": "Implementing GA4 ecommerce events: view_item, add_to_cart, purchase"
  }'

# Get workspace details
mcp-router call_tool --server gtm --tool gtm_workspace \
  --arguments '{"action": "get", "workspaceId": "123"}'

# Delete workspace (careful!)
mcp-router call_tool --server gtm --tool gtm_workspace \
  --arguments '{"action": "delete", "workspaceId": "123"}'
```

**Workspace Workflow**:

1. **Create workspace** for each feature/project
2. **Make changes** in isolated environment
3. **Test with Preview mode** before publishing
4. **Publish** when ready (creates version)
5. **Delete workspace** after publishing

**Best Practices**:
- One workspace per feature/ticket
- Use descriptive names: "Add GA4 Events", "Fix Conversion Tracking"
- Don't make unrelated changes in same workspace
- Delete workspaces after publishing to keep container clean

---

### gtm_version

Publish workspace changes and manage version history.

**Purpose**: Create immutable snapshots of container configuration. Every publish creates a new version.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `containerId` | List all published versions |
| `get` | `versionId` | Get version details and all entities |
| `publish` | `workspaceId`, `name`, `description` | Publish workspace as new version |
| `restore` | `versionId` | Rollback to previous version |
| `update` | `versionId`, `name`, `description` | Update version metadata (notes only) |

**Examples**:

```bash
# List versions
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{"action": "list", "containerId": "GTM-XXXXXX"}'

# Publish workspace
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{
    "action": "publish",
    "workspaceId": "123",
    "name": "Add GA4 enhanced ecommerce tracking",
    "description": "Added GA4 event tags for view_item, add_to_cart, begin_checkout, purchase. Created data layer variables for ecommerce object. Tested on staging environment. Ticket: TRACK-456"
  }'

# Get version details
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{"action": "get", "versionId": "42"}'

# Rollback to previous version
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{"action": "restore", "versionId": "41"}'

# Update version notes
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{
    "action": "update",
    "versionId": "42",
    "name": "Add GA4 enhanced ecommerce tracking",
    "description": "Added note: Fixed bug in purchase event on 2026-02-20"
  }'
```

**Version Naming Best Practices**:

✅ **Good version names**:
- "Add GA4 enhanced e-commerce tracking"
- "Fix conversion pixel firing twice"
- "Update consent mode to v2"

❌ **Bad version names**:
- "Updates"
- "Changes"
- "Tag modifications"

**Version Description Template**:

```
- Added: [what was added]
- Updated: [what was changed]
- Fixed: [what was fixed]
- Tested: [testing notes]
- Ticket: [JIRA/GitHub issue]
```

**Critical Rules**:
- ⚠️ **ALWAYS test in Preview mode before publishing**
- ⚠️ **NEVER publish without version notes**
- ⚠️ **NEVER delete old versions** (rollback safety net)

---

### gtm_version_header

Quick access to version metadata without fetching full version details.

**Purpose**: Get version summary (name, description, timestamp) without loading all tags/triggers/variables.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `containerId` | List version headers (faster than gtm_version list) |
| `get` | `versionId` | Get version header only |

**Examples**:

```bash
# List version headers (lightweight)
mcp-router call_tool --server gtm --tool gtm_version_header \
  --arguments '{"action": "list", "containerId": "GTM-XXXXXX"}'

# Get single version header
mcp-router call_tool --server gtm --tool gtm_version_header \
  --arguments '{"action": "get", "versionId": "42"}'
```

**When to Use**:
- Displaying version history in UI (faster)
- Checking version names/descriptions
- Listing recent changes

**When NOT to Use**:
- Need full configuration (use `gtm_version` instead)
- Rolling back (use `gtm_version restore`)

---

## Tags, Triggers & Variables

### gtm_tag

Create and manage tags (code snippets that execute on your website).

**Purpose**: Tags send data to third-party platforms (GA4, Meta Pixel, Google Ads).

**Common Tag Types**:
- `gtag_config` - Google Tag (GA4 configuration)
- `google_analytics_ga4_event` - GA4 Event
- `html` - Custom HTML
- `google_ads_conversion` - Google Ads conversion
- `google_ads_remarketing` - Google Ads remarketing
- `facebook_pixel` - Meta Pixel

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all tags in workspace |
| `get` | `tagId` | Get tag configuration |
| `create` | `workspaceId`, `type`, `name`, `parameters`, `triggerIds` | Create new tag |
| `update` | `tagId`, `name`, `parameters`, `triggerIds` | Update tag |
| `delete` | `tagId` | Delete tag |

**Examples**:

```bash
# List tags
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{"action": "list", "workspaceId": "123"}'

# Create GA4 Configuration tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "gtag_config",
    "name": "GA4 - Configuration",
    "parameters": {
      "measurementId": "G-XXXXXXXXXX"
    },
    "triggerIds": ["2147479553"]
  }'

# Create GA4 Event tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Form Submit",
    "parameters": {
      "eventName": "form_submit",
      "eventParameters": {
        "form_name": "{{Form Name}}",
        "form_id": "{{Form ID}}"
      }
    },
    "triggerIds": ["456"]
  }'

# Create Custom HTML tag (Facebook Pixel)
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "html",
    "name": "Meta - Base Pixel",
    "parameters": {
      "html": "<!-- Facebook Pixel Code -->\n<script>\n!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version=\"2.0\";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,\"script\",\"https://connect.facebook.net/en_US/fbevents.js\");fbq(\"init\",\"YOUR_PIXEL_ID\");fbq(\"track\",\"PageView\");\n</script>"
    },
    "triggerIds": ["2147479553"]
  }'

# Update tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "update",
    "tagId": "789",
    "name": "GA4 - Event - Form Submit (Updated)",
    "parameters": {
      "eventName": "form_submit",
      "eventParameters": {
        "form_name": "{{Form Name}}",
        "form_id": "{{Form ID}}",
        "form_destination": "{{Page Path}}"
      }
    }
  }'
```

**Tag Naming Convention**:
- Format: `{Platform} - {Type} - {Detail}`
- Examples:
  - `GA4 - Configuration`
  - `GA4 - Event - Form Submit`
  - `Meta - Purchase`
  - `Ads - Conversion - Lead`

**Built-in Trigger IDs**:
- `2147479553` - All Pages (Initialization)
- `2147479573` - DOM Ready
- `2147479583` - Window Loaded

---

### gtm_gtag_config

Manage Google Tag configurations (GA4 measurement ID, Google Ads conversion ID).

**Purpose**: Configure Google properties (GA4, Google Ads) in GTM.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all Google Tag configs |
| `create` | `workspaceId`, `name`, `tagId` (G-XXXXXX or AW-XXXXXX) | Create gtag config |
| `update` | `gtagConfigId`, `name`, `parameters` | Update config |
| `delete` | `gtagConfigId` | Delete gtag config |

**Examples**:

```bash
# Create GA4 gtag config
mcp-router call_tool --server gtm --tool gtm_gtag_config \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "name": "GA4 - Measurement ID",
    "tagId": "G-XXXXXXXXXX",
    "parameters": {
      "send_page_view": true,
      "cookie_domain": "auto"
    }
  }'

# Create Google Ads gtag config
mcp-router call_tool --server gtm --tool gtm_gtag_config \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "name": "Google Ads - Conversion ID",
    "tagId": "AW-123456789"
  }'
```

**Common Parameters**:
- `send_page_view`: Automatically send page views (GA4)
- `cookie_domain`: Cookie domain setting (usually "auto")
- `cookie_flags`: Cookie flags for security (e.g., "SameSite=None;Secure")

---

### gtm_trigger

Define when tags should fire (page views, clicks, form submits, custom events).

**Purpose**: Control tag firing conditions.

**Common Trigger Types**:
- `pageview` - Page view
- `dom_ready` - DOM Ready
- `window_loaded` - Window Loaded
- `click` - Click - All Elements
- `link_click` - Click - Just Links
- `form_submit` - Form Submission
- `custom_event` - Custom Event (data layer)
- `scroll_depth` - Scroll Depth
- `video` - YouTube Video
- `timer` - Timer

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all triggers |
| `get` | `triggerId` | Get trigger configuration |
| `create` | `workspaceId`, `type`, `name`, `filters` | Create trigger |
| `update` | `triggerId`, `name`, `filters` | Update trigger |
| `delete` | `triggerId` | Delete trigger |

**Examples**:

```bash
# Create "All Pages" trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "pageview",
    "name": "Page View - All Pages"
  }'

# Create custom event trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "custom_event",
    "name": "CE - Purchase",
    "filters": [{
      "type": "equals",
      "parameter": "event",
      "value": "purchase"
    }]
  }'

# Create click trigger with filter
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "click",
    "name": "Click - Request Demo Button",
    "filters": [{
      "type": "equals",
      "parameter": "{{Click Element}}",
      "value": "button.request-demo"
    }]
  }'

# Create form submit trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "form_submit",
    "name": "Form - Newsletter Signup",
    "filters": [{
      "type": "equals",
      "parameter": "{{Form ID}}",
      "value": "newsletter-form"
    }]
  }'

# Create scroll depth trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "scroll_depth",
    "name": "Scroll - 25%, 50%, 75%, 90%",
    "parameters": {
      "percentages": "25,50,75,90"
    }
  }'
```

**Trigger Naming Convention**:
- Format: `{Type} - {Detail}`
- Prefixes: CE (Custom Event), Click, Page View, Form
- Examples:
  - `CE - Purchase`
  - `Click - Request Demo Button`
  - `Page View - Thank You`
  - `Form - Newsletter Signup`

**Filter Operators**:
- `equals` - Exact match
- `contains` - Substring match
- `starts_with` - Starts with
- `ends_with` - Ends with
- `matches_regex` - Regex pattern
- `greater_than` / `less_than` - Numeric comparison

---

### gtm_variable

Store and retrieve values for use in tags, triggers, and variables.

**Purpose**: Variables hold data like user IDs, measurement IDs, data layer values, or custom JavaScript output.

**Common Variable Types**:
- `constant` - Constant value (e.g., GA4 Measurement ID)
- `data_layer_variable` - Read from data layer
- `javascript` - Custom JavaScript function
- `auto_event_variable` - Click element, form ID, etc.
- `url` - Page URL components
- `referrer` - HTTP referrer
- `random_number` - Random number
- `1st_party_cookie` - Cookie value

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all variables |
| `get` | `variableId` | Get variable configuration |
| `create` | `workspaceId`, `type`, `name`, `parameters` | Create variable |
| `update` | `variableId`, `name`, `parameters` | Update variable |
| `delete` | `variableId` | Delete variable |

**Examples**:

```bash
# Create constant variable (GA4 Measurement ID)
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "constant",
    "name": "Constant - GA4 Measurement ID",
    "parameters": {
      "value": "G-XXXXXXXXXX"
    }
  }'

# Create data layer variable
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "data_layer_variable",
    "name": "DLV - User ID",
    "parameters": {
      "dataLayerVariableName": "userId"
    }
  }'

# Create custom JavaScript variable
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "javascript",
    "name": "JS - Calculate Revenue",
    "parameters": {
      "javascript": "function() { var price = {{DLV - Product Price}}; var quantity = {{DLV - Quantity}}; return price * quantity; }"
    }
  }'

# Create URL variable (extract query parameter)
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "url",
    "name": "URL - UTM Source",
    "parameters": {
      "component": "query",
      "queryKey": "utm_source"
    }
  }'

# Create 1st-party cookie variable
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "1st_party_cookie",
    "name": "Cookie - Session ID",
    "parameters": {
      "cookieName": "session_id"
    }
  }'
```

**Variable Naming Convention**:
- Format: `{Type} - {Detail}`
- Prefixes:
  - `Constant` - Static values
  - `DLV` - Data Layer Variable
  - `JS` - JavaScript variable
  - `URL` - URL component
  - `Cookie` - Cookie value
- Examples:
  - `Constant - GA4 Measurement ID`
  - `DLV - User ID`
  - `JS - Calculate Revenue`
  - `URL - UTM Source`

---

### gtm_built_in_variable

Enable GTM's pre-configured variables (Page URL, Click Text, Form ID, etc.).

**Purpose**: Activate built-in variables instead of creating custom ones.

**Common Built-in Variables**:
- `pageUrl` - Page URL
- `pageHostname` - Page Hostname
- `pagePath` - Page Path
- `clickElement` - Click Element
- `clickClasses` - Click Classes
- `clickId` - Click ID
- `clickUrl` - Click URL
- `clickText` - Click Text
- `formElement` - Form Element
- `formId` - Form ID
- `formClasses` - Form Classes
- `referrer` - Referrer

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `containerId` | List all built-in variables (enabled and disabled) |
| `enable` | `containerId`, `variableTypes` (array) | Enable built-in variables |
| `disable` | `containerId`, `variableTypes` (array) | Disable built-in variables |

**Examples**:

```bash
# List built-in variables
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{"action": "list", "containerId": "GTM-XXXXXX"}'

# Enable common variables
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{
    "action": "enable",
    "containerId": "GTM-XXXXXX",
    "variableTypes": ["pageUrl", "clickUrl", "clickText", "formId"]
  }'

# Disable variables
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{
    "action": "disable",
    "containerId": "GTM-XXXXXX",
    "variableTypes": ["referrer"]
  }'
```

**Recommended to Enable**:
- Page: `pageUrl`, `pageHostname`, `pagePath`
- Click: `clickElement`, `clickUrl`, `clickText`
- Form: `formElement`, `formId`
- Utility: `referrer`, `randomNumber`

**Best Practice**:
- Enable built-in variables instead of creating custom JavaScript variables
- Reduces maintenance and improves performance

---

## Environments

### gtm_environment

Create separate environments (dev, staging, production) with different container snippets.

**Purpose**: Test changes in non-production environments before going live.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `containerId` | List all environments |
| `get` | `environmentId` | Get environment details |
| `create` | `containerId`, `name`, `description` | Create new environment |
| `update` | `environmentId`, `name`, `description` | Update environment |
| `delete` | `environmentId` | Delete environment |

**Examples**:

```bash
# List environments
mcp-router call_tool --server gtm --tool gtm_environment \
  --arguments '{"action": "list", "containerId": "GTM-XXXXXX"}'

# Create staging environment
mcp-router call_tool --server gtm --tool gtm_environment \
  --arguments '{
    "action": "create",
    "containerId": "GTM-XXXXXX",
    "name": "Staging",
    "description": "Pre-production testing environment"
  }'

# Create development environment
mcp-router call_tool --server gtm --tool gtm_environment \
  --arguments '{
    "action": "create",
    "containerId": "GTM-XXXXXX",
    "name": "Development",
    "description": "Local development testing"
  }'
```

**Returns**:
- Environment snippet (different `gtm_auth` and `gtm_preview` parameters)

**Usage**:
```html
<!-- Staging GTM snippet -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl+'&gtm_auth=XXXXXX&gtm_preview=env-2&gtm_cookies_win=x';f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-XXXXXX');</script>
```

**Workflow**:
1. Create staging environment
2. Install staging snippet on staging website
3. Publish workspace to staging
4. Test thoroughly
5. Publish to production (Live environment)

**Best Practices**:
- Always test in staging before production
- Use same environment names across all containers
- Document environment URLs in GTM

---

## Server-Side GTM

### gtm_client

Receive data from websites/apps in server-side GTM.

**Purpose**: Server-side GTM clients receive HTTP requests from websites, parse them, and make data available to transformations/destinations.

**Common Client Types**:
- `gtag_client` - Receive data from Google Tag (gtag.js)
- `ga4_client` - Receive GA4 data
- `facebook_capi_client` - Receive Facebook Pixel data

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all clients |
| `get` | `clientId` | Get client configuration |
| `create` | `workspaceId`, `type`, `name` | Create client |
| `update` | `clientId`, `name`, `parameters` | Update client |
| `delete` | `clientId` | Delete client |

**Examples**:

```bash
# Create GA4 client
mcp-router call_tool --server gtm --tool gtm_client \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "ga4_client",
    "name": "GA4 Client"
  }'
```

**Note**: Server-side GTM requires separate container (type: `server`) and infrastructure (Cloud Run, App Engine, or self-hosted).

---

### gtm_transformation

Transform data before sending to destinations (hash PII, normalize formats).

**Purpose**: Modify event data in server-side GTM for privacy, compliance, or normalization.

**Common Use Cases**:
- Hash email addresses (SHA-256)
- Normalize phone numbers
- Remove PII
- Enrich events with server-side data

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all transformations |
| `get` | `transformationId` | Get transformation configuration |
| `create` | `workspaceId`, `name`, `code` | Create transformation |
| `update` | `transformationId`, `name`, `code` | Update transformation |
| `delete` | `transformationId` | Delete transformation |

**Example**:

```bash
# Create email hashing transformation
mcp-router call_tool --server gtm --tool gtm_transformation \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "name": "Hash Email Address",
    "code": "const sha256 = require(\"crypto\").createHash(\"sha256\"); if (eventData.email) { eventData.email_hashed = sha256.update(eventData.email.toLowerCase()).digest(\"hex\"); delete eventData.email; }"
  }'
```

---

### gtm_destination

Send data from server-side GTM to third-party platforms.

**Purpose**: Route events to GA4, Meta CAPI, Google Ads, etc. from server-side GTM.

**Common Destination Types**:
- `google_analytics_ga4` - GA4
- `facebook_capi` - Facebook Conversions API
- `google_ads_conversion` - Google Ads

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all destinations |
| `get` | `destinationId` | Get destination configuration |
| `create` | `workspaceId`, `type`, `name`, `parameters` | Create destination |
| `update` | `destinationId`, `name`, `parameters` | Update destination |
| `delete` | `destinationId` | Delete destination |

**Example**:

```bash
# Create GA4 destination
mcp-router call_tool --server gtm --tool gtm_destination \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4",
    "name": "GA4 - Server-Side",
    "parameters": {
      "measurementId": "G-XXXXXXXXXX"
    }
  }'
```

---

## Advanced Features

### gtm_template

Create custom tag, trigger, or variable templates.

**Purpose**: Build reusable templates for complex configurations.

**Template Types**:
- `tag` - Custom tag template
- `variable` - Custom variable template
- `trigger` - Custom trigger template (rare)

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all templates |
| `get` | `templateId` | Get template code |
| `create` | `workspaceId`, `type`, `name`, `templateData` | Create template |
| `update` | `templateId`, `name`, `templateData` | Update template |
| `delete` | `templateId` | Delete template |

**Note**: Template creation requires advanced GTM knowledge. Most users should use Community Template Gallery in GTM UI.

---

### gtm_zone

Security boundaries for third-party tags.

**Purpose**: Restrict what third-party tags can do (prevent data theft, XSS).

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `list` | `workspaceId` | List all zones |
| `get` | `zoneId` | Get zone configuration |
| `create` | `workspaceId`, `name`, `restrictions` | Create zone |
| `update` | `zoneId`, `name`, `restrictions` | Update zone |
| `delete` | `zoneId` | Delete zone |

**Example**:

```bash
# Create zone to restrict third-party tags
mcp-router call_tool --server gtm --tool gtm_zone \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "name": "Third-Party Tag Zone",
    "restrictions": {
      "blockCookies": false,
      "blockLocalStorage": true,
      "blockXhr": true
    }
  }'
```

**Best Practice**: Use zones for untrusted third-party tags to prevent data leakage.

---

## Session Management

### gtm_remove_session

Clear API sessions (rarely needed).

**Purpose**: Reset OAuth sessions or clear cached credentials.

**Operations**:

| Action | Parameters | Description |
|--------|-----------|-------------|
| `remove` | - | Clear current GTM API session |

**Example**:

```bash
# Remove session
mcp-router call_tool --server gtm --tool gtm_remove_session \
  --arguments '{"action": "remove"}'
```

**When to Use**:
- OAuth token expired
- Switching Google accounts
- Troubleshooting authentication issues

---

## Tool Usage Patterns

### Typical Workflow

```bash
# 1. List accounts
mcp-router call_tool --server gtm --tool gtm_account \
  --arguments '{"action": "list"}'

# 2. Create container
mcp-router call_tool --server gtm --tool gtm_container \
  --arguments '{"action": "create", "accountId": "123", "name": "example.com", "type": "web"}'

# 3. Create workspace
mcp-router call_tool --server gtm --tool gtm_workspace \
  --arguments '{"action": "create", "containerId": "GTM-XXXXXX", "name": "Add GA4"}'

# 4. Enable built-in variables
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{"action": "enable", "containerId": "GTM-XXXXXX", "variableTypes": ["pageUrl", "clickUrl"]}'

# 5. Create variable
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{"action": "create", "workspaceId": "123", "type": "constant", "name": "GA4 ID", "parameters": {"value": "G-XXX"}}'

# 6. Create trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{"action": "create", "workspaceId": "123", "type": "pageview", "name": "All Pages"}'

# 7. Create tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{"action": "create", "workspaceId": "123", "type": "gtag_config", "name": "GA4 Config", "parameters": {"measurementId": "{{GA4 ID}}"}, "triggerIds": ["456"]}'

# 8. Publish
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{"action": "publish", "workspaceId": "123", "name": "Initial GA4 setup", "description": "Added GA4 configuration tag"}'
```

---

## Error Handling

### Common Errors

**Invalid accountId**:
```json
{
  "error": "Account not found or access denied",
  "code": 404
}
```
**Solution**: Verify account ID, ensure you have access

**Missing required field**:
```json
{
  "error": "Required field 'accountId' is missing",
  "code": -32602
}
```
**Solution**: Provide all required parameters

**Workspace has unpublished changes**:
```json
{
  "error": "Cannot delete workspace with unpublished changes",
  "code": 400
}
```
**Solution**: Publish or discard changes before deleting workspace

**Version not found**:
```json
{
  "error": "Version not found",
  "code": 404
}
```
**Solution**: Verify version ID exists

---

## Best Practices Summary

1. **Always use workspaces** - Never edit Live version directly
2. **Test in Preview mode** - NEVER publish without testing
3. **Write version notes** - Future you will thank you
4. **Use naming conventions** - Consistency is key
5. **Enable built-in variables** - Don't reinvent the wheel
6. **Organize with folders** - Group by business function
7. **Grant least-privilege access** - Start with View, upgrade as needed
8. **Use environments** - Test in staging before production
9. **Never delete versions** - You might need to rollback
10. **Document changes** - Add descriptions to workspaces and versions

---

## Related Documentation

- [SKILL.md](SKILL.md) - Main GTM skill instructions and workflows
- [EXAMPLES.md](EXAMPLES.md) - Practical implementation examples
- [GTM API Official Docs](https://developers.google.com/tag-platform/tag-manager/api/v2)
