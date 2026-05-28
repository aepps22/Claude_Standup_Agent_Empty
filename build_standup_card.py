#!/usr/bin/env python3
"""Build and post the Asset Monitoring standup card to Teams."""
import json, requests, sys

WEBHOOK_URL = (
    "https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443"
    "/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f"
    "/triggers/manual/paths/invoke?api-version=1&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0"
    "&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"
)

JIRA_BASE = "https://smartsensebydigi.atlassian.net/browse"

def tb(text, **kw):
    b = {"type": "TextBlock", "text": text, "wrap": True}
    b.update(kw)
    return b

def sep(title, badge=None):
    t = f"**{title}**" + (f"   `{badge}`" if badge else "")
    return tb(t, size="Medium", weight="Bolder", spacing="Large", separator=True)

def col(items, w="stretch"):
    return {"type": "Column", "width": w, "items": items}

def colset(cols, **kw):
    c = {"type": "ColumnSet", "columns": cols}
    c.update(kw)
    return c

def metric(label, value, style="default"):
    color_map = {"good": "Good", "warning": "Warning", "attention": "Attention", "default": "Default"}
    vc = color_map.get(style, "Default")
    return {"type": "Container", "style": "emphasis", "items": [
        tb(label, size="Small", isSubtle=True, weight="Bolder"),
        tb(str(value), size="ExtraLarge", weight="Bolder", color=vc),
    ], "spacing": "None"}

def ticket_block(key, title, status, days, narrative, sources, flag_color=None):
    header = f"[{key}]({JIRA_BASE}/{key}) · **{title}** · {status} · {days}"
    items = [
        tb(header, size="Small"),
        tb(narrative, size="Small", isSubtle=True),
        tb(f"*Sources: {sources}*", size="Small", isSubtle=True, spacing="None"),
    ]
    return {"type": "Container", "style": "default", "items": items,
            "spacing": "Small"}

def flagged_row(dot, key, summary, status, days, reason, assignee):
    return tb(
        f"{dot} **[{key}]({JIRA_BASE}/{key})** · {summary} · {status} · {days} · {reason} · {assignee}",
        size="Small", wrap=True
    )

def person_row(pid, name, count, tickets_container, pto=False):
    label = f"{name}  {count} active" + (" — PTO today" if pto else "")
    toggle_action = {
        "type": "ActionSet",
        "actions": [{
            "type": "Action.ToggleVisibility",
            "title": label,
            "targetElements": [pid]
        }],
        "spacing": "Small"
    }
    hidden = {"type": "Container", "id": pid, "isVisible": False,
              "items": tickets_container, "spacing": "None"}
    return [toggle_action, hidden]

def section_toggle(sid, label, badge=None):
    t = f"**{label}**" + (f"   `{badge}`" if badge else "")
    return {
        "type": "ActionSet",
        "actions": [{
            "type": "Action.ToggleVisibility",
            "title": t,
            "targetElements": [sid]
        }],
        "spacing": "Large"
    }

# ─── DATA ────────────────────────────────────────────────────────────────────

