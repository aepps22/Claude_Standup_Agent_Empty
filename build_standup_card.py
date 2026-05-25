#!/usr/bin/env python3
import json, urllib.request, sys

WEBHOOK = "https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f/triggers/manual/paths/invoke?api-version=1&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"

def tb(text, size="Default", weight="Default", color=None, subtle=False, wrap=True, sp="Small"):
    b = {"type":"TextBlock","text":text,"wrap":wrap,"size":size,"weight":weight,"spacing":sp}
    if color: b["color"] = color
    if subtle: b["isSubtle"] = True
    return b

def hdr(text, color="Accent", sp="Medium"):
    return tb(text, size="Small", weight="Bolder", color=color, subtle=False, sp=sp)

def ticket(key, title, status, days, narrative, sources):
    t = title if len(title)<=54 else title[:51]+"..."
    return {"type":"Container","style":"default","spacing":"Small","items":[
        tb(f"**{key}** · {t}", size="Small", weight="Bolder", color="Accent", sp="Small"),
        tb(f"{status} · {days}d", size="Small", subtle=True, sp="None"),
        tb(narrative, size="Small", sp="Small"),
        tb(f"Sources: {sources}", size="Small", subtle=True, sp="Small"),
    ]}

def person(name, n, tickets_list):
    return {"type":"Container","spacing":"Small","items":[
        tb(f"**{name}**  {n} active", size="Small", weight="Bolder", sp="Small"),
        {"type":"ActionSet","actions":[{
            "type":"Action.ShowCard","title":"▾ Show tickets",
            "card":{"type":"AdaptiveCard","body":tickets_list}
        }]}
    ]}

def insight(severity, label, detail, tickets):
    style = {"critical":"attention","warning":"warning","info":"accent"}[severity]
    items = [tb(f"**{label}**", size="Small", weight="Bolder", sp="None"),
             tb(detail, size="Small", sp="None")]
    if tickets:
        items.append(tb("Tickets: "+", ".join(tickets), size="Small", subtle=True, sp="Small"))
    return {"type":"Container","style":style,"spacing":"Small","items":items}

def flagrow(key, summary, status, days, reason, assignee):
    s = summary if len(summary)<=48 else summary[:45]+"..."
    return {"type":"ColumnSet","spacing":"Small","columns":[
        {"type":"Column","width":"auto","items":[tb("●","Small",color="Warning",sp="None")]},
        {"type":"Column","width":"stretch","items":[
            tb(f"**{key}** · {s} · {status} · {days}d · {reason} · *{assignee}*","Small",sp="None")
        ]}
    ]}

def flagrow_unassigned(key, summary, status, days, reason):
    s = summary if len(summary)<=48 else summary[:45]+"..."
    return {"type":"ColumnSet","spacing":"Small","columns":[
        {"type":"Column","width":"auto","items":[tb("○","Small",subtle=True,sp="None")]},
        {"type":"Column","width":"stretch","items":[
            tb(f"**{key}** · {s} · {status} · {days}d · {reason} · *Unassigned*","Small",sp="None")
        ]}
    ]}

# ── INSIGHTS ─────────────────────────────────────────────────────────────────
insights = [
    insight("critical","DEVOPS-2712 blocks 2 engineers — 10 days and counting",
        "AM-3571 (Philip, In Progress) and AM-3818 (Irving, IN Code Review) both flagged 'blocked by DEVOPS-2712' since May 15. Same external DevOps dependency is stalling two separate API endpoints. No movement since the flag was added.",
        ["AM-3571","AM-3818"]),
    insight("critical","AWS PostgreSQL deadline May 31 — no progress on AM-3849 + AM-3850",
        "Both voyage-zonedb QA and staging/prod upgrades (Highest priority) are still Selected for Dev with last activity May 12. Mandatory AWS minor version deadline is 6 days away. No PROD ticket, no active owner.",
        ["AM-3849","AM-3850"]),
    insight("warning","AM-3572 shows IN CODE REVIEW but is still in active development",
        "Philip said Friday he is still working on Precipio DB health-check infrastructure for integration tests — no active PR open yet. This is a status/code mismatch that affects Sprint 32 velocity reporting.",
        ["AM-3572"]),
    insight("warning","7 tickets in RFD — AM-3708 QA approval is the single blocker for SSBD-Cloud 4.72.0",
        "Jenni has 5 Trips tickets + Sean's AM-3750 + Gonzalo's AM-3580 queued for deployment. AM-3708 test plan approval by Orlando has been outstanding 10 days and is gating all of RLM-849.",
        ["AM-3708","AM-3800","AM-3809","AM-3836","AM-3866","AM-3750","AM-3580"]),
    insight("warning","AM-3685 Architecture Proposal: 35 days IN CODE REVIEW, formal impediment",
        "Entered IN CODE REVIEW on April 20 — 35 days ago. Architecture Board meeting scheduled per May 21 comment. 7 unresolved Confluence inline comments remain. Board outcome must be recorded to formally unblock AM-3685 and downstream AM-3386.",
        ["AM-3685"]),
    insight("info","US Memorial Day today — reduced team; Assets API v1.14 may slip to Tuesday",
        "Ace confirmed Friday the US team is out today. Gonzalo planned Assets API v1.14 release for Monday. International team members available. Recommend confirming release timing before proceeding.",
        []),
]

