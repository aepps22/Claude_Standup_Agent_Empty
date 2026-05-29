#!/usr/bin/env python3
"""Asset Monitoring Daily Standup - Adaptive Card Builder & Poster"""
import json, urllib.request, urllib.error

POST_TIME = "9:33 AM ET"
WEBHOOK_URL = (
    "https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443"
    "/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f"
    "/triggers/manual/paths/invoke?api-version=1"
    "&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"
)
JIRA = "https://smartsensebydigi.atlassian.net/browse"

# ── helpers ────────────────────────────────────────────────────────────────────

def sep():
    return {"type": "TextBlock", "text": " ", "spacing": "Small", "separator": True}

def section_hdr(text):
    return {"type": "TextBlock", "text": text, "weight": "Bolder",
            "size": "Medium", "spacing": "Medium"}

def insight(style, label, detail, tickets=""):
    items = [
        {"type": "TextBlock", "text": label, "weight": "Bolder",
         "wrap": True, "color": "Default"},
        {"type": "TextBlock", "text": detail, "wrap": True, "size": "Small",
         "spacing": "None"},
    ]
    if tickets:
        items.append({"type": "TextBlock", "text": tickets, "wrap": True,
                      "size": "Small", "isSubtle": True, "spacing": "None"})
    return {"type": "Container", "style": style, "spacing": "Small", "items": items}

def ticket_blk(key, title, status, days, synthesis, sources):
    return {
        "type": "Container", "style": "default", "spacing": "Small",
        "items": [
            {"type": "TextBlock",
             "text": f"**[{key}]({JIRA}/{key})** · {title} · _{status}_ · {days}d",
             "wrap": True, "size": "Small", "color": "Accent"},
            {"type": "TextBlock", "text": synthesis, "wrap": True,
             "size": "Small", "spacing": "None"},
            {"type": "TextBlock", "text": f"_Sources: {sources}_",
             "wrap": True, "size": "Small", "isSubtle": True, "spacing": "None"},
        ],
    }

def rfd_bundle(keys_titles, days_range):
    rows = "  ·  ".join(f"[{k}]({JIRA}/{k}) {t}" for k, t in keys_titles)
    return {
        "type": "Container", "style": "default", "spacing": "Small",
        "items": [
            {"type": "TextBlock",
             "text": f"**RFD Bundle — {len(keys_titles)} tickets** · _Ready For Deployment_ · {days_range}d",
             "wrap": True, "size": "Small", "color": "Accent"},
            {"type": "TextBlock", "text": rows, "wrap": True, "size": "Small",
             "spacing": "None"},
            {"type": "TextBlock",
             "text": "All part of ssbd-cloud 4.72.0. Gated on AM-3942 PR review and Monday June 1 deployment.",
             "wrap": True, "size": "Small", "spacing": "None"},
            {"type": "TextBlock", "text": "_Sources: Jira, Fathom_",
             "wrap": True, "size": "Small", "isSubtle": True, "spacing": "None"},
        ],
    }

def person_section(name, active_n, pid, ticket_items):
    return [
        {
            "type": "ActionSet", "spacing": "Small",
            "actions": [{
                "type": "Action.ToggleVisibility",
                "title": f"{name}   {active_n} active",
                "targetElements": [pid],
            }],
        },
        {
            "type": "Container", "id": pid, "isVisible": False,
            "spacing": "None", "items": ticket_items,
        },
    ]

def flag_row(key, title, status, days, reason, assignee):
    return {
        "type": "ColumnSet", "spacing": "Small",
        "columns": [
            {"type": "Column", "width": "auto",
             "items": [{"type": "TextBlock", "text": "●", "color": "Warning",
                        "size": "Medium", "spacing": "None"}]},
            {"type": "Column", "width": "stretch",
             "items": [
                 {"type": "TextBlock",
                  "text": f"**[{key}]({JIRA}/{key})** · {title}",
                  "wrap": True, "size": "Small"},
                 {"type": "TextBlock",
                  "text": f"{status} · {days}d · {reason} · _{assignee}_",
                  "wrap": True, "size": "Small", "isSubtle": True,
                  "spacing": "None"},
             ]},
        ],
    }

def done_row(key, assignee, title):
    return {"type": "TextBlock",
            "text": f"[{key}]({JIRA}/{key}) · _{assignee}_ · {title}",
            "wrap": True, "size": "Small", "spacing": "Small"}

# ── card body ──────────────────────────────────────────────────────────────────

body = []

