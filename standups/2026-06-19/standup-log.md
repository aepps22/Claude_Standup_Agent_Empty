# AM Sprint 34 — Daily Standup
**Date:** June 19, 2026 (Friday)  
**Sprint:** AM Sprint 34 (started ~June 16)  
**Generated:** 9:30 AM ET  
**Sources:** Jira (live), Changelog analysis  
**Fathom / Teams chat:** Unavailable this run  

---

## Delivery Status

> **⚠️ Teams card POST failed — HTTP 403**  
> Host `defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com`  
> is not in the network egress allowlist of this remote Claude Code environment.  
> The card was built successfully (22.8 KB, within 28 KB limit).  
> To fix: add the Power Automate host to the environment's network egress settings  
> at https://code.claude.com/docs/en/claude-code-on-the-web  

---

## Sprint Summary

| Metric | Value |
|--------|-------|
| Total tickets in sprint | 36 |
| Done / Closed | 9 (4 Done, 5 Closed) |
| Burndown | **25%** |
| Day in sprint | ~4 of 10 |
| Expected burndown | ~40% |
| On track? | **No** |
| Flagged tickets | **9** |

Sprint is behind pace. 25% burndown at day 4 of 10 means the team needs to  
complete ~15 more tickets in the remaining 6 days to hit the expected ~67% by EOD.  

---

## Insights (4)

### ⚠️ AM-3792 — Stale in In Progress (11 days)
Whitman, Jenni's `[INVESTIGATE] Voyage Trips — Trip path lines not rendering`  
has been In Progress since June 8 (11 days). Last **human** comment was  
De La Mota, Orlando on **May 14** — 36 days ago. No visible assignee activity  
despite active status. Needs standup check: is this progressing or stalled?  

### ⚠️ AM-2553 — QA flag blocks deployment
Sara Heffelfinger commented **today (June 19)**: tickets should not move to  
Ready for Deployment with incomplete Test Plans and missing TestRail cases linked.  
Assigned to Null, Scott. Action required before this can ship.

### ⚠️ 7 unassigned tickets including Highest-priority AM-3979
- **AM-3979** — Remove Zendesk / Install Intercom [Highest] — Selected for Dev — no owner  
- AM-4008 — Voyage Trips: Table Row no Trip Stop Icon [High] — no owner  
- AM-4005 — Voyage Trips: Destination Icon highlights Wrong Row [High] — no owner  
- AM-4004 — Voyage Trips: Origin/Destination Icon no Popup [High] — no owner  
- AM-3901 — Verify cluster incidents close-with-active-alarms [High] — no owner  
- AM-3769 — Snyk thresholdprocessor [H8] — no owner  
- AM-3505 — [SPIKE] Gateways reassignment after group delete [High] — no owner  

### ℹ️ AM-3900 is a cluster endpoint blocking 4 stories
Curbelo, Gonzalo's `New cluster member sub-resource read endpoint` (In Progress, 2d)  
gates AM-3901, AM-3903, AM-3904, AM-3905. It depends on AM-3885 and AM-3886 (schema).  
Worth confirming those dependencies are in place.

---

## Flagged Tickets (9)

| Ticket | Summary | Status | Flag |
|--------|---------|--------|------|
| AM-3792 | Voyage Trips trip lines | In Progress (11d) | Stale — last human activity May 14, Whitman Jenni |
| AM-2553 | SSM 'No readings yet' | Ready For Deployment | QA: incomplete test plan / no TestRail cases |
| AM-3979 | Remove Zendesk / Install Intercom | Selected for Dev | Unassigned [Highest] |
| AM-4008 | Voyage Trips: Table Row No Trip Stop Icon | Selected for Dev | Unassigned [High] |
| AM-4005 | Voyage Trips: Destination Icon Wrong Row | Selected for Dev | Unassigned [High] |
| AM-4004 | Voyage Trips: Origin/Destination Icon no Popup | Selected for Dev | Unassigned [High] |
| AM-3901 | Verify cluster incidents close-with-active-alarms | Selected for Dev | Unassigned [High] |
| AM-3769 | Snyk thresholdprocessor [H8] | Selected for Dev | Unassigned [High] |
| AM-3505 | [SPIKE] Gateways reassignment after group delete | Selected for Dev | Unassigned [High] |

---

## Team Updates

### Brown, Sean — 3 active
- **AM-3896** Basic cluster indicator on alarm/incident surface · IN TEST · 1d  
  Sara H. commented "looks good!" yesterday. Likely moving to Ready for Deployment soon.
- **AM-3902** Incidents grid: cluster rendering · In Progress · 1d  
  Moved to In Progress June 18. Sean plans to run Gonzalo's endpoint locally while AM-3900 finalizes.
- **AM-3904** Asset history cluster context · Selected for Development  
  Queued, waiting on AM-3900.

### Caviness, Philip — 2 active
- **AM-3434** [SmartTemps IIS][XML] Urgent & Critical SP360 vulnerabilities · Selected for Dev  
  Philip added a Confluence test plan link June 18 11:45 PM. In prep for active work.