# ── TICKET SYNTHESES ─────────────────────────────────────────────────────────
philip = [
    ticket("AM-3571","PUT /thresholdTemplates/{id}/notificationRecipients","In Progress",7,
        "7 days In Progress with DEVOPS-2712 blocker flag (since May 15). Philip's standup focus was entirely on AM-3572 integration tests; no verbal update on this ticket. External dependency needs resolution or escalation to unblock both AM-3571 and AM-3818.",
        "Jira"),
    ticket("AM-3572","PUT /thresholdTemplates/{id}/tags","IN CODE REVIEW",13,
        "13 days IN CODE REVIEW + status/code mismatch. Philip said Friday he's still working on Precipio DB health-check infrastructure for integration tests — no active PR likely open yet. Actual work is still In Progress.",
        "Jira, Fathom"),
    ticket("AM-3850","PostgreSQL Minor Upgrade voyage-zonedb staging & prod","Selected for Dev",11,
        "Highest priority. Mandatory AWS deadline May 31 (6 days). 11 days in Selected for Dev with last activity May 12. No PROD ticket, no owner action since then. Requires downtime planning — needs immediate attention today.",
        "Jira"),
    ticket("AM-3849","PostgreSQL Minor Upgrade voyage-zonedb-qa (Ta-test)","Selected for Dev",11,
        "Same urgency as AM-3850 — 11 days Selected for Dev since May 14. QA upgrade should precede staging/prod. Both tickets idle since May 12. Philip needs to act this week to meet the May 31 mandatory AWS deadline.",
        "Jira"),
]

scott = [
    ticket("AM-3932","NIST Backfill: Allow Blank Model/SKU on Calibrated Sensors","In Progress",3,
        "Created Friday after analysis of 436,708 HDL sensor rows revealed many have blank model numbers but valid S3 PDFs. Scott is implementing ?backfill=true on POST /api/nist/v2/calibrated/sensors, mirroring the AM-3823 pattern. Coordinating with Bala before moving to staging.",
        "Jira, Fathom"),
    ticket("AM-3653","NIST Historical Backfill: Dry-Run Validation and Live Execution","IN TEST",3,
        "CalLabs backfill completed (134,039 sensors processed, 133,818 succeeded). HDL live execution is next but depends on AM-3932 (calibrated endpoint fix, currently In Progress). Will advance once AM-3932 merges.",
        "Jira, Fathom"),
]

irving = [
    ticket("AM-3821","TripsGrid UI - Can Not Change Page When Trip Point Selected","IN CODE REVIEW",4,
        "In code review ~4 days. AC updated May 19 (Waypoint icon states added, AC-1 scope reduced by Charles Weldon). Reviewers should verify alignment with the updated acceptance criteria scope.",
        "Jira"),
    ticket("AM-3818","GET /thresholdTemplates/{id}/notificationRecipients","IN CODE REVIEW",12,
        "12 days IN CODE REVIEW with DEVOPS-2712 blocker flag — the GET counterpart to Philip's AM-3571 PUT. Both stalled on the same external dependency since May 13. Irving active on Cluster Alarms Confluence design work in parallel.",
        "Jira"),
]

ace = [
    ticket("AM-3885","Incident schema: nullable DeviceID + GroupID + CHECK constraint","In Progress",4,
        "Foundation schema ticket for Cluster Alarms Phase 1. Ace picked up cluster alarm tickets after completing AM-2989 and AM-3881 on Friday. Blocks AM-3886, AM-3887, AM-3891. 4 days in progress, active work.",
        "Jira, Fathom"),
    ticket("AM-3884","ThresholdType seed row + ThresholdTemplate cluster columns","IN CODE REVIEW",5,
        "Companion to AM-3885, adding cluster column seeds and ThresholdTemplate schema additions. In code review ~5 days. Last comment May 22 re: test case coverage. Active review ongoing.",
        "Jira"),
    ticket("AM-3685","Alarm Event Stream Unification: Architecture Proposal","IN CODE REVIEW",35,
        "35 days IN CODE REVIEW since April 20 — the longest-stalled ticket on the board. Impediment flag active. Architecture Board meeting scheduled per May 21 comment. 7 unresolved inline Confluence comments on the formal doc. Board outcome must be recorded to unblock.",
        "Jira"),
]