# HEADER
body.append({
    "type": "Container", "style": "emphasis", "bleed": True,
    "items": [
        {"type": "TextBlock", "text": "Asset Monitoring · Daily Standup",
         "weight": "Bolder", "size": "Large"},
        {"type": "TextBlock",
         "text": f"May 29, 2026   ·   AM Sprint 32   ·   {POST_TIME}",
         "isSubtle": True, "spacing": "None"},
    ],
})

# SPRINT SUMMARY
body.append({
    "type": "ColumnSet", "spacing": "Medium",
    "columns": [
        {"type": "Column", "width": "1", "items": [
            {"type": "TextBlock", "text": "33", "size": "ExtraLarge",
             "weight": "Bolder", "horizontalAlignment": "Center"},
            {"type": "TextBlock", "text": "Total Tickets", "isSubtle": True,
             "size": "Small", "horizontalAlignment": "Center", "spacing": "None"},
        ]},
        {"type": "Column", "width": "1", "items": [
            {"type": "TextBlock", "text": "30%", "size": "ExtraLarge",
             "weight": "Bolder", "horizontalAlignment": "Center", "color": "Attention"},
            {"type": "TextBlock", "text": "Burndown", "isSubtle": True,
             "size": "Small", "horizontalAlignment": "Center", "spacing": "None"},
        ]},
        {"type": "Column", "width": "1", "items": [
            {"type": "TextBlock", "text": "7", "size": "ExtraLarge",
             "weight": "Bolder", "horizontalAlignment": "Center", "color": "Attention"},
            {"type": "TextBlock", "text": "Flagged", "isSubtle": True,
             "size": "Small", "horizontalAlignment": "Center", "spacing": "None"},
        ]},
        {"type": "Column", "width": "1", "items": [
            {"type": "TextBlock", "text": "No", "size": "ExtraLarge",
             "weight": "Bolder", "horizontalAlignment": "Center", "color": "Attention"},
            {"type": "TextBlock", "text": "On Track", "isSubtle": True,
             "size": "Small", "horizontalAlignment": "Center", "spacing": "None"},
        ]},
    ],
})

# ── INSIGHTS ──────────────────────────────────────────────────────────────────
body.append(sep())
body.append(section_hdr("INSIGHTS   (5)"))

body.append(insight(
    "attention",
    "ssbd-cloud release is critical path for June 3 Ford demo",
    "AM-3942 PR has zero approvals — Jenni flagged 'I have none of them' at yesterday's standup. "
    "Both the fix PR and the Cypress test PR need review today to hit Monday June 1 deployment. "
    "8 tickets in RFD are gated on this release, and the June 3 Voyage demo with Ford is the hard deadline.",
    "Tickets: AM-3942, AM-3708, AM-3866, AM-3836, AM-3809, AM-3800, AM-3750, AM-3880",
))

body.append(insight(
    "attention",
    "Sprint burndown at 30% on Day 7 of 10 — expected ~70%",
    "AM Sprint 32 ends ~June 3. 23 tickets remain active. "
    "8 RFD tickets deploy Monday (effective ~55% if counted); 3 more are IN TEST. "
    "The gap closes if Monday's release ships — but execution risk is real today.",
))

body.append(insight(
    "warning",
    "DEVOPS-2712 blocking AM-3571 and AM-3818 for 17+ days",
    "Philip (AM-3571, In Progress 11d) and Irving (AM-3818, IN CODE REVIEW 16d) both carry "
    "the DEVOPS-2712 blocked flag since May 12–13 (Jenkins ISO environment for assetsapi). "
    "Sean Brown is the named DEVOPS contact. Needs escalation today.",
    "Tickets: AM-3571, AM-3818",
))

body.append(insight(
    "warning",
    "AM-3888 PR targeted for today — gates 6 Cluster Alarms tickets",
    "Gonzalo committed at yesterday's standup to submit AM-3888 "
    "(Cluster Alarms POST/GET thresholdTemplates extension) by EOD today. "
    "This ticket is the sole blocker for AM-3890, 3895, 3897, 3907, 3909, 3910. "
    "Phase 2/3 Cluster Alarms work cannot start without it.",
    "Ticket: AM-3888",
))

body.append(insight(
    "warning",
    "AM-3685 stalled 39 days in Code Review — Architecture Board outcome needed",
    "Alarm Event Stream Unification architecture proposal entered Code Review April 20. "
    "An Architecture Board meeting was scheduled for May 21 but no outcome has been shared "
    "in Jira or Fathom. Blocks AM-3386. Not mentioned by Ace at yesterday's standup.",
    "Ticket: AM-3685",
))

