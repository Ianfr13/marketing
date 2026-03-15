# GTM Implementation Examples

Practical, production-ready examples for common GTM use cases. Each example includes data layer implementation, GTM configuration, and testing steps.

## Table of Contents

1. [Newsletter Signup Tracking](#1-newsletter-signup-tracking)
2. [Outbound Link Tracking](#2-outbound-link-tracking)
3. [Video Engagement Tracking](#3-video-engagement-tracking)
4. [Scroll Depth Tracking](#4-scroll-depth-tracking)
5. [A/B Testing Tracking](#5-ab-testing-tracking)
6. [Form Abandonment Tracking](#6-form-abandonment-tracking)
7. [Cross-Domain Tracking](#7-cross-domain-tracking)
8. [File Download Tracking](#8-file-download-tracking)

---

## 1. Newsletter Signup Tracking

Track when users subscribe to your newsletter and send event to GA4 and Meta Pixel.

### Business Goal
Measure newsletter signup conversion rate by source/medium.

### Implementation

#### Step 1: Data Layer Push (Developer Implements)

```html
<form id="newsletter-form">
  <input type="email" name="email" required>
  <button type="submit">Subscribe</button>
</form>

<script>
document.getElementById('newsletter-form').addEventListener('submit', function(e) {
  e.preventDefault();

  // Push to data layer
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    'event': 'newsletter_signup',
    'form_location': 'footer',        // header, sidebar, footer, popup
    'user_type': 'returning_user'     // new_user, returning_user
  });

  // Then submit form via AJAX or redirect
  console.log('Newsletter signup event sent to GTM');
});
</script>
```

#### Step 2: GTM Configuration

```bash
# Create data layer variables
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "data_layer_variable",
    "name": "DLV - Form Location",
    "parameters": {"dataLayerVariableName": "form_location"}
  }'

mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "data_layer_variable",
    "name": "DLV - User Type",
    "parameters": {"dataLayerVariableName": "user_type"}
  }'

# Create custom event trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "custom_event",
    "name": "CE - Newsletter Signup",
    "filters": [{
      "type": "equals",
      "parameter": "event",
      "value": "newsletter_signup"
    }]
  }'

# Create GA4 Event tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Newsletter Signup",
    "parameters": {
      "eventName": "newsletter_signup",
      "eventParameters": {
        "form_location": "{{DLV - Form Location}}",
        "user_type": "{{DLV - User Type}}",
        "method": "email"
      }
    },
    "triggerIds": ["<CE - Newsletter Signup trigger ID>"]
  }'

# Create Meta Pixel Event tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "html",
    "name": "Meta - Lead",
    "parameters": {
      "html": "<script>fbq(\"track\", \"Lead\", {content_name: \"Newsletter Signup\", content_category: \"{{DLV - Form Location}}\"});</script>"
    },
    "triggerIds": ["<CE - Newsletter Signup trigger ID>"]
  }'
```

#### Step 3: Testing

**Preview Mode**:
1. Open GTM Preview mode
2. Fill newsletter form and submit
3. Verify in Preview debugger:
   - `newsletter_signup` event fires
   - Data layer variables populate correctly
   - GA4 Event tag fires
   - Meta Pixel tag fires

**GA4 DebugView**:
1. Open GA4 DebugView (Real-time → DebugView)
2. Submit form
3. Verify `newsletter_signup` event appears with parameters

**Meta Events Manager**:
1. Open Meta Events Manager → Test Events
2. Submit form
3. Verify `Lead` event received

#### Step 4: Publish

```bash
mcp-router call_tool --server gtm --tool gtm_version \
  --arguments '{
    "action": "publish",
    "workspaceId": "123",
    "name": "Add newsletter signup tracking",
    "description": "Tracks newsletter signups with form location and user type. Sends to GA4 and Meta Pixel. Tested in preview mode and verified in GA4 DebugView."
  }'
```

---

## 2. Outbound Link Tracking

Track clicks on external links (leaving your website).

### Business Goal
Understand which external resources users visit most (partner links, social profiles, documentation).

### Implementation

#### Step 1: Enable Built-in Variables

```bash
# Enable click-related built-in variables
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{
    "action": "enable",
    "containerId": "GTM-XXXXXX",
    "variableTypes": ["clickUrl", "clickText", "pageUrl", "pageHostname"]
  }'
```

#### Step 2: Create Trigger

```bash
# Create outbound link click trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "link_click",
    "name": "Click - Outbound Links",
    "filters": [
      {
        "type": "matches_regex",
        "parameter": "{{Click URL}}",
        "value": "^https?:\\/\\/"
      },
      {
        "type": "does_not_contain",
        "parameter": "{{Click URL}}",
        "value": "{{Page Hostname}}"
      }
    ]
  }'
```

#### Step 3: Create GA4 Event Tag

```bash
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Outbound Link Click",
    "parameters": {
      "eventName": "click_outbound",
      "eventParameters": {
        "link_url": "{{Click URL}}",
        "link_text": "{{Click Text}}",
        "link_domain": "{{Click URL Hostname}}"
      }
    },
    "triggerIds": ["<Click - Outbound Links trigger ID>"]
  }'
```

#### Step 4: Testing

**Test Cases**:
- Click internal link (should NOT fire)
- Click external link (should fire)
- Click mailto: link (should NOT fire - add exception if needed)
- Click tel: link (should NOT fire)

**Verification**:
- GTM Preview: Event fires only on external HTTP/HTTPS links
- GA4 DebugView: `click_outbound` event with correct URL

---

## 3. Video Engagement Tracking

Track YouTube video plays, pauses, and completion.

### Business Goal
Measure video engagement to optimize content strategy.

### Implementation

#### Step 1: Enable YouTube Video Trigger

```bash
# Enable built-in YouTube video variable
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{
    "action": "enable",
    "containerId": "GTM-XXXXXX",
    "variableTypes": ["videoStatus", "videoUrl", "videoTitle", "videoDuration", "videoCurrentTime", "videoPercent"]
  }'
```

#### Step 2: Create Video Triggers

```bash
# Video Start
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "youtube_video",
    "name": "Video - Start",
    "parameters": {
      "captureStart": true,
      "captureComplete": false,
      "captureProgress": false
    }
  }'

# Video 25%, 50%, 75%
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "youtube_video",
    "name": "Video - Progress (25, 50, 75)",
    "parameters": {
      "captureStart": false,
      "captureComplete": false,
      "captureProgress": true,
      "progressThresholds": "25,50,75"
    }
  }'

# Video Complete
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "youtube_video",
    "name": "Video - Complete",
    "parameters": {
      "captureStart": false,
      "captureComplete": true,
      "captureProgress": false
    }
  }'
```

#### Step 3: Create GA4 Event Tags

```bash
# Video Start tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Video Start",
    "parameters": {
      "eventName": "video_start",
      "eventParameters": {
        "video_title": "{{Video Title}}",
        "video_url": "{{Video URL}}",
        "video_duration": "{{Video Duration}}"
      }
    },
    "triggerIds": ["<Video - Start trigger ID>"]
  }'

# Video Progress tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Video Progress",
    "parameters": {
      "eventName": "video_progress",
      "eventParameters": {
        "video_title": "{{Video Title}}",
        "video_percent": "{{Video Percent}}",
        "video_current_time": "{{Video Current Time}}"
      }
    },
    "triggerIds": ["<Video - Progress trigger ID>"]
  }'

# Video Complete tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Video Complete",
    "parameters": {
      "eventName": "video_complete",
      "eventParameters": {
        "video_title": "{{Video Title}}",
        "video_duration": "{{Video Duration}}"
      }
    },
    "triggerIds": ["<Video - Complete trigger ID>"]
  }'
```

#### Step 4: Testing

**Important**: YouTube videos must have `enablejsapi=1` parameter:
```html
<iframe
  src="https://www.youtube.com/embed/VIDEO_ID?enablejsapi=1"
  frameborder="0"
  allowfullscreen>
</iframe>
```

**Test**:
1. Load page with video in Preview mode
2. Play video → Verify `video_start` fires
3. Watch to 25% → Verify `video_progress` fires
4. Watch to completion → Verify `video_complete` fires

---

## 4. Scroll Depth Tracking

Track how far users scroll down the page.

### Business Goal
Identify if users are reading full content or bouncing early.

### Implementation

#### Step 1: Enable Scroll Variables

```bash
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{
    "action": "enable",
    "containerId": "GTM-XXXXXX",
    "variableTypes": ["scrollDepthThreshold", "scrollDepthUnits"]
  }'
```

#### Step 2: Create Scroll Trigger

```bash
# Scroll depth trigger (vertical)
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "scroll_depth",
    "name": "Scroll - 25%, 50%, 75%, 90%",
    "parameters": {
      "verticalThresholds": "25,50,75,90",
      "horizontalThresholds": ""
    }
  }'
```

#### Step 3: Create GA4 Event Tag

```bash
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Scroll Depth",
    "parameters": {
      "eventName": "scroll",
      "eventParameters": {
        "percent_scrolled": "{{Scroll Depth Threshold}}",
        "page_location": "{{Page URL}}"
      }
    },
    "triggerIds": ["<Scroll trigger ID>"]
  }'
```

#### Step 4: Testing

**Test**:
1. Load long page in Preview mode
2. Scroll to 25% → Event fires
3. Scroll to 50% → Event fires (only once per threshold)
4. Scroll to 90% → Event fires

**Note**: Each threshold fires **only once per page load**.

---

## 5. A/B Testing Tracking

Track which A/B test variant users see and their conversion rate.

### Business Goal
Measure performance of different page variants (headlines, CTAs, layouts).

### Implementation

#### Step 1: A/B Test Implementation (Developer)

```html
<script>
// A/B test: Pricing page headline
(function() {
  var variants = ['control', 'variant_a', 'variant_b'];
  var randomVariant = variants[Math.floor(Math.random() * variants.length)];

  // Apply variant
  if (randomVariant === 'variant_a') {
    document.querySelector('h1').textContent = 'Unlock Your Potential';
  } else if (randomVariant === 'variant_b') {
    document.querySelector('h1').textContent = 'Transform Your Business';
  }
  // control: keep original headline

  // Push to data layer
  window.dataLayer = window.dataLayer || [];
  window.dataLayer.push({
    'event': 'ab_test_assigned',
    'experiment_id': 'pricing_headline_test_2026',
    'variant_id': randomVariant
  });
})();
</script>
```

#### Step 2: GTM Configuration

```bash
# Create data layer variables
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "data_layer_variable",
    "name": "DLV - Experiment ID",
    "parameters": {"dataLayerVariableName": "experiment_id"}
  }'

mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "data_layer_variable",
    "name": "DLV - Variant ID",
    "parameters": {"dataLayerVariableName": "variant_id"}
  }'

# Create trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "custom_event",
    "name": "CE - AB Test Assigned",
    "filters": [{
      "type": "equals",
      "parameter": "event",
      "value": "ab_test_assigned"
    }]
  }'

# Create GA4 Event tag
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - AB Test Assigned",
    "parameters": {
      "eventName": "ab_test_assigned",
      "eventParameters": {
        "experiment_id": "{{DLV - Experiment ID}}",
        "variant_id": "{{DLV - Variant ID}}"
      }
    },
    "triggerIds": ["<CE - AB Test Assigned trigger ID>"]
  }'
```

#### Step 3: Analysis in GA4

**Create Custom Dimension**:
1. GA4 → Admin → Custom Definitions → Create custom dimension
2. Dimension name: `variant_id`
3. Scope: Event
4. Event parameter: `variant_id`

**Create Exploration**:
1. GA4 → Explore → Free form
2. Dimensions: `variant_id`
3. Metrics: `conversions`, `event_count`, `engagement_rate`
4. Compare conversion rates across variants

---

## 6. Form Abandonment Tracking

Track when users start filling a form but don't complete it.

### Business Goal
Identify friction points in checkout or lead generation forms.

### Implementation

#### Step 1: Data Layer Implementation (Developer)

```html
<form id="checkout-form">
  <input type="text" name="name" required>
  <input type="email" name="email" required>
  <input type="tel" name="phone" required>
  <button type="submit">Complete Purchase</button>
</form>

<script>
var formStarted = false;
var formFields = document.querySelectorAll('#checkout-form input');

// Track form start (first field interaction)
formFields.forEach(function(field) {
  field.addEventListener('focus', function() {
    if (!formStarted) {
      formStarted = true;
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({
        'event': 'form_start',
        'form_id': 'checkout-form',
        'form_name': 'Checkout Form'
      });
    }
  });
});

// Track form submission
document.getElementById('checkout-form').addEventListener('submit', function(e) {
  window.dataLayer.push({
    'event': 'form_submit',
    'form_id': 'checkout-form',
    'form_name': 'Checkout Form'
  });
});

// Track abandonment (user leaves page without submitting)
window.addEventListener('beforeunload', function() {
  if (formStarted && !formSubmitted) {
    window.dataLayer.push({
      'event': 'form_abandon',
      'form_id': 'checkout-form',
      'form_name': 'Checkout Form'
    });
  }
});
</script>
```

#### Step 2: GTM Configuration

```bash
# Create data layer variables
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "data_layer_variable",
    "name": "DLV - Form ID",
    "parameters": {"dataLayerVariableName": "form_id"}
  }'

# Create triggers
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "custom_event",
    "name": "CE - Form Start",
    "filters": [{"type": "equals", "parameter": "event", "value": "form_start"}]
  }'

mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "custom_event",
    "name": "CE - Form Abandon",
    "filters": [{"type": "equals", "parameter": "event", "value": "form_abandon"}]
  }'

# Create GA4 Event tags
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Form Start",
    "parameters": {
      "eventName": "form_start",
      "eventParameters": {
        "form_id": "{{DLV - Form ID}}",
        "form_name": "{{DLV - Form Name}}"
      }
    },
    "triggerIds": ["<CE - Form Start trigger ID>"]
  }'

mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - Form Abandon",
    "parameters": {
      "eventName": "form_abandon",
      "eventParameters": {
        "form_id": "{{DLV - Form ID}}",
        "form_name": "{{DLV - Form Name}}"
      }
    },
    "triggerIds": ["<CE - Form Abandon trigger ID>"]
  }'
```

#### Step 3: Analysis

**Calculate Abandonment Rate**:
```
Abandonment Rate = (form_abandon events / form_start events) × 100
```

**In GA4**:
1. Create custom funnel:
   - Step 1: `form_start`
   - Step 2: `form_submit`
2. Identify drop-off rate

---

## 7. Cross-Domain Tracking

Track users moving between multiple domains (e.g., main site → checkout subdomain → thank you page).

### Business Goal
Maintain user session across domains to attribute conversions correctly.

### Implementation

#### Step 1: Configure Linker in GA4 Tag

```bash
# Update GA4 Configuration tag to enable linker
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "update",
    "tagId": "<GA4 Config tag ID>",
    "name": "GA4 - Configuration (Cross-Domain)",
    "parameters": {
      "measurementId": "G-XXXXXXXXXX",
      "linker": {
        "domains": ["example.com", "checkout.example.com", "secure.example.com"]
      },
      "cookie_flags": "SameSite=None;Secure"
    }
  }'
```

#### Step 2: Auto-Link Decorator

Create variable to auto-decorate links to other domains:

```bash
# Enable auto-link
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "auto_link_domains",
    "name": "Auto-Link - Cross Domain",
    "parameters": {
      "domains": ["example.com", "checkout.example.com"]
    }
  }'
```

#### Step 3: Testing

**Manual Test**:
1. Open GTM Preview on `example.com`
2. Click link to `checkout.example.com`
3. Verify URL has `_gl=` parameter (linker parameter)
4. Verify session continues (same `_ga` cookie value)

**GA4 Real-time**:
1. Navigate from Domain A → Domain B
2. Check GA4 Real-time report
3. Verify single user session (not 2 separate sessions)

---

## 8. File Download Tracking

Track when users download PDFs, ZIP files, or other documents.

### Business Goal
Measure which resources are most valuable to users.

### Implementation

#### Step 1: Enable Click Variables

```bash
mcp-router call_tool --server gtm --tool gtm_built_in_variable \
  --arguments '{
    "action": "enable",
    "containerId": "GTM-XXXXXX",
    "variableTypes": ["clickUrl", "clickText"]
  }'
```

#### Step 2: Create Trigger

```bash
# File download trigger
mcp-router call_tool --server gtm --tool gtm_trigger \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "link_click",
    "name": "Click - File Download",
    "filters": [{
      "type": "matches_regex",
      "parameter": "{{Click URL}}",
      "value": "\\.(pdf|zip|docx?|xlsx?|pptx?|csv|txt|dmg|exe)$"
    }]
  }'
```

#### Step 3: Create Custom JavaScript Variable (Extract File Extension)

```bash
mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "javascript",
    "name": "JS - File Extension",
    "parameters": {
      "javascript": "function() { var url = {{Click URL}}; var match = url.match(/\\.([a-z0-9]+)$/i); return match ? match[1].toLowerCase() : \"unknown\"; }"
    }
  }'

mcp-router call_tool --server gtm --tool gtm_variable \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "javascript",
    "name": "JS - File Name",
    "parameters": {
      "javascript": "function() { var url = {{Click URL}}; return url.substring(url.lastIndexOf(\"/\") + 1); }"
    }
  }'
```

#### Step 4: Create GA4 Event Tag

```bash
mcp-router call_tool --server gtm --tool gtm_tag \
  --arguments '{
    "action": "create",
    "workspaceId": "123",
    "type": "google_analytics_ga4_event",
    "name": "GA4 - Event - File Download",
    "parameters": {
      "eventName": "file_download",
      "eventParameters": {
        "file_name": "{{JS - File Name}}",
        "file_extension": "{{JS - File Extension}}",
        "link_url": "{{Click URL}}",
        "link_text": "{{Click Text}}"
      }
    },
    "triggerIds": ["<Click - File Download trigger ID>"]
  }'
```

#### Step 5: Testing

**Test Downloads**:
- PDF: `<a href="/docs/whitepaper.pdf">Download PDF</a>`
- ZIP: `<a href="/files/resources.zip">Download Resources</a>`
- Excel: `<a href="/reports/q4-2025.xlsx">Q4 Report</a>`

**Verify**:
- GTM Preview: Event fires on click
- GA4 DebugView: `file_download` event with correct `file_name`, `file_extension`

---

## Testing Checklist for All Examples

Before publishing ANY GTM changes:

### 1. GTM Preview Mode
- [ ] Open GTM Preview mode
- [ ] Test all scenarios (click links, submit forms, scroll, etc.)
- [ ] Verify events fire in debugger
- [ ] Verify data layer variables populate correctly
- [ ] Verify correct tags fire for each trigger

### 2. GA4 DebugView
- [ ] Open GA4 → Real-time → DebugView
- [ ] Perform actions (with `?debug_mode=1` in URL)
- [ ] Verify events appear in DebugView
- [ ] Verify all event parameters are correct
- [ ] Verify no duplicate events

### 3. Browser Console
- [ ] Open browser console (F12)
- [ ] Check for JavaScript errors
- [ ] Verify `dataLayer` pushes (type `dataLayer` in console)

### 4. Cross-Browser Testing
- [ ] Test in Chrome
- [ ] Test in Safari (often has stricter cookie policies)
- [ ] Test in Firefox
- [ ] Test on mobile (iOS and Android)

### 5. Ad Blocker Testing
- [ ] Test with ad blocker enabled
- [ ] Verify critical tracking still works (or implement server-side)

### 6. Real Data Verification
- [ ] Wait 24-48 hours after publish
- [ ] Check GA4 Reports (not DebugView)
- [ ] Verify events appear in standard reports
- [ ] Verify conversions are attributed correctly

---

## Common Pitfalls and Solutions

### Pitfall 1: Events Fire Multiple Times

**Problem**: Button click fires 3 times in GA4.

**Causes**:
- Multiple tags with same trigger
- Trigger fires on bubbled events
- Developer AND GTM both send event

**Solution**:
- Audit all tags using the trigger
- Add trigger exception for duplicate scenarios
- Coordinate with developer (choose GTM OR code, not both)

---

### Pitfall 2: Data Layer Variable is `undefined`

**Problem**: `{{DLV - User ID}}` shows `undefined` in GA4.

**Causes**:
- Data layer push happens AFTER tag fires
- Variable name typo
- Data layer push in wrong format

**Solution**:
```javascript
// ❌ WRONG - tag may fire before this runs
setTimeout(function() {
  dataLayer.push({'userId': '12345'});
}, 1000);

// ✅ CORRECT - push BEFORE GTM container loads
<script>
window.dataLayer = window.dataLayer || [];
dataLayer.push({'userId': '12345'});
</script>
<!-- GTM Container Code -->
<script>(function(w,d,s,l,i){...})(window,document,'script','dataLayer','GTM-XXXXXX');</script>
```

---

### Pitfall 3: Cross-Domain Tracking Breaks Session

**Problem**: User goes from Site A → Site B and appears as 2 separate sessions.

**Causes**:
- Linker not configured
- Cookie flags missing `SameSite=None;Secure`
- HTTPS → HTTP redirect (cookies dropped)

**Solution**:
- Configure linker in GA4 tag (see Example 7)
- Add `cookie_flags: "SameSite=None;Secure"`
- Ensure all domains use HTTPS

---

### Pitfall 4: YouTube Video Tracking Doesn't Fire

**Problem**: Video triggers never fire.

**Cause**: YouTube iframe missing `enablejsapi=1` parameter.

**Solution**:
```html
<!-- ❌ WRONG -->
<iframe src="https://www.youtube.com/embed/VIDEO_ID"></iframe>

<!-- ✅ CORRECT -->
<iframe src="https://www.youtube.com/embed/VIDEO_ID?enablejsapi=1"></iframe>
```

---

### Pitfall 5: Form Submit Fires But Data Missing

**Problem**: `form_submit` event fires but `form_id` is blank.

**Causes**:
- Data layer push happens AFTER form submits and page unloads
- Form submits before GTM processes event

**Solution**:
```javascript
// ❌ WRONG - page unloads before GTM processes
form.addEventListener('submit', function() {
  dataLayer.push({'event': 'form_submit'});
  // Form submits immediately, page unloads
});

// ✅ CORRECT - prevent default, wait for GTM, then submit
form.addEventListener('submit', function(e) {
  e.preventDefault();

  dataLayer.push({
    'event': 'form_submit',
    'eventCallback': function() {
      form.submit(); // Submit after GTM processes
    },
    'eventTimeout': 2000
  });
});
```

---

## Version Control Best Practices

### Good Version Notes Example

```
Name: Add comprehensive e-commerce tracking

Description:
**Added**:
- Newsletter signup tracking (GA4 + Meta Lead)
- Outbound link click tracking
- Video engagement tracking (start, progress, complete)
- Scroll depth tracking (25%, 50%, 75%, 90%)
- File download tracking (PDF, ZIP, DOCX, XLSX)

**Tested**:
- GTM Preview mode (all scenarios)
- GA4 DebugView (verified events and parameters)
- Cross-browser (Chrome, Safari, Firefox)
- Mobile (iOS Safari, Android Chrome)

**Tickets**: TRACK-789, TRACK-790, TRACK-791
```

### Bad Version Notes Example

```
Name: Updates
Description: Made some changes to tracking
```

---

## Next Steps After Implementation

1. **Monitor for 1 week**:
   - Check GA4 Reports daily
   - Verify event volumes are realistic (not too high = duplicate events)
   - Verify parameters populate correctly

2. **Create GA4 Custom Reports**:
   - Newsletter signups by form location
   - Outbound link clicks by domain
   - Video engagement funnel
   - File downloads by extension

3. **Set up Conversions** (GA4):
   - Mark key events as conversions (newsletter_signup, form_submit)
   - Track in GA4 Acquisition reports

4. **Document for Team**:
   - Update internal wiki with tracking specification
   - Share with marketing team how to access reports
   - Create Looker Studio dashboard if needed

5. **Iterate**:
   - Add new parameters based on business questions
   - A/B test different tracking approaches
   - Optimize based on data

---

## Related Documentation

- [SKILL.md](SKILL.md) - Main GTM skill and workflows
- [REFERENCE.md](REFERENCE.md) - Complete MCP tools documentation
- [GTM Developer Guide](https://developers.google.com/tag-platform/devguides/overview)
- [GA4 Event Reference](https://support.google.com/analytics/answer/9267735)