bala = [
    ticket("AM-3817","GET /thresholdTemplates/{id}/tags","IN CODE REVIEW",6,
        "6 days IN CODE REVIEW. Bala said Friday he's 'wrapping up local tests and will raise the PR again' — current review status is stale and likely reflects a prior closed PR. Expect a fresh PR submission this week.",
        "Jira, Fathom"),
]

sean = [
    ticket("AM-3880","[UI] Exported rows do not match rows in table","IN CODE REVIEW",3,
        "Moved to IN CODE REVIEW May 22 (3 days). Split from AM-3750. Sean has fix committed, working on test plan and Cypress tests that will also cover AM-3750 cases. Active development continuing alongside review.",
        "Jira, Fathom"),
    ticket("AM-3750","Temperatures in Trips CSV double-converted to Fahrenheit","Ready For Deploy",2,
        "In RFD with one change request noted Friday by Sean — once resolved, ready to merge. Bug confirmed in production. Part of SSBD-Cloud 4.72.0 / RLM-849.",
        "Jira, Fathom"),
]

jenni = [
    ticket("AM-3802","[TEST ONLY] TripsGrid UI - Column Sort Controls Non-Functional","In Progress",6,
        "6 days In Progress (entered May 19). Low priority, test-only ticket. Last comment April 24. No mention in Friday standup. Likely deprioritized behind the active RFD queue.",
        "Jira"),
    ticket("AM-3796","Voyage Trips - Random Data Stored in Trips Table on Sort","In Progress",6,
        "6 days In Progress (entered May 19). Last comment May 5. No mention in Friday standup. Jenni has been productive on 5 other Trips tickets now in RFD, but AM-3796 and AM-3802 remain stale.",
        "Jira"),
    ticket("AM-3708","Voyage Trips - Separate Search & Filter UI Components","Ready For Deploy",10,
        "In RFD ~10 days. Orlando De La Mota's QA test plan approval outstanding since May 15 — this is the single gating item for SSBD-Cloud 4.72.0 / RLM-849. Needs resolution today.",
        "Jira"),
    ticket("AM-3866","Trips tab: spinner never resolves + non-trip data shown","Ready For Deploy",5,
        "Filed May 18, rapid turnaround to RFD. Part of SSBD-Cloud 4.72.0 / RLM-849. Waiting behind AM-3708 test plan approval.",
        "Jira"),
    ticket("AM-3836","Trip Stop Labels Inconsistent: Map vs Table View","Ready For Deploy",5,
        "In RFD ~5 days. Part of SSBD-Cloud 4.72.0 / RLM-849. Ready to deploy.",
        "Jira"),
    ticket("AM-3809","TripsGrid Data - Assigns Trip Values to Every Waypoint","Ready For Deploy",5,
        "In RFD ~5 days. Highest priority. Part of SSBD-Cloud 4.72.0 / RLM-849.",
        "Jira"),
    ticket("AM-3800","TripsGrid Data - Remove ALL Test Data causing display issues","Ready For Deploy",5,
        "In RFD ~5 days. Highest priority. Part of SSBD-Cloud 4.72.0 / RLM-849.",
        "Jira"),
]

gonzalo = [
    ticket("AM-3872","[ENREQ-8019] Unable to Download/Save NIST Certs After First Attempt","Selected for Dev",6,
        "Gonzalo self-assigned Friday. In Selected for Dev 6 days. Customer-reported issue linked to ENREQ-8019 and PROD-3961. Gonzalo also managing Assets API v1.14 release planned for today (may slip to Tuesday given holiday).",
        "Jira, Fathom"),
    ticket("AM-3580","Audit logging infrastructure for threshold templates","Ready For Deploy",4,
        "Cleared code review; QA-verified May 21. In RFD ~4 days. Targeted for Assets API v1.14 release. Ready to go.",
        "Jira"),
]