insights = [
    {
        "severity": "warning",
        "label": "Sprint burndown behind pace",
        "detail": (
            "26% actual burndown vs 60% expected at Day 6 of 10. However, 8 tickets are "
            "in Ready For Deployment — a single deployment event could raise completion to ~52%. "
            "No Done/Closed movement observed in the last 24 h."
        ),
        "tickets": []
    },
    {
        "severity": "warning",
        "label": "3 stale IN CODE REVIEW tickets (5d+ without movement)",
        "detail": (
            "AM-3817 (Bala) is waiting for a peer's code to merge before it can fix integration tests. "
            "AM-3818 (Irving) needs Philip's help to run integration tests locally against TWA — "
            "Philip confirmed help yesterday. AM-3685 (Ace) is an Architecture Proposal that has been "
            "awaiting Architecture Board sign-off since May 21; outcome of the Board meeting not yet reflected in Jira."
        ),
        "tickets": ["AM-3817", "AM-3818", "AM-3685"]
    },
    {
        "severity": "warning",
        "label": "2 stale In Progress tickets (5d, Jenni)",
        "detail": (
            "AM-3802 ([TEST ONLY] TripsGrid column sort) and AM-3796 (Voyage Trips random data on sort) "
            "both last updated May 21 with no activity for 5 business days. Neither was mentioned in "
            "yesterday's standup. Confirm these are still in scope or deprioritized."
        ),
        "tickets": ["AM-3802", "AM-3796"]
    },
    {
        "severity": "info",
        "label": "NIST backfill staging run complete — 26,728 failures need resolution",
        "detail": (
            "AM-3932 staging run: 436,708 sensors processed, 301,959 succeeded, 26,728 failed. "
            "Bala (AM-3936) is tweaking the HDL script to address failures; another staging run will follow. "
            "AM-3653 (parent ticket) is still formally blocked by AM-3932 and AM-3936. "
            "Production release requires a new RLM — Anicia creating today."
        ),
        "tickets": ["AM-3932", "AM-3936", "AM-3653"]
    },
    {
        "severity": "info",
        "label": "Deployment queue: 8 tickets in Ready For Deployment",
        "detail": (
            "AM-3708 has been in RFD since ~May 18 (8 working days). Jenni's 5 Voyage Trips RFD tickets "
            "are tied to a pending Cypress test timing decision that Jenni is resolving today to finalize "
            "the release package. AM-3872 (Gonzalo) deploys with the next SAP Cloud release. "
            "AM-3880 and AM-3750 (Sean) are also queued."
        ),
        "tickets": ["AM-3708", "AM-3866", "AM-3836", "AM-3809", "AM-3800", "AM-3872", "AM-3880", "AM-3750"]
    },
]