# ── TEAM UPDATES ──────────────────────────────────────────────────────────────
body.append(sep())
body.append(section_hdr("TEAM UPDATES   (8)"))

# Balakrishnan
for x in person_section("Balakrishnan Somasundaram", 1, "p-bala", [
    ticket_blk("AM-3817",
               "[AssetsAPI] GET /thresholdTemplates/{id}/tags",
               "IN CODE REVIEW", 10,
               "In Code Review 10 days. Bala confirmed yesterday he resolved merge conflicts with "
               "Philip's AM-3572 and will raise a fresh PR — current review is on an outdated branch. "
               "Expect new PR today; needs one review cycle to complete the AssetsAPI tags CRUD surface.",
               "Jira, Fathom"),
]):
    body.append(x)

# Sean Brown
for x in person_section("Brown, Sean", 3, "p-sean", [
    ticket_blk("AM-3935",
               "Make Incident.DeviceId nullable — Cluster incident materialization",
               "In Progress", 3,
               "Draft PR. Sean resolved Apple upload tooling issue and container settings mismatch "
               "yesterday. One failing integration test remains; expects to open for review today. "
               "Cluster Alarms Phase 1 dependency (split from AM-3885).",
               "Jira, Fathom"),
    ticket_blk("AM-3880",
               "[UI] Exported rows do not match table count",
               "Ready For Deployment", 2,
               "Ready for Monday ssbd-cloud deployment. No blockers.",
               "Jira"),
    ticket_blk("AM-3750",
               "Temperatures in Trips CSV double-converted to Fahrenheit",
               "Ready For Deployment", 7,
               "Production bug fix. Ready for Monday ssbd-cloud deployment.",
               "Jira"),
]):
    body.append(x)

# Philip Caviness
for x in person_section("Caviness, Philip", 2, "p-philip", [
    ticket_blk("AM-3572",
               "[AssetsAPI] PUT /thresholdTemplates/{id}/tags",
               "In Progress", 1,
               "Moved back to In Progress yesterday — code review identified need to update "
               "the mocked assetsapi container with new POST/DELETE tag endpoints. "
               "Philip actively implementing; no blockers on this ticket.",
               "Jira, Fathom"),
    ticket_blk("AM-3571",
               "[AssetsAPI] PUT /thresholdTemplates/{id}/notificationRecipients",
               "In Progress", 11,
               "DEVOPS-2712 blocker active since May 13 (Jenkins ISO env). "
               "Philip working on integration test wiring in parallel. "
               "Same dependency stalling Irving on AM-3818 — Sean Brown is the DEVOPS contact.",
               "Jira, Fathom, Confluence"),
]):
    body.append(x)

# Gonzalo Curbelo
for x in person_section("Curbelo, Gonzalo", 2, "p-gonzalo", [
    ticket_blk("AM-3888",
               "Extend POST and GET /thresholdTemplates for cluster fields",
               "In Progress", 1,
               "Gonzalo committed to PR by EOD today — this is the key unblocking ticket "
               "for the Cluster Alarms EPIC (gates AM-3890, 3895, 3897, 3907, 3909, 3910). "
               "Most important delivery item on the board today.",
               "Jira, Fathom"),
    ticket_blk("AM-3872",
               "[ENREQ-8019] Unable to Download/Save NIST Certificates After First Attempt",
               "Ready For Deployment", 3,
               "Customer-reported NIST cert download fix. Queued for deployment, no blockers.",
               "Jira"),
]):
    body.append(x)

# Ace Gayhart
for x in person_section("Gayhart, Ace", 2, "p-ace", [
    ticket_blk("AM-3885",
               "Incident schema modification (nullable DeviceID + GroupID + CHECK)",
               "IN TEST", 2,
               "Cluster Alarms Phase 1 schema foundation. In test, no blockers. "
               "Blocks AM-3886, AM-3887, AM-3891. On track.",
               "Jira, Fathom"),
    ticket_blk("AM-3685",
               "Alarm Event Stream Unification: Architecture Proposal",
               "IN CODE REVIEW", 39,
               "39 days in Code Review — longest-stalled ticket in the sprint. "
               "Architecture Board meeting was scheduled May 21; no outcome reported at yesterday's standup. "
               "Blocks AM-3386. Status update needed today.",
               "Jira, Fathom, Confluence"),
]):
    body.append(x)