# ── FLAGGED SECTION CONTENT ───────────────────────────────────────────────────
flagged_body = [
    hdr("FLAGGED — 10 tickets", color="Attention", sp="None"),
    hdr("● Warning (8)", color="Warning", sp="Medium"),
    flagrow("AM-3685","Alarm Event Stream Unification: Architecture Proposal","IN CODE REVIEW",35,"Impediment — 35 days","Gayhart, Ace"),
    flagrow("AM-3572","PUT /thresholdTemplates/{id}/tags","IN CODE REVIEW",13,"Status/code mismatch","Caviness, Philip"),
    flagrow("AM-3818","GET /thresholdTemplates/{id}/notificationRecipients","IN CODE REVIEW",12,"DEVOPS-2712 blocked","Santiago, Irving"),
    flagrow("AM-3571","PUT /thresholdTemplates/{id}/notificationRecipients","In Progress",7,"DEVOPS-2712 blocked","Caviness, Philip"),
    flagrow("AM-3817","GET /thresholdTemplates/{id}/tags","IN CODE REVIEW",6,"PR stale per standup","Somasundaram, Balakrishnan"),
    flagrow("AM-3802","[TEST ONLY] TripsGrid UI - Column Sort Non-Functional","In Progress",6,"Stale, no activity","Whitman, Jenni"),
    flagrow("AM-3796","Voyage Trips - Random Data on Sort","In Progress",6,"Stale, no activity","Whitman, Jenni"),
    flagrow("AM-3708","Voyage Trips - Search & Filter UI Components","Ready For Deploy",10,"QA test plan pending 10d","Whitman, Jenni"),
    hdr("○ Unassigned (2)", color="Default", sp="Medium"),
    flagrow_unassigned("AM-3806","TripsMap - Trip Stop Icons not Displayed on Map","Selected for Dev","20d","Highest priority, no owner"),
    flagrow_unassigned("AM-3935","Make Incident.DeviceId nullable in C# entity + ViewModels","Refine","3d","New ticket awaiting assignment"),
]

# ── COMPLETED SECTION CONTENT ─────────────────────────────────────────────────
completed_body = [
    hdr("COMPLETED THIS SPRINT — 5 tickets", color="Good", sp="None"),
    tb("Done", size="Small", weight="Bolder", sp="Medium"),
    tb("AM-3881 · Gayhart, Ace · [AssetsAPI] Update CLAUDE.md with new conventions","Small",subtle=True,sp="Small"),
    tb("AM-2989 · Gayhart, Ace · Create Feature Flag for Cluster Alarms","Small",subtle=True,sp="Small"),
    tb("Closed", size="Small", weight="Bolder", sp="Medium"),
    tb("AM-3934 · Gayhart, Ace · Delete 24 obsolete test groups from QA environment","Small",subtle=True,sp="Small"),
    tb("AM-3869 · Gayhart, Ace · [ENREQ-8178] CVS - Front Store Removal","Small",subtle=True,sp="Small"),
    tb("AM-3700 · Gatjens, Esteban · [TEST ONLY] POST /assets/{id}/metadata 500 error","Small",subtle=True,sp="Small"),
]

# ── BODY ─────────────────────────────────────────────────────────────────────
body = []

# Header
body.append({"type":"Container","style":"emphasis","spacing":"None","items":[
    {"type":"ColumnSet","columns":[{"type":"Column","width":"stretch","items":[
        tb("Asset Monitoring — Daily Standup","Large","Bolder",sp="None"),
        tb("May 25, 2026  ·  AM Sprint 32  ·  9:30 AM ET",subtle=True,sp="None"),
    ]}]}
]})

# Sprint Summary
body.append({"type":"Container","spacing":"Medium","items":[
    hdr("SPRINT SUMMARY", sp="None"),
    {"type":"ColumnSet","spacing":"Small","columns":[
        {"type":"Column","width":"1","items":[
            tb("30","ExtraLarge","Bolder",sp="None",wrap=False),
            tb("Total","Small",subtle=True,sp="None",wrap=False),
        ],"horizontalAlignment":"Center"},
        {"type":"Column","width":"1","items":[
            tb("17%","ExtraLarge","Bolder",color="Good",sp="None",wrap=False),
            tb("Burndown","Small",subtle=True,sp="None",wrap=False),
        ],"horizontalAlignment":"Center"},
        {"type":"Column","width":"1","items":[
            tb("10","ExtraLarge","Bolder",color="Attention",sp="None",wrap=False),
            tb("Flagged","Small",subtle=True,sp="None",wrap=False),
        ],"horizontalAlignment":"Center"},
        {"type":"Column","width":"1","items":[
            tb("Yes","ExtraLarge","Bolder",color="Good",sp="None",wrap=False),
            tb("On Track","Small",subtle=True,sp="None",wrap=False),
        ],"horizontalAlignment":"Center"},
    ]}
]})

# Insights
body.append(hdr(f"INSIGHTS   6"))
for i in insights:
    body.append(i)