- **AM-3738** Snyk incidentprocessor [C20|H102] · IN CODE REVIEW · 1d  
  Moved to Code Review June 18 (same-day transition). Also resolves AM-2959 and AM-2983. Fresh PR — no review yet.

### Curbelo, Gonzalo — 2 active
- **AM-3900** New cluster member sub-resource read endpoint · In Progress · 2d  
  Key backend endpoint (GET /api/v1/incidents/{id}/clusterAlarmMembers). Blocks AM-3901/3903/3904/3905. Depends on AM-3885 and AM-3886. On target.
- **AM-2753** [ENREQ-5263] Asset Names Do Not Load Properly · IN TEST  
  Last human test activity not visible since June 9 (bot comment). Worth QA handoff check.

### Epps, Anicia — 2 active
- **AM-3898** Pre-release fixes and pilot rollout coordination (Phase 1) · Selected for Dev  
  Sprint rank update June 18. No recent human comment activity.
- **AM-3897** E2E testing for detection slice + minimal indicator · Selected for Dev  
  Queued — likely waiting on detection slice completion before E2E work begins.

### Gayhart, Ace — 1 active (3 completed this sprint!)
- **AM-4030** Migrate smartsense.devicehealthcheck to trunk-based development · IN CODE REVIEW · 1d  
  PR created and migration guide posted June 18. Fresh — no review yet.
- Completed this sprint: AM-3194 (NIST spike), AM-3875 (Datadog alert), AM-4028 (feature flag)

### Null, Scott — 3 active
- **AM-3981** [ENREQ-4153] ssbd-services Defensive Dictionary handling · Ready For Deployment  
  QA passed June 18. Ready to deploy.
- **AM-2553** [ENREQ-4153][SSM] App shows 'No readings yet' · Ready For Deployment ⚠️  
  Sara H. QA flag today — incomplete test plan and no TestRail cases. Must fix before deploy.
- **AM-4015** NIST Certificate History modal missing full cert list · Refine  
  Sara noted AC needs updating (June 17). Still in refinement.

### Santiago, Irving — 1 active
- **AM-3198** Snyk Vulnerabilities — inferencestream.processor [C1|H32] · In Progress · 1d  
  Moved to In Progress June 18 after months in Selected for Dev. Active work just started.

### Balakrishnan Somasundaram — 2 active
- **AM-3861** Stale image smartsense-assetmonitorapi:release-1.4.1-4 [3C/5H] · In Progress · 1d  
  Picked up June 18. Active work started on critical/high CVE patching.
- **AM-3858** Stale image alarmvalidationservice:release-4.20.2-3 [3C/5H] · Selected for Dev  
  Queued, likely next after AM-3861.

### Whitman, Jenni — 2 active
- **AM-3792** [INVESTIGATE] Voyage Trips — Trip path lines not rendering · In Progress · **11d ⚠️**  
  In Progress since June 8. Last human comment May 14 (De La Mota, Orlando). Needs standup check.
- **AM-4000** Voyage Trips — Device Movement not Detected · Selected for Dev [Highest]  
  Queued, likely related to AM-3792 investigation. No activity since June 16 (bot).

### Bernstein, Olivia — 2 active
- **AM-3974** [UI] CSV Generation for Incident History Export · Refine  
  AI test plan agent updated June 17. Feature work for Download Incident History.
- **AM-3970** [UI] Add Download History Button to Incident History Page · Refine  
  Weldon, Charles added requirements and Figma June 18. Feature flag AM-4028 created by Ace.

---

## Completed This Sprint (9)

**Done (4)**
- AM-3194 · Spike: Investigate NIST API Request Failures Impacting SLO · Gayhart, Ace
- AM-3875 · Add Datadog anomaly alert on NIST API 4xx rate · Gayhart, Ace
- AM-4028 · Create Feature Flag: Download Incident History · Gayhart, Ace
- AM-3949 · [SP360][Critical] Microsoft Edge Multiple Vulnerabilities · Caviness, Philip

**Closed (5)**
- AM-3687 · Download Incident History Epic Planning · Unassigned
- AM-3980 · [ENREQ-8312] Install Intercom Chat snippet (duplicate) · Epps, Anicia
- AM-3132 · [ENREQ-6575] Asset last readings CSV alarm status bug · Epps, Anicia
- AM-3716 · Fix Cypress Test: Temperature filter reduces results · Unassigned
- AM-2875 · [ENREQ-5810] High Temp Alarm Not Triggering - Walgreens · Epps, Anicia

---

## Delivery Failure Notes

- **Teams Adaptive Card POST**: HTTP 403. Card built successfully (22.8 KB). Host  
  `defaultabb4cdb71b7e483ea1437ebfd1184b.9e.environment.api.powerplatform.com`  
  must be added to network egress allowlist. See: `standups/2026-06-19/card.json`  
  and `standups/2026-06-19/build_card.py` for the card payload and build script.
- **Fathom standup recording**: No recording found for June 17–18 standup.
- **Teams chat history**: No Microsoft 365 / Teams MCP tools available in this environment.