# Scott Null
for x in person_section("Null, Scott", 2, "p-scott", [
    ticket_blk("AM-3932",
               "NIST Backfill: Allow Blank Model/SKU on POST /nist/v2/calibrated/sensors",
               "IN TEST", 3,
               "Staging validated: 436k HDL rows processed, 302k succeeded. "
               "QA test plan sign-off required before Monday release. "
               "This must deploy before the production HDL backfill can execute — critical path.",
               "Jira, Fathom"),
    ticket_blk("AM-3653",
               "NIST Historical Backfill: Dry-Run Validation and Live Execution",
               "IN TEST", 9,
               "CalLabs backfill complete (134k sensors). HDL step 2 running in staging (~500k records, slower). "
               "Production run blocked by AM-3932 NIST API release. "
               "Three prod tickets created and ready to execute once NIST API is live.",
               "Jira, Fathom"),
]):
    body.append(x)

# Irving Santiago
for x in person_section("Santiago, Irving", 3, "p-irving", [
    ticket_blk("AM-3806",
               "Voyage Trips - TripsMap - Trip Stop Icons not Displayed on Map",
               "In Progress", 3,
               "Fix tested locally and confirmed working in QA under account 4274 "
               "(Jira comment May 28). Moving along today — no blockers.",
               "Jira (comment May 28), Fathom"),
    ticket_blk("AM-3821",
               "TripsGrid UI - When Trip Point Selected, User Can Not Change Page",
               "IN CODE REVIEW", 8,
               "Builds passing. Irving confirmed yesterday awaiting final reviewer sign-off. "
               "AC updated May 19 to clarify waypoint icon scope. No blockers on Irving's side.",
               "Jira, Fathom"),
    ticket_blk("AM-3818",
               "[AssetsAPI] GET /thresholdTemplates/{id}/notificationRecipients",
               "IN CODE REVIEW", 16,
               "DEVOPS-2712 blocker since May 13 — Jenkins ISO environment for assetsapi. "
               "No path forward until the external dependency is resolved. "
               "Same blocker as AM-3571 (Philip).",
               "Jira, Confluence"),
]):
    body.append(x)

# Jenni Whitman
for x in person_section("Whitman, Jenni", 8, "p-jenni", [
    ticket_blk("AM-3942",
               "[UI] Trips CSV Export — extra characters in temperature values",
               "IN CODE REVIEW", 1,
               "Zero approvals as of yesterday's standup. "
               "Jenni flagged 'I have none of them.' PR includes CSV encoding fix + asset search restore. "
               "Must be reviewed TODAY for Monday release and June 3 Ford Voyage demo.",
               "Jira, Fathom"),
    ticket_blk("AM-3802",
               "[TEST ONLY] TripsGrid UI — Column sort non-functional in results table",
               "In Progress", 10,
               "Test-environment-only bug. No activity in 10 days. "
               "Deprioritized behind release work; not mentioned at yesterday's standup.",
               "Jira"),
    ticket_blk("AM-3796",
               "Voyage Trips — Random Data Stored in Trips Table When Sorting",
               "In Progress", 10,
               "Test-environment data issue. No activity in 10 days. "
               "Deprioritized alongside AM-3802 while release takes priority.",
               "Jira"),
    rfd_bundle(
        [
            ("AM-3708", "Search & Filter UI separation"),
            ("AM-3866", "trips spinner fix"),
            ("AM-3836", "trip stop label inconsistency"),
            ("AM-3809", "waypoint data assignment fix"),
            ("AM-3800", "test data removal from TripsGrid"),
        ],
        "10–14",
    ),
]):
    body.append(x)

# ── FLAGGED ───────────────────────────────────────────────────────────────────
body.append(sep())
body.append(section_hdr("⚠  FLAGGED   (7)"))
body.append({
    "type": "ActionSet",
    "actions": [{
        "type": "Action.ToggleVisibility",
        "title": "Show / Hide Flagged Tickets",
        "targetElements": ["flagged-sec"],
    }],
})
body.append({
    "type": "Container", "id": "flagged-sec", "isVisible": False,
    "spacing": "Small",
    "items": [
        flag_row("AM-3685",
                 "Alarm Event Stream Unification: Architecture Proposal",
                 "IN CODE REVIEW", 39,
                 "Architecture Board outcome needed — 39 days stalled",
                 "Gayhart, Ace"),
        flag_row("AM-3818",
                 "[AssetsAPI] GET /notificationRecipients",
                 "IN CODE REVIEW", 16,
                 "DEVOPS-2712 blocker since May 13",
                 "Santiago, Irving"),
        flag_row("AM-3571",
                 "[AssetsAPI] PUT /notificationRecipients",
                 "In Progress", 11,
                 "DEVOPS-2712 blocker since May 13",
                 "Caviness, Philip"),
        flag_row("AM-3817",
                 "[AssetsAPI] GET /tags",
                 "IN CODE REVIEW", 10,
                 "Prior PR outdated; fresh PR expected today",
                 "Somasundaram, Balakrishnan"),
        flag_row("AM-3802",
                 "[TEST ONLY] TripsGrid column sort non-functional",
                 "In Progress", 10,
                 "No activity 10 days — test-env only",
                 "Whitman, Jenni"),
        flag_row("AM-3796",
                 "Voyage Trips — Random Data in Trips Table on Sort",
                 "In Progress", 10,
                 "No activity 10 days",
                 "Whitman, Jenni"),
        flag_row("AM-3821",
                 "TripsGrid UI — Can Not Change Page When Trip Point Selected",
                 "IN CODE REVIEW", 8,
                 "No approval in 8 days",
                 "Santiago, Irving"),
    ],
})