# Team Updates
body.append(hdr("TEAM UPDATES   8 assignees"))
for name, n, tix in [
    ("Caviness, Philip", 4, philip),
    ("Null, Scott", 2, scott),
    ("Santiago, Irving", 2, irving),
    ("Gayhart, Ace", 3, ace),
    ("Somasundaram, Balakrishnan", 1, bala),
    ("Brown, Sean", 2, sean),
    ("Whitman, Jenni", 7, jenni),
    ("Curbelo, Gonzalo", 2, gonzalo),
]:
    body.append(person(name, n, tix))

# ── CARD ─────────────────────────────────────────────────────────────────────
card = {
    "type":"AdaptiveCard",
    "$schema":"http://adaptivecards.io/schemas/adaptive-card.json",
    "version":"1.4",
    "msteams":{"width":"Full"},
    "body": body,
    "actions":[
        {"type":"Action.ShowCard","title":"⚠ Flagged  (10)",
         "card":{"type":"AdaptiveCard","body":flagged_body}},
        {"type":"Action.ShowCard","title":"✓ Completed This Sprint  (5)",
         "card":{"type":"AdaptiveCard","body":completed_body}},
    ]
}

payload = {
    "type":"message",
    "attachments":[{
        "contentType":"application/vnd.microsoft.card.adaptive",
        "contentUrl":None,
        "content":card
    }]
}

payload_json = json.dumps(payload, ensure_ascii=False)
size_kb = len(payload_json.encode("utf-8")) / 1024
print(f"Card size: {size_kb:.1f} KB", file=sys.stderr)

if size_kb > 28:
    print("TRIM step 1 — removing all-green assignees (Scott, Sean, Gonzalo)", file=sys.stderr)
    # All-green: Scott (no flagged), Sean (no flagged), Gonzalo (no flagged)
    green_names = ["Null, Scott", "Brown, Sean", "Curbelo, Gonzalo"]
    body_trimmed = []
    skip_next_person = False
    for item in body:
        item_str = json.dumps(item)
        if any(f"**{n}**" in item_str for n in green_names):
            skip_next_person = True
            continue
        body_trimmed.append(item)
    card["body"] = body_trimmed
    payload["attachments"][0]["content"] = card
    payload_json = json.dumps(payload, ensure_ascii=False)
    size_kb = len(payload_json.encode("utf-8")) / 1024
    print(f"After trim step 1: {size_kb:.1f} KB", file=sys.stderr)

if size_kb > 28:
    print("TRIM step 2 — shortening narratives", file=sys.stderr)
    def trim_node(node):
        """Recursively shorten narrative TextBlocks inside ticket containers."""
        if not isinstance(node, dict):
            return
        # If this is a ticket block (Container style=default with 4 text children)
        if node.get("type") == "Container" and node.get("style") == "default":
            sub = node.get("items", [])
            if len(sub) >= 3 and sub[2].get("type") == "TextBlock" and not sub[2].get("isSubtle"):
                t = sub[2].get("text", "")
                if len(t) > 90:
                    cut = t.find(".", 60)
                    sub[2]["text"] = t[:cut+1] if 60 < cut < 140 else t[:90]+"…"
        # Recurse into items
        for child in node.get("items", []):
            trim_node(child)
        # Recurse into ActionSet actions / ShowCard
        for action in node.get("actions", []):
            trim_node(action)
        if "card" in node:
            for child in node["card"].get("body", []):
                trim_node(child)
    for item in card["body"]:
        trim_node(item)
    # Also trim flagged/completed in main actions
    for action in card.get("actions", []):
        trim_node(action)
    payload["attachments"][0]["content"] = card
    payload_json = json.dumps(payload, ensure_ascii=False)
    size_kb = len(payload_json.encode("utf-8")) / 1024
    print(f"After trim step 2: {size_kb:.1f} KB", file=sys.stderr)

# Write payload to file for inspection
with open("/tmp/standup_payload.json","w") as f:
    f.write(payload_json)
print(f"Payload written to /tmp/standup_payload.json ({size_kb:.1f} KB)", file=sys.stderr)

# POST
data = payload_json.encode("utf-8")
req = urllib.request.Request(WEBHOOK, data=data, method="POST")
req.add_header("Content-Type","application/json")
try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        body_resp = resp.read().decode()
        print(f"HTTP {resp.status}: {body_resp}")
except urllib.error.HTTPError as e:
    body_resp = e.read().decode()
    print(f"HTTP ERROR {e.code}: {body_resp}")
except Exception as e:
    print(f"ERROR: {e}")
