#!/usr/bin/env python3
import json, os, urllib.request, urllib.error

WEBHOOK_URL = os.environ.get(
    "TEAMS_WEBHOOK_URL",
    "https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f/triggers/manual/paths/invoke?api-version=1&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"
)

def tb(text, **kw):
    b = {"type": "TextBlock", "text": text}
    b.update(kw)
    return b

def sep():
    return {"type": "Container", "separator": True, "spacing": "Small", "items": []}

def ticket_block(key, title, status, days_str, synthesis, sources):
    return {
        "type": "Container",
        "style": "default",
        "spacing": "Small",
        "items": [
            {
                "type": "ColumnSet",
                "columns": [
                    {"type": "Column", "width": "auto", "items": [tb(key, color="Accent", weight="Bolder", size="Small")]},
                    {"type": "Column", "width": "stretch", "items": [tb(f"**{title}**", wrap=True, size="Small")]},
                    {"type": "Column", "width": "auto", "items": [tb(f"{status} · {days_str}", isSubtle=True, size="Small", wrap=False)]}
                ]
            },
            tb(synthesis, wrap=True, isSubtle=True, size="Small", spacing="Small"),
            tb(f"Sources: {sources}", isSubtle=True, size="Small", spacing="None")
        ]
    }

def group_block(keys, status, synthesis, sources):
    return {
        "type": "Container",
        "style": "default",
        "spacing": "Small",
        "items": [
            tb(keys, color="Accent", weight="Bolder", size="Small"),
            tb(f"{status}", isSubtle=True, size="Small", spacing="None"),
            tb(synthesis, wrap=True, isSubtle=True, size="Small", spacing="Small"),
            tb(f"Sources: {sources}", isSubtle=True, size="Small", spacing="None")
        ]
    }

def person_showcard(name, label, tickets_body):
    return {
        "type": "Action.ShowCard",
        "title": f"{name}  ·  {label}",
        "card": {"type": "AdaptiveCard", "body": tickets_body}
    }

# ── BODY ───────────────────────────────────────────────────────────────────────
body = []

# HEADER
body.append({
    "type": "Container", "style": "emphasis", "bleed": True,
    "items": [{
        "type": "ColumnSet",
        "columns": [{"type": "Column", "width": "stretch", "items": [
            tb("Asset Monitoring  ·  Daily Standup", weight="Bolder", size="Large"),
            tb("June 11, 2026  ·  AM Sprint 33  ·  9:26 AM ET", isSubtle=True, spacing="None")
        ]}]
    }]
})

# SPRINT SUMMARY
body.append(tb("SPRINT SUMMARY", weight="Bolder", spacing="Medium", size="Small"))
body.append({
    "type": "ColumnSet", "spacing": "Small",
    "columns": [
        {"type": "Column", "width": "stretch", "items": [
            tb("29", size="ExtraLarge", weight="Bolder", horizontalAlignment="Center"),
            tb("Total Tickets", isSubtle=True, horizontalAlignment="Center", spacing="None", size="Small")
        ]},
        {"type": "Column", "width": "stretch", "items": [
            tb("3%", size="ExtraLarge", weight="Bolder", color="Warning", horizontalAlignment="Center"),
            tb("Burndown", isSubtle=True, horizontalAlignment="Center", spacing="None", size="Small"),
            tb("Warning · Expected ~40%", color="Warning", horizontalAlignment="Center", size="Small", spacing="None")
        ]},
        {"type": "Column", "width": "stretch", "items": [
            tb("4", size="ExtraLarge", weight="Bolder", color="Attention", horizontalAlignment="Center"),
            tb("Flagged", isSubtle=True, horizontalAlignment="Center", spacing="None", size="Small")
        ]},
        {"type": "Column", "width": "stretch", "items": [
            tb("No", size="ExtraLarge", weight="Bolder", color="Attention", horizontalAlignment="Center"),
            tb("On Track", isSubtle=True, horizontalAlignment="Center", spacing="None", size="Small"),
            tb("Day 4 of 10", isSubtle=True, horizontalAlignment="Center", size="Small", spacing="None")
        ]}
    ]
})