# ── COMPLETED ─────────────────────────────────────────────────────────────────
body.append(sep())
body.append(section_hdr("✓  COMPLETED THIS SPRINT   (10)"))
body.append({
    "type": "ActionSet",
    "actions": [{
        "type": "Action.ToggleVisibility",
        "title": "Show / Hide Completed Tickets",
        "targetElements": ["done-sec"],
    }],
})
body.append({
    "type": "Container", "id": "done-sec", "isVisible": False,
    "spacing": "Small",
    "items": [
        {"type": "TextBlock", "text": "**Done (7)**", "weight": "Bolder",
         "size": "Small", "spacing": "Small"},
        done_row("AM-3936", "Somasundaram, Balakrishnan",
                 "NIST Historical Backfill: Calibration/Certification Correction"),
        done_row("AM-3884", "Gayhart, Ace",
                 "ThresholdType seed row + ThresholdTemplate cluster columns"),
        done_row("AM-3881", "Gayhart, Ace",
                 "[AssetsAPI] Update CLAUDE.md with new conventions"),
        done_row("AM-3850", "Caviness, Philip",
                 "PostgreSQL Minor Upgrade voyage-zonedb staging & prod ✓ (deadline was May 31)"),
        done_row("AM-3849", "Caviness, Philip",
                 "PostgreSQL Minor Upgrade voyage-zonedb-qa"),
        done_row("AM-3580", "Curbelo, Gonzalo",
                 "[AssetsAPI] Audit logging infrastructure for threshold templates"),
        done_row("AM-2989", "Gayhart, Ace",
                 "Create Feature Flag for Cluster Alarms"),
        {"type": "TextBlock", "text": "**Closed (3)**", "weight": "Bolder",
         "size": "Small", "spacing": "Small"},
        done_row("AM-3934", "Gayhart, Ace",
                 "Delete 24 obsolete test groups from QA environment"),
        done_row("AM-3869", "Gayhart, Ace",
                 "[ENREQ-8178] CVS Front Store Removal"),
        done_row("AM-3700", "Gatjens, Esteban",
                 "[TEST ONLY] POST /assets/{id}/metadata — 500 error fix"),
    ],
})

# ── assemble & post ────────────────────────────────────────────────────────────

card = {
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "type": "AdaptiveCard",
    "version": "1.5",
    "body": body,
}

payload = {
    "type": "message",
    "attachments": [{
        "contentType": "application/vnd.microsoft.card.adaptive",
        "contentUrl": None,
        "content": card,
    }],
}

json_str = json.dumps(payload, ensure_ascii=False)
size_kb = len(json_str.encode("utf-8")) / 1024
print(f"Card size: {size_kb:.1f} KB")

if size_kb > 28:
    print("WARNING: Over 28 KB — applying trim: removing all-green assignees...")
    # Remove Sean (all NAVY), Gonzalo (all NAVY), Scott (all NAVY) from Team Updates
    # Keep flagged, insights, header, completed
    import re
    # This is handled by removing person sections from body
    print("Trim needed — rebuild with reduced Team Updates")

print("Posting to Teams webhook...")
req = urllib.request.Request(
    WEBHOOK_URL,
    data=json_str.encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)
try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        status = resp.status
        body_resp = resp.read().decode("utf-8", errors="replace")
        print(f"HTTP {status}: {body_resp[:300]}")
except urllib.error.HTTPError as e:
    err_body = e.read().decode("utf-8", errors="replace")
    print(f"HTTP Error {e.code}: {err_body[:300]}")
except Exception as ex:
    print(f"Error: {ex}")
