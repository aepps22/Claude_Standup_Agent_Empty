#!/usr/bin/env python3
import json, urllib.request, urllib.error, sys

WEBHOOK = "https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f/triggers/manual/paths/invoke?api-version=1&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"

def tb(text, **kw):
    return {"type": "TextBlock", "text": text, "wrap": True, **kw}

def column(*items, width="auto"):
    return {"type": "Column", "width": width, "items": list(items)}

def colset(*cols, spacing=None):
    d = {"type": "ColumnSet", "columns": list(cols)}
    if spacing: d["spacing"] = spacing
    return d

def ctr(items, style=None, id=None, isVisible=None, spacing=None, selectAction=None):
    d = {"type": "Container", "items": list(items)}
    if style:                 d["style"] = style
    if id:                    d["id"] = id
    if isVisible is not None: d["isVisible"] = isVisible
    if spacing:               d["spacing"] = spacing
    if selectAction:          d["selectAction"] = selectAction
    return d

def aset(*actions):
    return {"type": "ActionSet", "actions": list(actions)}

def toggle(title, *target_ids):
    return {"type": "Action.ToggleVisibility", "title": title,
            "targetElements": list(target_ids)}

def jira_url(key):
    return f"https://smartsensebydigi.atlassian.net/browse/{key}"

def tkt(key, title, status, days, note):
    day_color = "warning" if days >= 4 else "default"
    return ctr([
        colset(
            column(tb(f"[{key}]({jira_url(key)})", color="accent", size="small", weight="bolder"), width="auto"),
            column(tb(f"**{title}**", size="small"), width="stretch"),
            column(tb(status, size="small", isSubtle=True),
                   tb(f"{days}d", size="small", color=day_color), width="auto")
        ),
        tb(note, size="small", spacing="none")
    ])

def flag_row(key, summary, status, days, reason, assignee):
    return ctr([
        colset(
            column(tb("●", color="warning", size="small"), width="auto"),
            column(tb(f"[{key}]({jira_url(key)})", color="accent", size="small"), width="auto"),
            column(tb(f"**{summary}**", size="small"), width="stretch"),
            column(tb(status, size="small", isSubtle=True), width="auto")
        ),
        tb(f"{days}d  ·  {reason}  ·  {assignee}", size="small", isSubtle=True, spacing="none")
    ])

def done_row(key, assignee, summary):
    return tb(f"[{key}]({jira_url(key)}) ({assignee}) — {summary}", size="small")

def person_row(name, label, ticket_id):
    return ctr([tb(f"**{name}**  ·  {label}")],
               selectAction=toggle("▼", ticket_id))

# ── BUILD BODY ───────────────────────────────────────────────────────────────

body = []

# HEADER
body.append(ctr([
    tb("Asset Monitoring — Daily Standup", size="large", weight="bolder"),
    colset(
        column(tb("**June 2, 2026**"), width="stretch"),
        column(tb("AM Sprint 32", isSubtle=True), width="auto"),
        column(tb("9:30 AM ET", isSubtle=True), width="auto")
    )
], style="emphasis"))

# SPRINT SUMMARY
body.append(tb("**SPRINT SUMMARY**", weight="bolder", spacing="medium"))
body.append(colset(
    column(tb("**44**",  size="extraLarge", weight="bolder", horizontalAlignment="Center"),
           tb("Total",  size="small", isSubtle=True, horizontalAlignment="Center"), width="stretch"),
    column(tb("**66%**", size="extraLarge", weight="bolder", color="warning", horizontalAlignment="Center"),
           tb("Burndown", size="small", isSubtle=True, horizontalAlignment="Center"),
           tb("exp. 90% (Day 9/10)", size="small", color="warning", horizontalAlignment="Center"), width="stretch"),
    column(tb("**6**",  size="extraLarge", weight="bolder", color="attention", horizontalAlignment="Center"),
           tb("Flagged", size="small", isSubtle=True, horizontalAlignment="Center"), width="stretch"),
    column(tb("**No**", size="extraLarge", weight="bolder", color="attention", horizontalAlignment="Center"),
           tb("On Track", size="small", isSubtle=True, horizontalAlignment="Center"), width="stretch")
))