# INSIGHTS
body.append(sep())
body.append(tb("INSIGHTS  ·  4", weight="Bolder", spacing="Medium", size="Small"))

body.append({
    "type": "Container", "style": "warning", "spacing": "Small",
    "items": [
        tb("AM-3818 stalled 29 days in Code Review — DEVOPS-2712 blocker unresolved", weight="Bolder", wrap=True, size="Small"),
        tb("Irving's GET notificationRecipients endpoint has been In Code Review since May 13. Last Jira activity May 15 flagged DEVOPS-2712 (Jenkins ISO env) as a blocker. Yesterday's standup: still resolving KiWay integration test conflicts. Confirm DEVOPS-2712 status today.", wrap=True, isSubtle=True, size="Small")
    ]
})

body.append({
    "type": "Container", "style": "warning", "spacing": "Small",
    "items": [
        tb("Burndown 3% on Day 4 of 10 — 9 RFD tickets await coordinated cluster alarm release", weight="Bolder", wrap=True, size="Small"),
        tb("1 of 29 tickets formally Done. Nine in Ready For Deployment (6 are cluster alarm Phase 1 stories). Post-release closure brings burndown to ~34%. Sprint ends June 19. Expected Day 4: 40%.", wrap=True, isSubtle=True, size="Small")
    ]
})

body.append({
    "type": "Container", "style": "warning", "spacing": "Small",
    "items": [
        tb("AM-3888: last PR needs re-approval before cluster alarm release (Gonzalo — standup June 10)", weight="Bolder", wrap=True, size="Small"),
        tb("Integration tests pass and QA verified, but one PR lost its approvals. Jira shows AM-3888 in Ready For Deployment — re-approval must be obtained before triggering the Phase 1 release.", wrap=True, isSubtle=True, size="Small")
    ]
})

body.append({
    "type": "Container", "style": "accent", "spacing": "Small",
    "items": [
        tb("Voyage Trips: 3 new Refine tickets on hold — requirements may shift post Guy-demo (Jenni: 5 active tickets)", weight="Bolder", wrap=True, size="Small"),
        tb("AM-3982/83/84 entered Refine yesterday. Anicia deferred refinement to tomorrow pending review of Guy's demo feedback with Charles. Jenni carries 2 In Progress + 3 Refine simultaneously.", wrap=True, isSubtle=True, size="Small")
    ]
})

# TEAM UPDATES
body.append(sep())
body.append(tb("TEAM UPDATES  ·  8 members", weight="Bolder", spacing="Medium", size="Small"))

team_actions = []

# ── GAYHART, ACE ──────────────────────────────────────────
team_actions.append(person_showcard("Gayhart, Ace", "8 active", [
    ticket_block("AM-3895", "SNAPI delivery for cluster alarms",
        "In Progress", "1d",
        "Ace started this yesterday per standup, following an evening production issue. Previously blocked by AM-3892 and AM-3888 — both now in Ready For Deployment, clearing the path. Active development underway, no blockers.",
        "Jira, Fathom"),
    ticket_block("AM-3897", "E2E testing for detection slice + minimal indicator",
        "Selected for Dev", "–",
        "Blocked by AM-3888 (RFD), AM-3892 (RFD), and AM-3896 (In Progress). Next in queue once AM-3896 moves to review.",
        "Jira"),
    ticket_block("AM-3894", "Closure logic and FR-16a",
        "IN TEST", "~18d",
        "In Test with no recent standup update. Awaiting QA validation to advance to Ready For Deployment.",
        "Jira"),
    group_block("AM-3892  ·  AM-3891  ·  AM-3890  ·  AM-3889  ·  AM-3893",
        "Ready For Deployment (5 tickets)",
        "Core cluster alarm Phase 1 stories: cluster detection, incident creation, template loader on DHC tick, alarm state query, membership window. All verified and waiting for a coordinated release together.",
        "Jira")
]))