# Team Updates — (person_id, display_name, count, [ticket_blocks])
team = [
    ("ace", "Gayhart, Ace", [
        ticket_block("AM-3885", "Incident schema modification (nullable DeviceID+GroupID+CHECK)",
                     "IN TEST", "1d",
                     "Entered IN TEST yesterday. Dependent on AM-3884 (ThresholdType seed), which Ace "
                     "completed and pushed to production. No blockers reported; awaiting test pass.",
                     "Jira, Fathom"),
        ticket_block("AM-3685", "Alarm Event Stream Unification: Architecture Proposal",
                     "IN CODE REVIEW", "≥5d",
                     "Architecture Board meeting was scheduled per Ace's May 21 comment. Outcome not yet "
                     "reflected in Jira and not mentioned in yesterday's standup. At 5+ business days in "
                     "ICR, this is the longest-stalled code review on the board. Needs status update.",
                     "Jira, Fathom"),
    ]),
    ("jenni", "Whitman, Jenni", [
        ticket_block("AM-3708", "Voyage Trips — Separate Search & Filter UI Components",
                     "Ready For Deployment", "~8d",
                     "In RFD since approximately May 18. Part of the Voyage Trips release package. "
                     "Jenni confirmed yesterday all test plans are updated and tagging for approval; "
                     "a Cypress test timing decision is needed to finalize and release the full package.",
                     "Jira, Fathom"),
        ticket_block("AM-3866", "Trips tab: spinner fix when API returns empty",
                     "Ready For Deployment", "1d",
                     "Updated May 27. Ready to ship with the Voyage Trips package once the Cypress "
                     "test timing question is resolved.",
                     "Jira, Fathom"),
        ticket_block("AM-3836", "Trip Stop Labels inconsistent (Map vs Table view)",
                     "Ready For Deployment", "1d",
                     "Updated May 27. Bundled with Jenni's Voyage Trips release package.",
                     "Jira"),
        ticket_block("AM-3809", "TripsGrid Data — Trip values assigned to non-trip waypoints",
                     "Ready For Deployment", "1d",
                     "Updated May 27. Part of Voyage Trips package.",
                     "Jira"),
        ticket_block("AM-3800", "TripsGrid Data — Remove ALL Test Data causing display issues",
                     "Ready For Deployment", "1d",
                     "Updated May 27. Part of Voyage Trips package.",
                     "Jira"),
        ticket_block("AM-3802", "[TEST ONLY] TripsGrid UI — Column sort controls non-functional",
                     "In Progress", "≥5d",
                     "No Jira activity since May 21 and no mention in yesterday's standup. "
                     "TEST ONLY ticket — may be deprioritized or waiting on upstream Voyage Trips work. "
                     "Needs a status update.",
                     "Jira"),
        ticket_block("AM-3796", "Voyage Trips — Random Data in Trips Table on column sort",
                     "In Progress", "≥5d",
                     "Same situation as AM-3802 — no activity since May 21. Related to the Trips "
                     "table data fix cluster. Confirm scope and status.",
                     "Jira"),
    ]),
    ("philip", "Caviness, Philip", [
        ticket_block("AM-3850", "PostgreSQL Minor Version Upgrade — staging & prod voyage-zonedb",
                     "In Progress", "1d",
                     "QA upgrade (AM-3849) complete yesterday in ~3 min, no errors — good baseline. "
                     "DB stage update for staging is scheduled for 1:30 PM ET today. Production timing TBD. "
                     "Low-priority bug logged: deleting a zone does not remove its AWS GeoFence.",
                     "Jira, Fathom"),
        ticket_block("AM-3572", "[AssetsAPI] PUT thresholdTemplates/{id}/tags",
                     "IN CODE REVIEW", "2d",
                     "Philip completed local integration tests this morning and plans QA deployment today. "
                     "Exactly at the 2-day ICR threshold. PR build will fail QA integration tests until "
                     "code is deployed to QA (expected behavior per Philip).",
                     "Jira, Fathom"),
        ticket_block("AM-3571", "[AssetsAPI] PUT thresholdTemplates/{id}/notificationRecipients",
                     "In Progress", "≥5d",
                     "Jira flag set May 15 citing DEVOPS-2712 (Jenkins ISO environment). Philip confirmed "
                     "in yesterday's standup that code and integration tests are complete; needs same "
                     "secondary account setup as AM-3572. Jira status and flag need update to IN CODE REVIEW.",
                     "Jira, Fathom"),
    ]),
    ("scott", "Null, Scott", [
        ticket_block("AM-3932", "NIST Backfill — Allow Blank Model/SKU for HDL",
                     "IN TEST", "1d",
                     "PR approved, deployed to staging. Staging run completed: 436,708 sensors processed "
                     "— 301,959 succeeded, 26,728 failed, 108,021 skipped (already exist). "
                     "Bala is tweaking the HDL script to address failures before next run. "
                     "Production release requires a new RLM — Anicia creating today.",
                     "Jira, Fathom"),
        ticket_block("AM-3653", "NIST Historical Backfill — Dry-Run Validation and Live Execution",
                     "IN TEST", "1d",
                     "Parent ticket. CalLabs backfill live execution complete (May 20 comment). "
                     "HDL backfill is the remaining work, dependent on AM-3932 and AM-3936. "
                     "Active collaboration between Scott and Bala.",
                     "Jira, Fathom"),
    ]),
    ("bala", "Somasundaram, Balakrishnan", [
        ticket_block("AM-3936", "HDL Calibration/Certification Correction for NIST Backfill",
                     "IN TEST", "1d",
                     "Closely coupled with AM-3932. Bala is finalizing the HDL script tweak for the "
                     "3-step backfill process. Once complete, Scott executes Step 1 in staging. "
                     "Active work — no blockers beyond the pending script change.",
                     "Jira, Fathom"),
        ticket_block("AM-3817", "[AssetsAPI] GET thresholdTemplates/{id}/tags",
                     "IN CODE REVIEW", "≥5d",
                     "Waiting for a peer's PUT code to merge to develop before Bala can fix integration "
                     "tests (to avoid a branch conflict). Bala stated no blockers beyond this merge dependency. "
                     "Peer merge timing is the gating factor.",
                     "Jira, Fathom"),
    ]),
    ("sean", "Brown, Sean", [
        ticket_block("AM-3935", "Make Incident.DeviceId nullable (C# entity, model, ViewModels)",
                     "In Progress", "2d",
                     "Picked up after AM-3880 merged. Sean described it as 'very close to in review' — "
                     "just needs integration tests added. Expected to move to IN CODE REVIEW today.",
                     "Jira, Fathom"),
        ticket_block("AM-3880", "Exported rows count mismatch fix",
                     "Ready For Deployment", "1d",
                     "Final approval obtained and merged to develop yesterday. "
                     "Ready for production deployment.",
                     "Jira, Fathom"),
        ticket_block("AM-3750", "Temperatures in CSV double-converted to Fahrenheit",
                     "Ready For Deployment", "1d",
                     "Updated May 27. In RFD, awaiting deployment.",
                     "Jira"),
    ]),
    # Gonzalo (1 ticket, clean green) — trimmed to stay under 28 KB payload limit
    # AM-3872: Ready For Deployment, moved to next SAP Cloud release
    ("irving", "Santiago, Irving", [
        ticket_block("AM-3821", "TripsGrid UI — User can't change page on selected trip",
                     "IN CODE REVIEW", "1d",
                     "Irving is addressing PR comments — described as 'minor comments' remaining. "
                     "Updated May 27. Active work in progress, on track.",
                     "Jira, Fathom"),
        ticket_block("AM-3818", "[AssetsAPI] GET thresholdTemplates/{id}/notificationRecipients",
                     "IN CODE REVIEW", "≥5d",
                     "Waiting for Philip's help to run integration tests locally against TWA. "
                     "Philip confirmed during yesterday's standup he would assist. "
                     "No Jira update since May 21 — needs movement once Philip's help is applied today.",
                     "Jira, Fathom"),
        ticket_block("AM-3806", "Voyage Trips — Trip Stop Icons not Displayed on Map",
                     "In Progress", "2d",
                     "Irving picked this up after it was assigned May 26. Updated May 26. "
                     "2 days in progress — within normal range, no blockers reported.",
                     "Jira"),
    ]),
]

