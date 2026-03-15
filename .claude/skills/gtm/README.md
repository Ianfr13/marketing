# GTM Skill - Google Tag Manager Expert

Complete skill for managing Google Tag Manager via MCP Router.

## Overview

This skill provides comprehensive guidance for GTM workflows including:
- Container setup and management
- Tag, trigger, and variable configuration
- GA4, Meta Pixel, and Google Ads integration
- Version control and rollback
- Best practices for 2026 (server-side tagging, Consent Mode v2)

## Files

```
gtm/
├── SKILL.md           Main skill instructions (379 lines)
├── REFERENCE.md       Complete MCP tools documentation (1089 lines)
├── EXAMPLES.md        8 practical implementation examples (883 lines)
├── README.md          This file
└── scripts/
    └── gtm_call.sh    Helper script for mcp-router calls
```

## Quick Start

### 1. Authentication

GTM requires OAuth authentication. Ensure OAuth flow is complete:

```bash
# Check if tokens exist
ls ~/.mcp-auth/mcp-remote-0.1.37/*tokens*

# If accessing from remote machine, use SSH tunnel for OAuth callback
ssh -L 10918:localhost:10918 root@SERVER_IP
```

See `/tmp/gtm-oauth-solution.md` for detailed OAuth setup.

### 2. List Available GTM Tools

```bash
# Via mcp-router
mcp-router call_tool --server gtm --tool gtm_account --arguments '{"action": "list"}'

# Via helper script
./scripts/gtm_call.sh list_accounts
```

### 3. Activate Skill

When user asks about GTM, the skill auto-activates. You can also manually invoke:

```bash
/gtm
```

## MCP Tools (19 Available)

### Account & Container
- `gtm_account` - Manage GTM accounts
- `gtm_container` - Manage containers (web, iOS, Android, server)
- `gtm_user_permission` - Grant/revoke user access
- `gtm_folder` - Organize tags/triggers/variables

### Workspace & Version Control
- `gtm_workspace` - Isolated development environments
- `gtm_version` - Publish changes, rollback versions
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

### Session
- `gtm_remove_session` - Clear API sessions

## Common Workflows

### Initial Container Setup

```bash
# 1. List accounts
./scripts/gtm_call.sh list_accounts

# 2. Create container
./scripts/gtm_call.sh create_container \
  --account 123456 \
  --name "example.com - Web" \
  --type web

# 3. Enable built-in variables
./scripts/gtm_call.sh enable_builtin_vars \
  --container GTM-XXXXXX \
  --vars "pageUrl,clickUrl,clickText,formId"
```

### Add GA4 Tracking

```bash
# 1. Create workspace
./scripts/gtm_call.sh create_workspace \
  --container GTM-XXXXXX \
  --name "Add GA4 tracking" \
  --desc "Initial GA4 configuration"

# 2. Create tags, triggers, variables (see REFERENCE.md)

# 3. Publish
./scripts/gtm_call.sh publish_version \
  --workspace 789 \
  --name "Add GA4 tracking" \
  --desc "Configured GA4 tag with All Pages trigger. Tested in Preview mode."
```

## Example Use Cases

The `EXAMPLES.md` file contains complete implementations for:

1. **Newsletter Signup Tracking** - Track form submissions with GA4 and Meta Pixel
2. **Outbound Link Tracking** - Monitor external link clicks
3. **Video Engagement Tracking** - YouTube video start, progress, complete
4. **Scroll Depth Tracking** - Measure content engagement (25%, 50%, 75%, 90%)
5. **A/B Testing Tracking** - Track experiment variants and conversions
6. **Form Abandonment Tracking** - Identify where users drop off
7. **Cross-Domain Tracking** - Maintain sessions across domains
8. **File Download Tracking** - Monitor PDF, ZIP, DOCX downloads

Each example includes:
- Business goal
- Data layer implementation (developer)
- GTM configuration (complete commands)
- Testing steps (Preview mode, GA4 DebugView, Meta Events Manager)
- Publishing workflow with version notes