# ── BROWN, SEAN ──────────────────────────────────────────
team_actions.append(person_showcard("Brown, Sean", "3 active", [
    ticket_block("AM-3896", "Basic cluster indicator on existing alarm/incident surface",
        "In Progress", "22d",
        "Actively building test data and PyTests for end-to-end UI cluster alarm validation today; work extends into tomorrow. SSBD Services approved for release this morning.",
        "Jira, Fathom"),
    ticket_block("AM-2470", "Battery % on card view does not match asset page battery %",
        "IN CODE REVIEW", "3d",
        "Entered Code Review June 8. Sean is adding an SQL investigation query as a comment on the follow-up ticket and creating VBV test data. Orlando commented this morning offering to configure a VBV device in QA. Active progress today.",
        "Jira, Fathom"),
    ticket_block("AM-3935", "Make Incident.DeviceId nullable — cluster incident materialization",
        "Ready For Deployment", "8d",
        "QA-verified June 3; in RFD 8 days. Waiting for coordinated cluster alarm Phase 1 release.",
        "Jira")
]))

# ── CURBELO, GONZALO ──────────────────────────────────────────
team_actions.append(person_showcard("Curbelo, Gonzalo", "1 active", [
    ticket_block("AM-3888", "Extend POST and GET /api/v1/thresholdTemplates for cluster fields",
        "Ready For Deployment", "1d",
        "QA-verified yesterday (TestRail run confirmed); moved to RFD June 10. Integration tests pass everywhere. One remaining PR lost approvals — re-approval needed before deployment per standup. Cluster release depends on this being resolved.",
        "Jira, Fathom")
]))

# ── CAVINESS, PHILIP ──────────────────────────────────────────
team_actions.append(person_showcard("Caviness, Philip", "4 active", [
    ticket_block("AM-3965", "Spike: ColdFusion 2023 Upd 12 → Upd 19 Breaking Changes & Upgrade Plan",
        "IN CODE REVIEW", "7d",
        "Philip created the Confluence upgrade checklist doc on June 5. No standup update. At 7+ days in review, a peer review of the spike output would help close this out.",
        "Jira"),
    ticket_block("AM-3949", "[SP360][Critical] MS Edge Chromium < 148.0.3967.83 Multiple Vulnerabilities",
        "IN TEST", "14d",
        "Orlando confirmed QA readiness on June 10. Ready for Philip to validate and advance to Ready For Deployment.",
        "Jira"),
    ticket_block("AM-3572", "[AssetsAPI] PUT /api/v1/thresholdTemplates/{id}/tags",
        "IN TEST", "22d",
        "Orlando confirmed test plan and test case approved on June 10. Ready for testing.",
        "Jira"),
    ticket_block("AM-3571", "[AssetsAPI] PUT /api/v1/thresholdTemplates/{id}/notificationRecipients",
        "IN TEST", "22d",
        "Orlando confirmed test plan approved on June 10. Ready for testing.",
        "Jira")
]))

# ── NULL, SCOTT ──────────────────────────────────────────
team_actions.append(person_showcard("Null, Scott", "2 active", [
    ticket_block("AM-2553", "[SSM] App shows 'No readings yet' for sensors reporting on S4",
        "IN TEST", "507d",
        "Root cause confirmed: duplicate SensorPointSensor records (2022–2023) causing 500 errors. Database fix (AM-3969) completed — 9 duplicates soft-deleted. Code fix (AM-3981) adds dedup + Datadog warning. Scott is testing AM-2553 this morning per standup.",
        "Jira, Fathom"),
    ticket_block("AM-3742", "Fix Cypress ZoneIconPopup tests",
        "Selected for Dev", "63d",
        "No recent standup update. In queue, not yet started.",
        "Jira")
]))