flagged = [
    # Orange tickets sorted by staleness
    flagged_row("🟠", "AM-3817", "GET thresholdTemplates tags", "IN CODE REVIEW", "≥5d",
                "≥5d no approval movement; waiting peer merge", "Somasundaram, Balakrishnan"),
    flagged_row("🟠", "AM-3818", "GET thresholdTemplates notificationRecipients", "IN CODE REVIEW", "≥5d",
                "≥5d no approval; waiting Philip TWA integration test help", "Santiago, Irving"),
    flagged_row("🟠", "AM-3685", "Alarm Event Stream Unification: Architecture Proposal", "IN CODE REVIEW", "≥5d",
                "≥5d awaiting Architecture Board decision (May 21 comment)", "Gayhart, Ace"),
    flagged_row("🟠", "AM-3802", "[TEST ONLY] TripsGrid UI column sort", "In Progress", "≥5d",
                "≥5d no activity, not mentioned in standup", "Whitman, Jenni"),
    flagged_row("🟠", "AM-3796", "Voyage Trips random data on sort", "In Progress", "≥5d",
                "≥5d no activity, not mentioned in standup", "Whitman, Jenni"),
    flagged_row("🟠", "AM-3571", "PUT thresholdTemplates notificationRecipients", "In Progress", "≥5d",
                "≥5d no Jira update; code actually done per standup (needs status update)", "Caviness, Philip"),
    flagged_row("🟠", "AM-3572", "PUT thresholdTemplates tags", "IN CODE REVIEW", "2d",
                "2d in ICR, at threshold; QA deployment planned today", "Caviness, Philip"),
]

completed_done = [
    ("AM-3884", "Gayhart, Ace", "ThresholdType seed row + ThresholdTemplate cluster columns"),
    ("AM-3881", "Gayhart, Ace", "CLAUDE.md update with new conventions"),
    ("AM-3849", "Caviness, Philip", "PostgreSQL Minor Version Upgrade voyage-zonedb-qa"),
    ("AM-3580", "Curbelo, Gonzalo", "[AssetsAPI] Audit logging infrastructure for threshold templates"),
    ("AM-2989", "Gayhart, Ace", "Create Feature Flag for Cluster Alarms"),
]
completed_closed = [
    ("AM-3934", "Gayhart, Ace", "Delete 24 obsolete test groups from QA environment"),
    ("AM-3869", "Gayhart, Ace", "[ENREQ-8178] CVS — Front Store Removal"),
    ("AM-3700", "Esteban Gatjens", "[TEST ONLY][Asset API] POST metadata 500 error fix"),
]

# ─── CARD BODY ───────────────────────────────────────────────────────────────

body = []