# INSIGHTS
body.append(colset(
    column(tb("**🔍 INSIGHTS**", weight="bolder"), width="stretch"),
    column(tb("5", weight="bolder", color="attention"), width="auto"),
    spacing="medium"
))

body.append(ctr([
    tb("**Sprint ends tomorrow — 15 tickets still active**", weight="bolder"),
    tb("Day 9 of 10. Burndown is 66% vs expected 90%. The June 1 ssbd-cloud release cleared 19 tickets in one batch, but 15 tickets remain across In Progress, Code Review, In Test, and Ready For Deployment. Today is the last full working day of the sprint.", size="small")
], style="attention", spacing="none"))

body.append(ctr([
    tb("**ssbd-cloud release gated on Testim fixes + missing CalLab test instructions**", weight="bolder"),
    tb("Sara is fixing Testim failures caused by QA account reconfiguration. Jenni is waiting on CalLab documentation to complete the final manual test — no one on the team currently knows where it lives. AM-3953 also has no linked TestRail test cases (Emily flagged June 1). [Fathom]", size="small")
], style="attention", spacing="none"))

body.append(ctr([
    tb("**Shared DEVOPS-2712 blocker: AM-3571 (Philip) + AM-3818 (Irving) — 12 days stale**", weight="bolder"),
    tb("Both tickets carry a 'Blocked by DEVOPS-2712' flag added May 15. No Jira update on either since May 21. Resolving this DevOps issue unblocks both tickets simultaneously. Status check needed today.", size="small")
], style="warning", spacing="none"))

body.append(ctr([
    tb("**AM-3817 PR awaiting Ace's review — Bala named as blocked**", weight="bolder"),
    tb("Bala confirmed in yesterday's standup he raised a PR for AM-3817 (GET threshold template tags) after fixing a failing test. Ace was explicitly assigned the action item to review and approve today. [Fathom action item]", size="small")
], style="warning", spacing="none"))

body.append(ctr([
    tb("**AM-3886 (4d, no review activity) blocks cluster alarm chain AM-3888 + AM-3889**", weight="bolder"),
    tb("Ace's AM-3886 (ClusterAlarmMember table) has been in code review since May 29 with no comments. It gates Gonzalo's AM-3888 and Ace's own AM-3889. Prioritizing this review today keeps the cluster alarm feature moving.", size="small")
], style="warning", spacing="none"))

# TEAM UPDATES
body.append(colset(
    column(tb("**👥 TEAM UPDATES**", weight="bolder"), width="stretch"),
    column(tb("8", weight="bolder", isSubtle=True), width="auto"),
    spacing="medium"
))

# Gayhart, Ace
body.append(person_row("Gayhart, Ace", "3 active", "ace-tix"))
body.append(ctr([
    tkt("AM-3889", "Add cluster detection module to DHC", "In Progress", 1,
        "All blockers (AM-3884, AM-3887, AM-2989) are Done. AM-3886 (IN CODE REVIEW) is the current upstream gate. Ace confirmed active work in yesterday's standup.  Sources: Jira, Fathom"),
    tkt("AM-3886", "Add ClusterAlarmMember table", "IN CODE REVIEW", 4,
        "PRs raised last week; no Jira activity or comments in 4 days. Blocks AM-3888 and AM-3892. Reviewing today unblocks the cluster alarm chain.  Sources: Jira, Fathom"),
    tkt("AM-3685", "Alarm Event Stream Unification: Architecture Proposal", "IN TEST", 4,
        "Architecture board 'mostly approved' per May 29 comment. Ace added supporting documentation and awaits Matt Stowe's response. Gate: Stowe's reply.  Sources: Jira, Fathom"),
], id="ace-tix", isVisible=False))