## Best Practices 2026

### Naming Conventions

**Framework**: `<type> - <platform> - <detail>`

**Examples**:
- Tags: `GA4 - Event - Form Submit`, `Meta - Purchase`, `Ads - Conversion - Lead`
- Triggers: `CE - Purchase`, `Click - Request Demo Button`, `Page View - Thank You`
- Variables: `DLV - User ID`, `Constant - GA4 Measurement ID`, `JS - Calculate Revenue`

### Testing Protocol

**ALWAYS** follow this checklist before publishing:

1. ✅ Use GTM Preview mode
2. ✅ Test in incognito window
3. ✅ Verify in GA4 DebugView
4. ✅ Check Meta Pixel Helper (if using)
5. ✅ Test edge cases (mobile, different browsers)
6. ✅ Verify data accuracy in reports (1-2 hours after publish)

### Version Control Rules

**Good version notes**:
```
Name: Add GA4 enhanced e-commerce tracking

Description:
- Added GA4 event tags for view_item, add_to_cart, purchase
- Created data layer variables for ecommerce object
- Created custom event triggers for each event
- Tested on staging environment
- Ticket: TRACK-123
```

**Bad version notes**:
```
Name: Updates
Description: Made some changes
```

### 2026 Updates

- **Server-Side Tagging**: No longer optional for mission-critical tracking (improves accuracy 15-20%)
- **Consent Mode v2**: Required for GDPR/CPRA compliance
- **AI-Powered Debugging**: GTM explains errors and suggests fixes automatically
- **500 Event Limit**: GA4 strictly enforces 500 unique event names - use parameters instead

## Folder Organization

Recommended structure:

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

## Troubleshooting

### GTM Server Not Accessible

**Error**: `Tool "gtm_account" not found on server "gtm"`

**Solution**:
1. Check mcp-router is running: `ps aux | grep mcp-router`
2. Verify OAuth tokens: `ls ~/.mcp-auth/mcp-remote-0.1.37/*tokens*`
3. Check router logs: `tail -f /tmp/router-stderr.log`

### OAuth Callback Failed

**Error**: OAuth redirect to localhost:10918 fails

**Solution**: Use SSH tunnel from local machine:
```bash
ssh -L 10918:localhost:10918 root@SERVER_IP
```

See `/tmp/gtm-oauth-solution.md` for detailed steps.

### Events Fire Multiple Times

**Problem**: Button click sends 3 events to GA4

**Causes**:
- Multiple tags with same trigger
- Developer AND GTM both send event

**Solution**:
- Audit all tags using the trigger
- Coordinate with developer (choose GTM OR code, not both)

## Related Skills

- **google-analytics** - GA4 data analysis and reporting
- **posthog-analytics** - Product analytics alternative
- **frontend-developer-skill** - Implementing data layer
- **code-reviewer-skill** - Reviewing GTM configurations

## Resources

### Official Documentation
- [GTM Developer Guide](https://developers.google.com/tag-platform/tag-manager)
- [GTM API Reference](https://developers.google.com/tag-platform/tag-manager/api/v2)
- [GA4 Event Reference](https://support.google.com/analytics/answer/9267735)
- [Meta Pixel Documentation](https://developers.facebook.com/docs/meta-pixel)

### MCP Router
- **Config**: `/root/mcp-router/config.json`
- **Logs**: `/tmp/router-stderr.log`
- **Auth tokens**: `~/.mcp-auth/mcp-remote-0.1.37/`

### GTM MCP Server
- **URL**: `https://gtm-mcp.stape.ai/mcp`
- **OAuth port**: `10918`
- **Tools**: 19 available (see REFERENCE.md)

## Contributing

To improve this skill:

1. Update `SKILL.md` for new workflows
2. Add tools to `REFERENCE.md` if GTM API adds features
3. Contribute examples to `EXAMPLES.md`
4. Enhance `scripts/gtm_call.sh` with new helpers

## License

Part of Claude Code Skills collection.