# ── SANTIAGO, IRVING ──────────────────────────────────────────
team_actions.append(person_showcard("Santiago, Irving", "2 active", [
    ticket_block("AM-3818", "[AssetsAPI] GET /api/v1/thresholdTemplates/{id}/notificationRecipients",
        "IN CODE REVIEW", "29d",
        "In Code Review since May 13 — 29 days. Last Jira comment May 15 flagged DEVOPS-2712 (Jenkins ISO environment) as a blocker. Yesterday's standup: still resolving conflicts and integrating KiWay mock SAP services for consistent test coverage. Most at-risk ticket for sprint delivery.",
        "Jira, Fathom"),
    ticket_block("AM-3821", "Voyage Trips TripsGrid — User can't change page when data is selected",
        "Ready For Deployment", "8d",
        "In RFD since June 3, QA-verified. Awaiting release.",
        "Jira")
]))

# ── WHITMAN, JENNI ──────────────────────────────────────────
team_actions.append(person_showcard("Whitman, Jenni", "5 active", [
    ticket_block("AM-3867", "Voyage Trips Icons — Render Letters Sequentially (A–Z, AA–ZZ)",
        "In Progress", "24d",
        "In Progress since at least May 18; last Jira update June 9. No standup update. Only comment is from May 18 (Charles: 'single & double letters for now'). Progress unknown — worth a verbal check-in at today's standup.",
        "Jira"),
    ticket_block("AM-3792", "[INVESTIGATE] Voyage Trips — Trip path lines not rendering on map",
        "In Progress", "3d",
        "Moved to In Progress June 8 (3 days). May 14 investigation by Orlando found lines generating for one device; suspects a 7-day span limit issue. No standup update today. Under active investigation.",
        "Jira"),
    group_block("AM-3982  ·  AM-3983  ·  AM-3984",
        "Refine (3 tickets — created June 10)",
        "New Voyage Trips tickets: hide stop icons on map, group multi-leg journey legs, deduplicate near-duplicate telemetry rows. Jenny has a PR in review for these. Refinement paused pending Anicia/Charles review of Guy's demo feedback; session deferred to tomorrow.",
        "Jira, Fathom")
]))

# ── BALAKRISHNAN SOMASUNDARAM ──────────────────────────────────────────
team_actions.append(person_showcard("Somasundaram, Balakrishnan", "2 active", [
    ticket_block("AM-3345", "Snyk Vulnerabilities — smartsense.live-display (C7|H22 as of 05/05/26)",
        "IN TEST", "152d",
        "All package fixes complete locally; unit tests pass; functionality verified. Bala is testing in QA/staging for a few accounts today before transitioning to In Test. No blockers.",
        "Jira, Fathom"),
    ticket_block("AM-3817", "[AssetsAPI] GET /api/v1/thresholdTemplates/{id}/tags",
        "Ready For Deployment", "3d",
        "Verified in QA on June 8, in RFD. Awaiting release.",
        "Jira")
]))

body.append({"type": "ActionSet", "spacing": "Small", "actions": team_actions})

# ── MAIN ACTIONS ───────────────────────────────────────────────────────────────
flagged_body = [
    tb("FLAGGED  ·  4", weight="Bolder", size="Small"),
    {
        "type": "ColumnSet", "spacing": "Small",
        "columns": [
            {"type": "Column", "width": "auto", "items": [tb("●", color="Warning", size="Small", weight="Bolder")]},
            {"type": "Column", "width": "stretch", "items": [
                tb("**AM-3818**  ·  [AssetsAPI] GET notificationRecipients  ·  IN CODE REVIEW  ·  29d  ·  DEVOPS-2712 blocker  ·  Santiago, Irving", wrap=True, size="Small")
            ]}
        ]
    },
    {
        "type": "ColumnSet", "spacing": "Small",
        "columns": [
            {"type": "Column", "width": "auto", "items": [tb("●", color="Warning", size="Small", weight="Bolder")]},
            {"type": "Column", "width": "stretch", "items": [
                tb("**AM-2470**  ·  Battery % mismatch card vs asset page  ·  IN CODE REVIEW  ·  3d  ·  No approval yet  ·  Brown, Sean", wrap=True, size="Small")
            ]}
        ]
    },
    {
        "type": "ColumnSet", "spacing": "Small",
        "columns": [
            {"type": "Column", "width": "auto", "items": [tb("●", color="Warning", size="Small", weight="Bolder")]},
            {"type": "Column", "width": "stretch", "items": [
                tb("**AM-3965**  ·  Spike: ColdFusion Upd 12→19 upgrade plan  ·  IN CODE REVIEW  ·  7d  ·  No approval  ·  Caviness, Philip", wrap=True, size="Small")
            ]}
        ]
    },
    {
        "type": "ColumnSet", "spacing": "Small",
        "columns": [
            {"type": "Column", "width": "auto", "items": [tb("○", isSubtle=True, size="Small")]},
            {"type": "Column", "width": "stretch", "items": [
                tb("**AM-3898**  ·  Pre-release fixes & pilot rollout coordination  ·  Selected for Dev  ·  Unassigned  ·  Blocked by AM-3897", wrap=True, size="Small")
            ]}
        ]
    }
]

