# Asset Monitoring — Daily Standup Digest
**Date:** May 22, 2026  |  **Sprint:** AM Sprint 32  |  **Post time:** 9:30 AM ET

---

## Sprint Summary

| Metric | Value |
|--------|-------|
| Total Tickets | 27 |
| Completed | 4 (15%) |
| Expected Burndown | 14% (Day 2 of 14) |
| On Track | ✅ Yes |
| Flagged | 8 |

Sprint 32 started May 21, ends June 4. Goal: **Cycle 6: Feature 1 (Cluster Alarms).**

---

## Insights

### 🔴 CRITICAL — AM-3685 stalled in Code Review for 32 days
Gayhart, Ace's *Alarm Event Stream Unification: Architecture Proposal* has been in IN CODE REVIEW since **April 20** — spanning two prior sprints. May 21 comment: *"Meeting scheduled with the Architecture board."* This is awaiting Architecture Board sign-off, not a standard PR merge. Blocks AM-3386.

### ⚠️ WARNING — 5 Whitman tickets in Ready For Deployment (up to 7 days)
- **AM-3708** (7d) — De La Mota flagged May 20: *"missing test cases referenced."* Needs test linkage resolved.
- **AM-3800** (4d), **AM-3809/3836/3866** (3d each) — awaiting deployment action.
All 5 are Voyage Trips cluster tickets. Deployment action or test case resolution needed today.

### ⚠️ WARNING — Caviness, Philip carries 4 active tickets across 3 statuses
- AM-3571 (In Progress, 4d — pushed back from Code Review)
- AM-3572 (IN CODE REVIEW, 10d)
- AM-3849 & AM-3850 (Selected for Dev, 8d — mandatory AWS PostgreSQL upgrades, not started since May 14)

### ⚠️ WARNING — AM-3806 unassigned for 17 days
Voyage Trips map bug (trip stop icons not displayed) has been in Selected for Development with no owner since May 15 when Whitman, Jenni unassigned herself. **Needs assignment today.**

### ℹ️ INFO — CVS Front Store Removal (AM-3869) closed; Ace owns sprint follow-up
Per the May 21 Fathom meeting (Driscoll, Gayhart, Epps, De La Mota, Keough): soft-delete plan approved for ~40k CVS Front of Store assets across ~9k locations. AM-3869 closed. Ace confirmed "a few days of work." This directly unblocks the NIST field refresh (currently at **17% completion**).

---

## Team Updates

### Gayhart, Ace — 3 active

**AM-3685 · IN CODE REVIEW · 32d** ⚠️
Alarm Event Stream Unification: Architecture Proposal. Stalled 32 days awaiting Architecture Board sign-off. May 21 comment confirms board meeting scheduled. Blocks AM-3386. Sources: Jira

**AM-3885 · Selected for Development · 1d**
Incident schema modification (nullable DeviceID + GroupID + CHECK constraint). Added Day 1 of Sprint 32. Core Cluster Alarms feature. Blocks AM-3886, 3887, 3891, 3900, 3901. Sources: Jira

**AM-3884 · Selected for Development · 1d**
ThresholdType seed row + ThresholdTemplate cluster columns. Companion to AM-3885. Blocks AM-3887, 3888, 3889. Sources: Jira

---

### Brown, Sean — 2 active

**AM-3880 · In Progress · 1d**
[UI] Exported rows do not match rows in Trips table. Just picked up yesterday (May 21). Bug: CSV export ignores "Additional Positions" checkbox state. Weldon confirmed expected behavior May 20: export must match table exactly. Sources: Jira

**AM-3750 · IN TEST · 2d**
[UI] Temperatures in Trips CSV double-converted to Fahrenheit. Moved to IN TEST May 20. Fix submitted — two different data sources for table vs spreadsheet. Awaiting test sign-off. Sources: Jira

---

### Whitman, Jenni — 7 active

**AM-3802 · In Progress · 3d**
[TEST ONLY] Voyage Trips TripsGrid column sort non-functional. In Progress since May 19 alongside AM-3796. Last comment Apr 24. Sources: Jira

**AM-3796 · In Progress · 3d**
Voyage Trips — Random Data in Trips Table when sorting. In Progress since May 19. Last comment May 5 (De La Mota). Sources: Jira

**AM-3708 · Ready For Deployment · 7d** ⚠️
Voyage Trips — Separate Search & Filter UI Components. De La Mota commented May 20: *"missing test cases referenced — multiple existing test cases available."* Test linkage must be resolved before deployment. Sources: Jira

**AM-3800 · Ready For Deployment · 4d** ⚠️
Voyage Trips — Remove ALL Test Data causing Display Issues. In RFD since May 18. Awaiting deployment. Sources: Jira

**AM-3809 · Ready For Deployment · 3d**
Voyage Trips TripsGrid — Trip Values assigned to every waypoint. In RFD since May 19. Mitigated by AM-3866. Sources: Jira

**AM-3836 · Ready For Deployment · 3d**
Trip Stop Labels Inconsistent (Map alphabetical vs Table numeric). In RFD since May 19. Sources: Jira

**AM-3866 · Ready For Deployment · 3d**
Trips tab: spinner never resolves, non-trip data shown. In RFD since May 19. Mitigates AM-3809 and AM-3836. Sources: Jira

---

### Caviness, Philip — 4 active

**AM-3571 · In Progress · 4d** ⚠️
[AssetsAPI] PUT thresholdTemplates/{id}/notifications. Previously in Code Review (May 12–18) then pushed back to In Progress. Blocked by DEVOPS-2712 (Jenkins ISO env) May 15–18, cleared. Blocks AM-3573, 3575, 3614. Sources: Jira