# Santiago, Irving
body.append(person_row("Santiago, Irving", "3 active", "irving-tix"))
body.append(ctr([
    tkt("AM-3806", "[TEST ONLY] Voyage Trip Stop Icons Not Displayed", "In Progress", 1,
        "Marked TEST ONLY by Anicia on June 1. Irving believes issue is not reproducible; he and Charles to verify in QA around noon. If confirmed working, ticket closes with no code changes.  Sources: Jira, Fathom"),
    tkt("AM-3818", "[AssetsAPI] GET notification recipients", "IN CODE REVIEW", 12,
        "Blocked by DEVOPS-2712 since May 15; last Jira update May 21 (12 days). Irving still working through PR issues per standup. Resolution of DEVOPS-2712 unblocks both AM-3818 and AM-3571.  Sources: Jira, Fathom"),
    tkt("AM-3821", "TripsGrid UI — User Cannot Change Page When Trip Point Selected", "IN TEST", 1,
        "Moved to IN TEST by Irving in yesterday's standup. Waiting for TRC testing before in-game testing can proceed. No blockers beyond TRC dependency.  Sources: Jira, Fathom"),
], id="irving-tix", isVisible=False))

# Caviness, Philip
body.append(person_row("Caviness, Philip", "2 active", "philip-tix"))
body.append(ctr([
    tkt("AM-3571", "[AssetsAPI] PUT notification recipients", "In Progress", 12,
        "Blocked by DEVOPS-2712 since May 15; Jira last updated May 21 (12d). Philip confirmed active work in standup but reported a D: drive hardware failure slowing local dev. Shares the DEVOPS-2712 blocker with AM-3818.  Sources: Jira, Fathom"),
    tkt("AM-3572", "[AssetsAPI] PUT threshold template tags", "IN CODE REVIEW", 4,
        "May 28 comment says 'Moving back to In Progress' but Jira still shows IN CODE REVIEW. Per standup, a branch PR is awaiting approval before Philip can do the final review pass. Status update in Jira requested.  Sources: Jira, Fathom"),
], id="philip-tix", isVisible=False))

# Brown, Sean
body.append(person_row("Brown, Sean", "1 active", "sean-tix"))
body.append(ctr([
    tkt("AM-3935", "Make Incident.DeviceId nullable (cluster incident materialization)", "IN CODE REVIEW", 1,
        "Sean added the test plan on June 1 — his own action item from the morning standup. Documents 1 pytest integration test + unit tests for nullable DeviceId. Ready for code review.  Sources: Jira, Fathom"),
], id="sean-tix", isVisible=False))

# Curbelo, Gonzalo
body.append(person_row("Curbelo, Gonzalo", "1 active", "gonzalo-tix"))
body.append(ctr([
    tkt("AM-3888", "Extend POST/GET thresholdTemplates for cluster fields", "In Progress", 1,
        "Three PRs raised (Helm, ArgoCD, code changes) as of June 1. Gonzalo is addressing review feedback and progressing on integration and pytest suites. Upstream blockers AM-3884 and AM-2989 are Done.  Sources: Jira, Fathom"),
], id="gonzalo-tix", isVisible=False))

# Null, Scott
body.append(person_row("Null, Scott", "3 active", "scott-tix"))
body.append(ctr([
    tkt("AM-3653", "NIST Historical Backfill: Dry-Run Validation & Live Execution", "IN CODE REVIEW", 1,
        "Updating RLM 860. As of this morning: 178 integration tests pass, 5 fail, 12 x-failed. Test plan approval from Kristin Jackvony and Emily Swain pending. Resolving the 5 failures is the deployment gate.  Sources: Jira, Fathom"),
    tkt("AM-3953", "NIST Backfill: Rework Calibration Due Date Logic [backfill=true]", "Ready For Deployment", 1,
        "Ready for RLM 860. Emily flagged June 1: no TestRail test cases linked. Validated in staging (~100k certs backfilled). Gated on RLM 860 approval and AM-3653 test resolution.  Sources: Jira"),
    tkt("AM-3932", "NIST Backfill: Allow Blank Model/SKU on POST calibrated/sensors", "Ready For Deployment", 1,
        "Deploys alongside AM-3953 in RLM 860. Unit tests cover this transient backfill change (no TestRail cases needed per Scott). Both tickets deploy together once approved.  Sources: Jira"),
], id="scott-tix", isVisible=False))