completed_body = [
    tb("COMPLETED THIS SPRINT  ·  1", weight="Bolder", size="Small"),
    tb("**Done**", weight="Bolder", size="Small", spacing="Small"),
    {
        "type": "ColumnSet", "spacing": "Small",
        "columns": [
            {"type": "Column", "width": "auto", "items": [tb("AM-3969", color="Accent", size="Small")]},
            {"type": "Column", "width": "stretch", "items": [
                tb("Data Fix: Soft-delete duplicate active SensorPointSensor mappings", size="Small", wrap=True)
            ]},
            {"type": "Column", "width": "auto", "items": [tb("Null, Scott", isSubtle=True, size="Small")]}
        ]
    }
]

actions = [
    {
        "type": "Action.ShowCard",
        "title": "⚠ FLAGGED  ·  4",
        "card": {"type": "AdaptiveCard", "body": flagged_body}
    },
    {
        "type": "Action.ShowCard",
        "title": "✓ COMPLETED THIS SPRINT  ·  1 Done",
        "card": {"type": "AdaptiveCard", "body": completed_body}
    }
]

# ── ASSEMBLE ──────────────────────────────────────────────────────────────────
card = {
    "type": "message",
    "attachments": [
        {
            "contentType": "application/vnd.microsoft.card.adaptive",
            "content": {
                "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
                "type": "AdaptiveCard",
                "version": "1.5",
                "body": body,
                "actions": actions
            }
        }
    ]
}

payload = json.dumps(card, ensure_ascii=False)
size_kb = len(payload.encode("utf-8")) / 1024
print(f"Payload size: {size_kb:.1f} KB  ({len(payload)} chars)")

if size_kb > 28:
    print("WARNING: payload exceeds 28 KB — trimming all-green Team Updates...")
    # Trim: remove Gonzalo (1 RFD-only ticket, all green)
    team_actions_trimmed = [a for a in team_actions if "Curbelo" not in a.get("title","")]
    body_new = []
    for item in body:
        if item.get("type") == "ActionSet":
            body_new.append({"type": "ActionSet", "spacing": "Small", "actions": team_actions_trimmed})
        else:
            body_new.append(item)
    card["attachments"][0]["content"]["body"] = body_new
    payload = json.dumps(card, ensure_ascii=False)
    size_kb = len(payload.encode("utf-8")) / 1024
    print(f"After trim: {size_kb:.1f} KB")

# POST
print(f"\nPosting to Teams webhook...")
req = urllib.request.Request(
    WEBHOOK_URL,
    data=payload.encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)
try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        body_text = resp.read().decode("utf-8")
        print(f"HTTP {resp.status} — {body_text[:200]}")
except urllib.error.HTTPError as e:
    body_text = e.read().decode("utf-8")
    print(f"HTTP Error {e.code}: {e.reason}")
    print(body_text[:500])
except Exception as e:
    print(f"Error: {e}")
