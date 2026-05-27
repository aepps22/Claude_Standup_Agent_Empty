import json, urllib.request, ssl, sys

WEBHOOK_URL = (
    "https://defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com:443"
    "/powerautomate/automations/direct/workflows/93c7f8ccae5d497ab5c3d46e60a0cc7f"
    "/triggers/manual/paths/invoke?api-version=1&sp=%2Ftriggers%2Fmanual%2Frun&sv=1.0"
    "&sig=dtqnNdgNURO7QfQCSpybYJEq3HqvLCSpGKxk0Cxu6bw"
)

def tb(text, weight=None, size=None, color=None, subtle=False, wrap=True, align=None):
    b = {"type": "TextBlock", "text": text, "wrap": wrap}
    if weight: b["weight"] = weight
    if size: b["size"] = size
    if color: b["color"] = color
    if subtle: b["isSubtle"] = True
    if align: b["horizontalAlignment"] = align
    return b

def ticket_block(key, title, status, days, synthesis, sources):
    return {
        "type": "Container",
        "style": "default",
        "bleed": False,
        "items": [
            {
                "type": "ColumnSet",
                "columns": [
                    {"type": "Column", "width": "auto", "items": [tb(key, weight="bolder", color="accent", wrap=False)]},
                    {"type": "Column", "width": "stretch", "items": [tb(f"**{title}**", wrap=True)]},
                    {"type": "Column", "width": "auto", "items": [tb(f"{status} · {days}", subtle=True, size="small", wrap=False)]}
                ]
            },
            tb(synthesis, wrap=True),
            tb(f"Sources: {sources}", subtle=True, size="small", wrap=True)
        ],
        "spacing": "small",
        "separator": True
    }

def person_row(name, n_active, ticket_blocks, pto=False):
    label = f"{name}  —  {n_active} active" + (" — PTO today" if pto else "")
    card_body = ticket_blocks if ticket_blocks else [tb("No sprint tickets.", subtle=True)]
    return {
        "type": "Action.ShowCard",
        "title": label,
        "card": {"type": "AdaptiveCard", "body": card_body}
    }

def insight_block(style, label, detail):
    return {
        "type": "Container",
        "style": style,
        "items": [tb(label, weight="bolder", wrap=True), tb(detail, wrap=True)],
        "spacing": "small"
    }

def flagged_row(dot_color, key, summary, status, days, reason, assignee):
    dot = "● "
    return tb(f"{dot}**{key}** · {summary} · {status} · {days} · {reason} · {assignee}", wrap=True)