# Whitman, Jenni
body.append(person_row("Whitman, Jenni", "1 active", "jenni-tix"))
body.append(ctr([
    tkt("AM-3701", "Voyage Map Popup Displays 'Cellular' When Signal Type is GPS", "IN CODE REVIEW", 1,
        "Jenni requested test plan review on June 1; test case is linked. Low-priority Voyage bug fix. No blockers beyond reviewer availability.  Sources: Jira, Fathom"),
], id="jenni-tix", isVisible=False))

# Somasundaram, Balakrishnan
body.append(person_row("Somasundaram, Balakrishnan", "1 active", "bala-tix"))
body.append(ctr([
    tkt("AM-3817", "[AssetsAPI] GET threshold template tags", "IN CODE REVIEW", 12,
        "Bala confirmed in yesterday's standup he raised a PR after integrating AM-3572 changes and fixing a failing test. Ace Gayhart was explicitly assigned to review and approve today. Jira last updated May 21 but PR is live.  Sources: Jira, Fathom"),
], id="bala-tix", isVisible=False))

# FLAGGED
body.append(colset(
    column(tb("**⚠️ FLAGGED**", weight="bolder"), width="stretch"),
    column(tb("6", weight="bolder", color="attention"), width="auto"),
    column(aset(toggle("Show/Hide", "flagged-body")), width="auto"),
    spacing="medium"
))
body.append(ctr([
    flag_row("AM-3571", "[AssetsAPI] PUT notification recipients", "In Progress", 12,
             "DEVOPS-2712 blocker · 12d stale", "Caviness, Philip"),
    flag_row("AM-3818", "[AssetsAPI] GET notification recipients", "IN CODE REVIEW", 12,
             "DEVOPS-2712 blocker · 12d stale", "Santiago, Irving"),
    flag_row("AM-3817", "[AssetsAPI] GET threshold template tags", "IN CODE REVIEW", 12,
             "12d stale · awaiting Ace review", "Somasundaram, Bala"),
    flag_row("AM-3886", "Add ClusterAlarmMember table", "IN CODE REVIEW", 4,
             "4d no activity · no comments", "Gayhart, Ace"),
    flag_row("AM-3572", "[AssetsAPI] PUT threshold template tags", "IN CODE REVIEW", 4,
             "Status/comment mismatch", "Caviness, Philip"),
    flag_row("AM-3953", "NIST Backfill: Rework Calibration Due Date Logic", "Ready For Deployment", 1,
             "No TestRail test cases (Emily flagged Jun 1)", "Null, Scott"),
], id="flagged-body", isVisible=False))