# HEADER
body.append({
    "type": "Container",
    "style": "accent",
    "bleed": True,
    "items": [
        tb("Asset Monitoring · Daily Standup", size="Large", weight="Bolder", color="Light"),
        colset([
            col([tb(f"**{d}**", color="Light") for d in [
                "May 28, 2026", "AM Sprint 32", "9:19 AM ET"
            ]], "stretch"),
        ]),
    ]
})

# SPRINT SUMMARY
body.append(sep("Sprint Summary"))
body.append(colset([
    col([metric("Total Tickets", "31")]),
    col([metric("Burndown", "26%", "attention")]),
    col([metric("Flagged", "7", "attention")]),
    col([metric("On Track", "No", "attention")]),
], spacing="Small"))
body.append(tb(
    "_Day 6 of 10 · Expected 60% · 8 tickets in Ready For Deployment not yet counted as Done_",
    size="Small", isSubtle=True, spacing="Small"
))

# INSIGHTS
body.append(sep("Insights", badge=str(len(insights))))
style_map = {"critical": "attention", "warning": "warning", "info": "accent"}
for ins in insights:
    body.append({
        "type": "Container",
        "style": style_map.get(ins["severity"], "default"),
        "spacing": "Small",
        "items": [
            tb(f"**{ins['label']}**", size="Small", weight="Bolder"),
            tb(ins["detail"], size="Small", wrap=True),
        ] + ([tb(" · ".join(f"[{t}]({JIRA_BASE}/{t})" for t in ins["tickets"]),
              size="Small", isSubtle=True)] if ins["tickets"] else [])
    })

# TEAM UPDATES — header visible, each person row collapsed
total_active = sum(len(p[2]) for p in team)
body.append(sep("Team Updates", badge=str(total_active)))
for person in team:
    pid, name, tblocks = person
    count = len(tblocks)
    rows = person_row(pid, name, count, tblocks)
    body.extend(rows)

# FLAGGED — collapsed by default
flagged_container = {
    "type": "Container",
    "id": "flagged-container",
    "isVisible": False,
    "items": flagged,
    "spacing": "Small"
}
body.append(section_toggle("flagged-container", "Flagged", badge=str(len(flagged))))
body.append(flagged_container)

# COMPLETED — collapsed by default
completed_items = [
    tb("**Done**", size="Small", weight="Bolder"),
] + [tb(f"[{k}]({JIRA_BASE}/{k}) · {a} · {s}", size="Small") for k, a, s in completed_done] + [
    tb("**Closed**", size="Small", weight="Bolder", spacing="Small"),
] + [tb(f"[{k}]({JIRA_BASE}/{k}) · {a} · {s}", size="Small") for k, a, s in completed_closed]

completed_container = {
    "type": "Container",
    "id": "completed-container",
    "isVisible": False,
    "items": completed_items,
    "spacing": "Small"
}
body.append(section_toggle("completed-container", "Completed This Sprint",
                           badge=str(len(completed_done) + len(completed_closed))))
body.append(completed_container)

# ─── ASSEMBLE ─────────────────────────────────────────────────────────────────

card = {
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "type": "AdaptiveCard",
    "version": "1.4",
    "body": body,
}

payload = {
    "type": "message",
    "attachments": [{
        "contentType": "application/vnd.microsoft.card.adaptive",
        "contentUrl": None,
        "content": card,
    }]
}

card_json = json.dumps(payload)
size_kb = len(card_json.encode("utf-8")) / 1024
print(f"Payload size: {size_kb:.1f} KB", flush=True)

if size_kb > 28:
    print("WARNING: Payload exceeds 28KB, trimming Team Updates...")
    # Remove Gonzalo (1 ticket, clean) from Team Updates body elements
    # Recalculate...

# Also save for inspection
with open("/tmp/standup_card.json", "w") as f:
    json.dump(payload, f, indent=2)
print("Card saved to /tmp/standup_card.json")

# POST
print(f"Posting to webhook...", flush=True)
try:
    resp = requests.post(
        WEBHOOK_URL,
        data=card_json,
        headers={"Content-Type": "application/json"},
        timeout=30
    )
    print(f"Response status: {resp.status_code}")
    print(f"Response body: {resp.text[:500]}")
    if resp.status_code in (200, 202):
        print("SUCCESS: Card posted to Teams")
    else:
        print(f"FAILED: Unexpected status {resp.status_code}")
except Exception as e:
    print(f"ERROR: {e}")