card = {
    "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
    "type": "AdaptiveCard",
    "version": "1.5",
    "body": [
        # HEADER
        {
            "type": "Container",
            "style": "emphasis",
            "items": [
                {
                    "type": "ColumnSet",
                    "columns": [
                        {"type": "Column", "width": "stretch", "items": [
                            tb("Asset Monitoring — Daily Standup", weight="bolder", size="medium"),
                            tb("AM Sprint 32  ·  May 27, 2026  ·  9:30 AM ET", subtle=True, size="small")
                        ]},
                        {"type": "Column", "width": "auto", "items": [
                            tb("🏃 Sprint 32", weight="bolder", size="small", align="right")
                        ]}
                    ]
                }
            ],
            "bleed": True
        },

        # SPRINT SUMMARY
        {
            "type": "ColumnSet",
            "spacing": "medium",
            "columns": [
                {"type": "Column", "width": 1, "items": [
                    tb("31", weight="bolder", size="extraLarge", align="center"),
                    tb("TOTAL", subtle=True, size="small", align="center")
                ]},
                {"type": "Column", "width": 1, "items": [
                    tb("23%", weight="bolder", size="extraLarge", color="attention", align="center"),
                    tb("BURNDOWN", subtle=True, size="small", align="center"),
                    tb("⚠ Behind (est 46%)", size="small", color="attention", align="center")
                ]},
                {"type": "Column", "width": 1, "items": [
                    tb("7", weight="bolder", size="extraLarge", color="attention", align="center"),
                    tb("FLAGGED", subtle=True, size="small", align="center")
                ]},
                {"type": "Column", "width": 1, "items": [
                    tb("No", weight="bolder", size="extraLarge", color="attention", align="center"),
                    tb("ON TRACK", subtle=True, size="small", align="center")
                ]}
            ]
        },

        {"type": "Separator"},

        # INSIGHTS heading
        {
            "type": "ColumnSet",
            "spacing": "medium",
            "columns": [
                {"type": "Column", "width": "stretch", "items": [tb("INSIGHTS", weight="bolder")]},
                {"type": "Column", "width": "auto", "items": [tb("5", weight="bolder", color="accent")]}
            ]
        },
        insight_block("attention", "Postgres Upgrade Due Tomorrow — AM-3850 Not Started",
            "voyage-zonedb staging & prod PostgreSQL upgrade is due May 28 (Jira). Philip needs to run a staging red-green deployment today to assess timing before scheduling prod (after 9 PM ET). AWS will auto-upgrade June 14 if not done. Requires action today. [AM-3850, Fathom, Jira]"),
        insight_block("attention", "AM-3572 Stuck in Code Review 15 Days — 2 Active Blockers",
            "PUT /thresholdTemplates/{id}/tags (Philip) has been in code review since May 12. Two reviewers have active request-changes open. Philip said in standup he's addressed the feedback and needs re-review to unblock testing. [AM-3572, Fathom]"),
        insight_block("warning", "8 Tickets Gated on Blocked SSIP Release",
            "Next SSIP release blocked: test plan not approved by Emily (tools team); clarification from Esteban expected today. Jenni's 5 RFD tickets + AM-3872 (Gonzalo) + AM-3750 (Sean) + AM-3580 (Done) all in this release chain. Philip flagged Thursday deadline in Teams. [Fathom, Teams]"),
        insight_block("warning", "AM-3884 Missed Planned Prod Deploy — Blocks 3 Cluster Alarm Tickets",
            "Ace planned to deploy AM-3884 (ThresholdType seed row + cluster columns) to prod on May 26. It remains IN CODE REVIEW (5d). Directly blocks AM-3887 (data warehouse), AM-3888 (threshold template API), and AM-3889 (cluster detection module) — all Selected for Development. [AM-3884, Fathom, Jira]"),
        insight_block("accent", "Burndown 23% vs 46% Expected — But 7 RFD Tickets Offset Gap",
            "By Done/Closed count, sprint is behind pace (6 of 13 days elapsed). However, 7 tickets are in Ready For Deployment (code-complete). If the SSIP release ships this week, effective completion reaches ~45%, roughly on pace. [Jira]"),

        {"type": "Separator"},

        # TEAM UPDATES heading
        {
            "type": "ColumnSet",
            "spacing": "medium",
            "columns": [
                {"type": "Column", "width": "stretch", "items": [tb("TEAM UPDATES", weight="bolder")]},
                {"type": "Column", "width": "auto", "items": [tb("7", weight="bolder", color="accent")]}
            ]
        },
        {
            "type": "ActionSet",
            "actions": [
                person_row("Caviness, Philip", 3, [
                    ticket_block("AM-3572", "[AssetsAPI] PUT /thresholdTemplates/{id}/tags", "IN CODE REVIEW", "15d",
                        "In code review since May 12 — the longest-stalled ticket this sprint. Philip confirmed 2 active reviewer blockers in standup; he's addressed the feedback and needs the team to re-review today to unblock testing. An RLM test ticket is ready once this merges.",
                        "Jira, Fathom"),
                    ticket_block("AM-3571", "[AssetsAPI] PUT /thresholdTemplates/{id}/notificationRecipients", "In Progress", "6d",
                        "Back in progress after a lost branch set Philip back a couple hours on May 22. Near completion — may be ready for code review today depending on how AM-3572 testing proceeds.",
                        "Fathom"),
                    ticket_block("AM-3850", "PostgreSQL Minor Version Upgrade staging & prod voyage-zonedb", "Selected for Dev", "—",
                        "⚠ Due TOMORROW (May 28). Philip and Ace discussed in standup: plan is to test red-green deployment in staging today to understand timing and multi-AZ implications, then schedule prod upgrade after 9 PM ET. AWS auto-upgrades June 14 if not proactively done.",
                        "Fathom, Teams, Jira")
                ]),
                person_row("Gayhart, Ace", 3, [
                    ticket_block("AM-3884", "ThresholdType seed row + ThresholdTemplate cluster columns", "IN CODE REVIEW", "5d",
                        "Ace intended to deploy to prod on May 26 — ticket remains in code review today. Blocks AM-3887 (data warehouse coordination), AM-3888 (POST/GET threshold templates for cluster fields), and AM-3889 (cluster detection module in DHC), all in Selected for Development.",
                        "Fathom, Jira"),
                    ticket_block("AM-3885", "Incident schema modification (nullable DeviceID + GroupID)", "In Progress", "5d",
                        "Active development on the Incident schema changes related to cluster alarms. AM-3884 schema migration must merge and deploy first. No PR yet. Ace also created and shared AM-3935 with the team in standup.",
                        "Fathom, Jira"),
                    ticket_block("AM-3685", "Alarm Event Stream Unification: Architecture Proposal", "IN CODE REVIEW", "arch review",
                        "Architecture Board review (not a code PR). Ace presented the Alarm Event Stream Unification proposal to the Architecture Board on May 26. A decision is expected shortly. Approval unlocks the Cluster Alarms Epic (AM-3684) for refinement.",
                        "Fathom, Jira")
                ]),
                person_row("Brown, Sean", 3, [
                    ticket_block("AM-3880", "[UI] Exported rows do not match rows in table", "IN TEST", "0d",
                        "Just moved to IN TEST today following PR merge. Test plan was reviewed and approved by Orlando (De La Mota) on May 22. Ready for QA execution now.",
                        "Jira"),
                    ticket_block("AM-3935", "Make Incident.DeviceId nullable in C# entity, model, and API ViewModels", "In Progress", "new",
                        "New ticket created by Ace on May 22 and shared in standup channel on May 26. Sean picked it up and moved to In Progress. Part of the cluster incident materialization work.",
                        "Teams, Jira"),
                    ticket_block("AM-3750", "[UI] Temperatures in Trips Table Exported CSV are double converted", "Ready For Deployment", "—",
                        "Code-complete and in Ready For Deployment. Gated on SSIP release alongside Jenni's 5 Trips tickets. No activity since May 22.",
                        "Jira")
                ]),
                person_row("Santiago, Irving", 3, [
                    ticket_block("AM-3818", "[AssetsAPI] GET /thresholdTemplates/{id}/notificationRecipients", "IN CODE REVIEW", "~6d",
                        "In code review since approximately May 21. Irving mentioned working through PR review comments across his tickets in standup. No blockers reported verbally.",
                        "Fathom, Jira"),
                    ticket_block("AM-3821", "Trips - TripsGrid - When Trip Point Selected, User Cannot Change Page", "IN CODE REVIEW", "~6d",
                        "Trips pagination bug fix in code review since approximately May 21. Irving is addressing reviewer comments. Related Cypress test work ongoing.",
                        "Fathom, Jira"),
                    ticket_block("AM-3806", "Voyage Trips - TripsMap - Trip Stop Icons not Displayed", "In Progress", "active",
                        "Active development. Irving mentioned progress on seeding strategy for integration tests across his tickets.",
                        "Fathom, Jira")
                ]),
                person_row("Whitman, Jenni", 7, [
                    ticket_block("AM-3708 / 3800 / 3809 / 3836 / 3866", "Voyage Trips — 5 tickets Ready For Deployment", "Ready For Deployment", "waiting",
                        "Five Voyage Trips tickets code-complete and waiting on SSIP release. Release blocked by tools team test plan approval (Esteban/Emily). Philip flagged Thursday as the deadline in Teams chat. Gonzalo confirmed the hold yesterday.",
                        "Fathom, Teams, Jira"),
                    ticket_block("AM-3802", "Voyage Trips - TripsGrid UI - Column Sort Controls", "In Progress", "active",
                        "Jenni is working through Cypress test fixes and PR review comments across her In Progress work. Goal is to wrap the full Voyage Trips release before sprint end.",
                        "Fathom, Jira"),
                    ticket_block("AM-3796", "Voyage Trips - Random Data Stored in Trips Table", "In Progress", "active",
                        "Actively being developed alongside AM-3802. Jenni mentioned addressing multiple PR comments this sprint.",
                        "Fathom, Jira")
                ]),
                person_row("Somasundaram, Balakrishnan", 2, [
                    ticket_block("AM-3817", "[AssetsAPI] GET /thresholdTemplates/{id}/tags", "IN CODE REVIEW", "~6d",
                        "In code review since approximately May 21. Bala also has a separate Assets API PR (for Scott and Jenni) with a failing integration test — he'll fix it or get help from Gonzalo today.",
                        "Fathom, Jira"),
                    ticket_block("AM-3936", "Correction of HDL Calibration/Certification Issues in NIST Backfill", "IN TEST", "active",
                        "Strong progress: 36,708 rows successfully processed across all 3 steps in staging. Final full dry run blocked on AM-3932 staging deploy (Scott's backfill=true fix). Once deployed, Bala and Scott can complete validation before production execution.",
                        "Fathom, Jira")
                ]),
                person_row("Null, Scott", 2, [
                    ticket_block("AM-3932", "NIST Backfill: Allow Blank Model/SKU on calibrated sensors (backfill=true)", "IN TEST", "0d",
                        "PR reviewed and approved — Scott moved to IN TEST yesterday at 3:29 PM. Next immediate step: deploy to staging so Bala can run the full HDL dry run with 400K+ records. Directly blocks AM-3653.",
                        "Fathom, Jira"),
                    ticket_block("AM-3653", "NIST Historical Backfill: Dry-Run Validation and Live Execution", "IN TEST", "active",
                        "Blocked on AM-3932 staging deploy. Once AM-3932 is in staging and the dry run confirms success, Scott and Bala proceed to production execution of the HDL backfill.",
                        "Jira, Fathom")
                ])
            ]
        },

        {"type": "Separator"},

        # FLAGGED section
        {
            "type": "ColumnSet",
            "spacing": "medium",
            "columns": [
                {"type": "Column", "width": "stretch", "items": [tb("FLAGGED", weight="bolder")]},
                {"type": "Column", "width": "auto", "items": [tb("7", weight="bolder", color="attention")]}
            ]
        },
        {
            "type": "ActionSet",
            "actions": [{
                "type": "Action.ShowCard",
                "title": "Show Flagged (7)",
                "card": {
                    "type": "AdaptiveCard",
                    "body": [
                        tb("● **AM-3572** · PUT /thresholdTemplates/{id}/tags · IN CODE REVIEW · 15d · 2 active blockers · Caviness, Philip", wrap=True),
                        tb("● **AM-3817** · GET /thresholdTemplates/{id}/tags · IN CODE REVIEW · ~6d · failing integration test on related PR · Somasundaram, Balakrishnan", wrap=True),
                        tb("● **AM-3818** · GET /thresholdTemplates/{id}/notificationRecipients · IN CODE REVIEW · ~6d · no recent activity · Santiago, Irving", wrap=True),
                        tb("● **AM-3821** · Trips pagination bug · IN CODE REVIEW · ~6d · no recent activity · Santiago, Irving", wrap=True),
                        tb("● **AM-3884** · ThresholdType seed + cluster columns · IN CODE REVIEW · 5d · missed planned May 26 prod deploy; blocks 3 tickets · Gayhart, Ace", wrap=True),
                        tb("● **AM-3850** · PostgreSQL Minor Version Upgrade staging & prod · Selected for Dev · NOT STARTED · due tomorrow May 28 · Caviness, Philip", wrap=True),
                        tb("● **AM-3685** · Alarm Event Stream Architecture Proposal · IN CODE REVIEW · arch board review · awaiting decision after May 26 board meeting · Gayhart, Ace", wrap=True)
                    ]
                }
            }]
        },

        {"type": "Separator"},

        # COMPLETED section
        {
            "type": "ColumnSet",
            "spacing": "medium",
            "columns": [
                {"type": "Column", "width": "stretch", "items": [tb("COMPLETED THIS SPRINT", weight="bolder")]},
                {"type": "Column", "width": "auto", "items": [tb("7", weight="bolder", color="good")]}
            ]
        },
        {
            "type": "ActionSet",
            "actions": [{
                "type": "Action.ShowCard",
                "title": "Show Completed (7)",
                "card": {
                    "type": "AdaptiveCard",
                    "body": [
                        tb("**Done**", weight="bolder"),
                        tb("AM-3881 · Gayhart, Ace · [AssetsAPI] Update CLAUDE.md with new conventions", wrap=True),
                        tb("AM-3849 · Caviness, Philip · PostgreSQL Minor Version Upgrade voyage-zonedb-qa", wrap=True),
                        tb("AM-3580 · Curbelo, Gonzalo · [AssetsAPI] Implement audit logging for threshold templates", wrap=True),
                        tb("AM-2989 · Gayhart, Ace · Create Feature Flag for Cluster Alarms", wrap=True),
                        {"type": "Separator"},
                        tb("**Closed**", weight="bolder"),
                        tb("AM-3934 · Gayhart, Ace · Delete 24 obsolete test groups from QA environment", wrap=True),
                        tb("AM-3869 · Gayhart, Ace · [ENREQ-8178] CVS - Front Store Removal", wrap=True),
                        tb("AM-3700 · Esteban Gatjens · [TEST ONLY] POST api/v1/assets/{assetId}/metadata test", wrap=True)
                    ]
                }
            }]
        }
    ]
}

payload = {
    "type": "message",
    "attachments": [{
        "contentType": "application/vnd.microsoft.card.adaptive",
        "contentUrl": None,
        "content": card
    }]
}

# Check size
payload_json = json.dumps(payload)
size_kb = len(payload_json.encode('utf-8')) / 1024
print(f"Payload size: {size_kb:.1f} KB", file=sys.stderr)

if size_kb > 28:
    print("WARNING: Payload exceeds 28KB limit!", file=sys.stderr)
    sys.exit(1)

# Post to webhook
data = payload_json.encode('utf-8')
req = urllib.request.Request(
    WEBHOOK_URL,
    data=data,
    method='POST',
    headers={'Content-Type': 'application/json'}
)

ctx = ssl.create_default_context()
try:
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        body = resp.read().decode('utf-8', errors='replace')
        print(f"HTTP {resp.status}: {body}")
except urllib.error.HTTPError as e:
    body = e.read().decode('utf-8', errors='replace')
    print(f"HTTP Error {e.code}: {body}", file=sys.stderr)
    sys.exit(1)
except Exception as ex:
    print(f"Error: {ex}", file=sys.stderr)
    sys.exit(1)