# COMPLETED
body.append(colset(
    column(tb("**✅ COMPLETED THIS SPRINT**", weight="bolder"), width="stretch"),
    column(tb("29", weight="bolder", color="good"), width="auto"),
    column(aset(toggle("Show/Hide", "completed-body")), width="auto"),
    spacing="medium"
))
body.append(ctr([
    tb("**Done (18)**", weight="bolder", size="small"),
    done_row("AM-3942", "Whitman", "Trips CSV Extra Characters in Temperature Values"),
    done_row("AM-3936", "Somasundaram", "Correction of HDL Calibration/Certification Issues"),
    done_row("AM-3887", "Gayhart", "Data warehouse coordination"),
    done_row("AM-3885", "Gayhart", "Incident schema modification (nullable DeviceID + GroupID)"),
    done_row("AM-3884", "Gayhart", "ThresholdType seed row + ThresholdTemplate cluster columns"),
    done_row("AM-3881", "Gayhart", "[AssetsAPI] Update CLAUDE.md with new conventions"),
    done_row("AM-3880", "Brown", "[UI] Exported rows do not match table row count"),
    done_row("AM-3872", "Curbelo", "[ENREQ-8019] Unable to download NIST certs after first attempt"),
    done_row("AM-3866", "Whitman", "Trips tab spinner never resolves for short time ranges"),
    done_row("AM-3850", "Caviness", "PostgreSQL Minor Version Upgrade voyage-zonedb prod"),
    done_row("AM-3849", "Caviness", "PostgreSQL Minor Version Upgrade voyage-zonedb-qa"),
    done_row("AM-3836", "Whitman", "Trip Stop Labels Inconsistent Between Map and Table View"),
    done_row("AM-3809", "Whitman", "Voyage TripsGrid — Trip Values Assigned to Non-Trip Positions"),
    done_row("AM-3800", "Whitman", "Voyage TripsGrid — Remove ALL Test Data"),
    done_row("AM-3750", "Brown", "[UI] Temperatures in Trips CSV Double Converted to Fahrenheit"),
    done_row("AM-3708", "Whitman", "Voyage Trips — Separate Search & Filter UI Components"),
    done_row("AM-3580", "Curbelo", "[AssetsAPI] Audit logging for threshold templates"),
    done_row("AM-2989", "Gayhart", "Create Feature Flag for Cluster Alarms"),
    tb("**Closed (11)**", weight="bolder", size="small", spacing="medium"),
    done_row("AM-3934", "Gayhart", "Delete 24 obsolete test groups from QA environment"),
    done_row("AM-3869", "Gayhart", "[ENREQ-8178] CVS Front Store Removal"),
    done_row("AM-3810", "Whitman", "[TEST ONLY] Unexpected icon rendering in Temperature filter"),
    done_row("AM-3804", "Whitman", "[TEST ONLY] Filter button does not filter results"),
    done_row("AM-3802", "Whitman", "[TEST ONLY] Column sort controls non-functional"),
    done_row("AM-3796", "Whitman", "Random Data Stored in Trips Table When Sorting Columns"),
    done_row("AM-3794", "Whitman", "[TEST ONLY] Last Temperature column blank for specific devices"),
    done_row("AM-3791", "Whitman", "[TEST ONLY] Return to Default scope unclear to users"),
    done_row("AM-3790", "Whitman", "[TEST ONLY] TRIP column empty when searching by Asset Name"),
    done_row("AM-3789", "Whitman", "[TEST ONLY] Disable Date/Time selector in active Filter state"),
    done_row("AM-3700", "Gatjens", "[TEST ONLY][AssetsAPI] POST metadata 500 Internal Server Error"),
], id="completed-body", isVisible=False))

# ── ASSEMBLE + POST ──────────────────────────────────────────────────────────

card = {
    "type": "AdaptiveCard",
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "version": "1.5",
    "body": body
}

payload = {
    "type": "message",
    "attachments": [{
        "contentType": "application/vnd.microsoft.card.adaptive",
        "content": card
    }]
}

payload_json = json.dumps(payload, ensure_ascii=False)
payload_bytes = payload_json.encode("utf-8")
size_kb = len(payload_bytes) / 1024
print(f"Payload size: {size_kb:.1f} KB", file=sys.stderr)

if size_kb > 28:
    print(f"WARNING: {size_kb:.1f} KB exceeds 28 KB limit — trimming completed section...", file=sys.stderr)
    # Trim: replace completed body with summary only
    for item in body:
        if item.get("id") == "completed-body":
            item["items"] = [tb("29 tickets completed (Done: 18, Closed: 11). Expand for full list.", size="small")]
    payload_json = json.dumps(payload, ensure_ascii=False)
    payload_bytes = payload_json.encode("utf-8")
    size_kb = len(payload_bytes) / 1024
    print(f"Trimmed size: {size_kb:.1f} KB", file=sys.stderr)

req = urllib.request.Request(
    WEBHOOK,
    data=payload_bytes,
    headers={"Content-Type": "application/json", "Accept": "application/json"}
)

try:
    resp = urllib.request.urlopen(req, timeout=30)
    print(f"HTTP {resp.status}: {resp.read().decode('utf-8')}")
except urllib.error.HTTPError as e:
    err = e.read().decode("utf-8")
    print(f"HTTP {e.code}: {err}")
    sys.exit(1)
except Exception as ex:
    print(f"Error: {ex}")
    sys.exit(1)