**AM-3572 · IN CODE REVIEW · 10d** ⚠️
[AssetsAPI] PUT thresholdTemplates/{id}/tags. TestRail cases added May 20 (Caviness: *"assigned for review"*). Was flagged Impediment May 15–18 (DEVOPS-2712), cleared. Sources: Jira

**AM-3850 · Selected for Development · 8d**
PostgreSQL Minor Version Upgrade staging & prod voyage-zonedb. Mandatory AWS upgrade. Transferred May 12, not started. Philip's bandwidth is stretched. Sources: Jira

**AM-3849 · Selected for Development · 8d**
PostgreSQL Minor Version Upgrade voyage-zonedb-qa. Companion to AM-3850. Both mandatory upgrades need scheduling. Sources: Jira

---

### Santiago, Irving — 2 active

**AM-3821 · IN CODE REVIEW · 1d**
Voyage Trips TripsGrid — Cannot Change Map View After Selecting Waypoint. Freshly in CR (May 21). Weldon updated AC May 19 with waypoint icon states. Clean start. Sources: Jira

**AM-3818 · IN CODE REVIEW · 9d** ⚠️
[AssetsAPI] GET thresholdTemplates/{id}/notifications. DEVOPS-2712 blocker cleared May 18 but review hasn't progressed. Blocks AM-3574. Sources: Jira

---

### Balakrishnan Somasundaram — 1 active

**AM-3817 · IN CODE REVIEW · 3d** ⚠️
[AssetsAPI] GET thresholdTemplates/{id}/tags. Flagged Impediment May 15–18 (DEVOPS-2712, cleared). Caviness noted missing business context May 5. No recent activity. Sources: Jira

---

### Null, Scott — 1 active

**AM-3653 · IN TEST · 2d**
NIST Historical Backfill: Dry-Run Validation and Live Execution. Moved to IN TEST May 20. May 20 comment: *"CalLabs backfill complete — 133,818 sensors succeeded, 8 failed, 213 skipped (2995s)."* Has 5 "is blocked by" links (AM-3650, 3651, 3652, 3659, 3823) — team should verify all resolved. Sources: Jira

---

### Curbelo, Gonzalo — 2 active

**AM-3872 · Selected for Development · 1d**
[ENREQ-8019] Unable to Download/Save NIST Certificates After First Attempt. Added to sprint May 21. Related to RLM-841, PROD-3961. Ready to begin. Sources: Jira

**AM-3580 · Ready For Deployment · 1d**
[AssetsAPI] Audit Logging Infrastructure for Threshold Templates. Moved to RFD May 21. Last comment: *"Verified in QA."* Was flagged Impediment May 15–18 (cleared). Sources: Jira

---

## Flagged Tickets (8)

| | Ticket | Summary | Status | Days | Flag Reason | Assignee |
|---|--------|---------|--------|------|-------------|----------|
| ● | AM-3685 | Alarm Event Stream Unification: Architecture Proposal | IN CODE REVIEW | 32d | Code review stalled 32 days; Architecture Board meeting scheduled | Gayhart, Ace |
| ● | AM-3572 | [AssetsAPI] PUT thresholdTemplates/{id}/tags | IN CODE REVIEW | 10d | Code review stalled 10 days | Caviness, Philip |
| ● | AM-3818 | [AssetsAPI] GET thresholdTemplates/{id}/notifications | IN CODE REVIEW | 9d | Code review stalled 9 days | Santiago, Irving |
| ● | AM-3708 | Voyage Trips — Separate Search & Filter UI Components | Ready For Deployment | 7d | RFD 7 days; missing test cases flagged May 20 | Whitman, Jenni |
| ● | AM-3817 | [AssetsAPI] GET thresholdTemplates/{id}/tags | IN CODE REVIEW | 3d | Code review stalled 3 days | Balakrishnan Somasundaram |
| ● | AM-3800 | Voyage Trips — Remove ALL Test Data | Ready For Deployment | 4d | RFD 4 days without deployment action | Whitman, Jenni |
| ● | AM-3571 | [AssetsAPI] PUT thresholdTemplates/{id}/notifications | In Progress | 4d | In Progress 4d; pushed back from Code Review | Caviness, Philip |
| ○ | AM-3806 | Voyage Trips — Trip Stop Icons Not Displayed | Selected for Development | 17d | Unassigned — 17 days, no owner | UNASSIGNED |

---

## Completed This Sprint (4)

**Done**
- AM-3881 · Gayhart, Ace · [AssetsAPI] Update CLAUDE.md with new field naming conventions
- AM-2989 · Gayhart, Ace · Create Feature Flag for Cluster Alarms

**Closed**
- AM-3869 · Gayhart, Ace · [ENREQ-8178] CVS — Front Store Removal
- AM-3700 · Esteban Gatjens · [TEST ONLY] POST assets/{id}/metadata 500 Internal Server Error

---

## Delivery Note

The Teams Adaptive Card payload (23.8 KB, within 28 KB limit) was built successfully but could not be posted to the Power Automate webhook. Direct outbound connections to `powerplatform.com` and `graph.microsoft.com` are blocked by this container's egress allowlist. The card JSON is saved as `standup_payload_2026-05-22.json` in this branch. To post manually, trigger the webhook with that file as the request body.

**Sources used:** Jira (sprint/changelog/comments), Fathom (ENREQ-8178/AM-3869 meeting May 21)
**Sources unavailable:** Teams chat (search timed out), Bitbucket dev-status (host blocked)
