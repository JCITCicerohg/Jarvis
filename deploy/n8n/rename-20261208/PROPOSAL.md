# n8n Workflow Rename, Notes & Refile — Proposal (2026-12-08)

**255 workflows** across two instances (n8n `5678`, n8n2 `5679`). **228 to be renamed**, 102 currently active.

Review page (interactive): https://claude.ai/artifact/VNrdDnXfjys54no229QSch

## Why

Workflow names carry a personal author prefix (`jc ·`, `jayp ·`). This standardises on a **property-first** convention and adds an in-workflow documentation note to every automation.

## Naming rule

1. Drop the `jc ·` / `jayp ·` author prefix — the name then leads with the property/business.
2. Rename the company token `Cicero HG` → `Cicero`.
3. Property/business tokens and detail suffixes are left unchanged (KB routing may match on `Delta by Marriott`, `Downers Grove`, etc.).
4. Each workflow gets one **sticky note** (`Doc Note (auto)`): WHAT / COVERS / RUNS / OUTPUT, derived from the workflow's own nodes.

## Note source

Notes are generated from each workflow's real nodes: schedule triggers → RUNS; Graph/OneDrive/Postgres/email nodes → OUTPUT (destination types + `kb_*` tables + real recipients). `it@cicerohg.com` is the error-notifier and is excluded from recipient lists. Exact SharePoint per-file paths are not enumerated (they vary by date/location).

## Apply mechanics (`apply_rename.py`)

- **Dry-run by default**; `--apply` performs changes; `--inst 5678|5679` selects an instance.
- GET + JSON backup of every workflow to `./bak-<ts>/<id>.json` before any change.
- Renames via `PUT /workflows/{id}?publishIfActive=false`, preserving `settings`; re-publishes active workflows so they stay active (same pattern as the proven 2026-10-21 harness).
- Sticky note is **idempotent**: updates the existing `Doc Note (auto)` if present, else adds one; never duplicates. No trigger/logic nodes are touched.

## Risks / rollback

- Live ops are keyed on workflow **IDs** (crons, timers, sub-workflow calls, the watchdog), not names — rename is safe for them.
- A few one-off `/root/n8n-deploy/*` scripts look up workflows by name; they are historical and not on any schedule, but would need their name strings updated if re-run.
- Rollback: re-PUT the `old` name from `rename_map.json`, or restore the per-workflow JSON backup.

## Rollout

Run on n8n `5678` first, verify active counts unchanged, then n8n2 `5679`. Folder refile (`Cicero HG` folder → `Cicero`, move strays) done after renames land.


## Full list


### Hilton

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Hilton · Agent MCP – ChatGPT (no auth, secret URL)` | `Hilton · Agent MCP – ChatGPT (no auth, secret URL)` | RUNS: MCP tool · OUTPUT: in-workflow / tool response only |
| ● | 5679 | `jc · Hilton · Agent MCP – ChatGPT (no auth, secret URL)` | `Hilton · Agent MCP – ChatGPT (no auth, secret URL)` | RUNS: MCP tool · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Agent – PDF report` | `Hilton · Agent – PDF report` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5679 | `jc · Hilton · Agent – PDF report` | `Hilton · Agent – PDF report` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ○ | 5678 | `jc · Hilton · Agent – Progress update` | `Hilton · Agent – Progress update` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ingest,kb_progress_add…) |
| ● | 5679 | `jc · Hilton · Agent – Progress update` | `Hilton · Agent – Progress update` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ingest,kb_progress_add…) |
| ○ | 5678 | `jc · Hilton · Barron · Finance & Cost Control` | `Hilton · Barron · Finance & Cost Control` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_budget_vs_actual,kb_checkbook,kb_daily_revenue…) |
| ● | 5679 | `jc · Hilton · Barron · Finance & Cost Control` | `Hilton · Barron · Finance & Cost Control` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_budget_vs_actual,kb_checkbook,kb_daily_revenue…) |
| ○ | 5678 | `jc · Hilton · Barron · Finance & Cost Control (v2)` | `Hilton · Barron · Finance & Cost Control (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_budget_vs_actual,kb_checkbook,kb_daily_revenue…) |
| ● | 5679 | `jc · Hilton · Barron · Finance & Cost Control (v2)` | `Hilton · Barron · Finance & Cost Control (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_budget_vs_actual,kb_checkbook,kb_daily_revenue…) |
| ○ | 5678 | `jc · Hilton · Barron · General Ledger desk` | `Hilton · Barron · General Ledger desk` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_folder_map,kb_get_document…) |
| ● | 5679 | `jc · Hilton · Barron · General Ledger desk` | `Hilton · Barron · General Ledger desk` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_folder_map,kb_get_document…) |
| ○ | 5678 | `jc · Hilton · Barron · General Ledger desk (v2)` | `Hilton · Barron · General Ledger desk (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_folder_map,kb_get_document…) |
| ● | 5679 | `jc · Hilton · Barron · General Ledger desk (v2)` | `Hilton · Barron · General Ledger desk (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ap_aging,kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_folder_map,kb_get_document…) |
| ○ | 5678 | `jc · Hilton · BevSpot · Catalog Builder` | `Hilton · BevSpot · Catalog Builder` | RUNS: cron 0 11 * * *, manual · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · Hilton · BevSpot · Export Automation (Browserless)` | `Hilton · BevSpot · Export Automation (Browserless)` | RUNS: cron 0 7 * * *, manual · OUTPUT: KB Postgres (kb_bevspot_…), OneDrive, SharePoint |
| ○ | 5678 | `jc · Hilton · BevSpot — Recipes & Menu Items · RETIRED 2026-10-31 (now in Export Automation)` | `Hilton · BevSpot — Recipes & Menu Items · RETIRED 2026-10-31 (now in Export Automation)` | RUNS: daily 04:00 UTC, manual · OUTPUT: Email, OneDrive |
| ○ | 5678 | `jc · Hilton · Conrad · Sales & Revenue` | `Hilton · Conrad · Sales & Revenue` | RUNS: no trigger · OUTPUT: KB Postgres (kb_booking_pace,kb_daily_revenue,kb_daily_revenue_range,kb_data_coverage,kb_estimate,kb_folder_map…) |
| ● | 5679 | `jc · Hilton · Conrad · Sales & Revenue` | `Hilton · Conrad · Sales & Revenue` | RUNS: no trigger · OUTPUT: KB Postgres (kb_booking_pace,kb_daily_revenue,kb_daily_revenue_range,kb_data_coverage,kb_estimate,kb_folder_map…) |
| ○ | 5678 | `jc · Hilton · Conrad · Sales & Revenue (v2)` | `Hilton · Conrad · Sales & Revenue (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_booking_pace,kb_daily_revenue,kb_daily_revenue_range,kb_data_coverage,kb_estimate,kb_folder_map…) |
| ● | 5679 | `jc · Hilton · Conrad · Sales & Revenue (v2)` | `Hilton · Conrad · Sales & Revenue (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_booking_pace,kb_daily_revenue,kb_daily_revenue_range,kb_data_coverage,kb_estimate,kb_folder_map…) |
| ○ | 5678 | `jc · Hilton · Daily employee tips email — 9 AM ET` | `Hilton · Daily employee tips email — 9 AM ET` | RUNS: manual, cron 0 9 * * * · OUTPUT: Email → MP@cicerohg.com, er@gemhosp.com, rajul.pillai@hilton.com |
| ○ | 5678 | `jc · Hilton · Daily tips failure notice` | `Hilton · Daily tips failure notice` | RUNS: no trigger · OUTPUT: Email → MP@cicerohg.com, er@gemhosp.com, rajul.pillai@hilton.com |
| ○ | 5678 | `jc · Hilton · Hampton · Energy & Sustainability` | `Hilton · Hampton · Energy & Sustainability` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_gl_lines,kb_gl_totals,kb_industry_benchmark,kb_list_documents…) |
| ● | 5679 | `jc · Hilton · Hampton · Energy & Sustainability` | `Hilton · Hampton · Energy & Sustainability` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_gl_lines,kb_gl_totals,kb_industry_benchmark,kb_list_documents…) |
| ○ | 5678 | `jc · Hilton · Hampton · Energy & Sustainability (v2)` | `Hilton · Hampton · Energy & Sustainability (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_gl_lines,kb_gl_totals,kb_industry_benchmark,kb_list_documents…) |
| ● | 5679 | `jc · Hilton · Hampton · Energy & Sustainability (v2)` | `Hilton · Hampton · Energy & Sustainability (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_gl_lines,kb_gl_totals,kb_industry_benchmark,kb_list_documents…) |
| ○ | 5678 | `jc · Hilton · Inbox Filer (BevSpot & M3)` | `Hilton · Inbox Filer (BevSpot & M3)` | RUNS: cron */30 * * * * · OUTPUT: OneDrive, SharePoint |
| ○ | 5678 | `jc · Hilton · Kathy · Rooms & Housekeeping Ops` | `Hilton · Kathy · Rooms & Housekeeping Ops` | RUNS: no trigger · OUTPUT: KB Postgres (kb_daily_revenue_range,kb_dept_vs_budget,kb_folder_map,kb_get_document,kb_gl_totals,kb_hk_attendants…) |
| ● | 5679 | `jc · Hilton · Kathy · Rooms & Housekeeping Ops` | `Hilton · Kathy · Rooms & Housekeeping Ops` | RUNS: no trigger · OUTPUT: KB Postgres (kb_daily_revenue_range,kb_dept_vs_budget,kb_folder_map,kb_get_document,kb_gl_totals,kb_hk_attendants…) |
| ○ | 5678 | `jc · Hilton · Kathy · Rooms & Housekeeping Ops (v2)` | `Hilton · Kathy · Rooms & Housekeeping Ops (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_daily_revenue_range,kb_dept_vs_budget,kb_folder_map,kb_get_document,kb_gl_totals,kb_hk_attendants…) |
| ● | 5679 | `jc · Hilton · Kathy · Rooms & Housekeeping Ops (v2)` | `Hilton · Kathy · Rooms & Housekeeping Ops (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_daily_revenue_range,kb_dept_vs_budget,kb_folder_map,kb_get_document,kb_gl_totals,kb_hk_attendants…) |
| ○ | 5678 | `jc · Hilton · KB Agent` | `Hilton · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Hilton · KB Agent` | `Hilton · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Hilton · KB MCP` | `Hilton · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_daily_revenue,kb_daily_revenue_range…) |
| ● | 5679 | `jc · Hilton · KB MCP` | `Hilton · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_daily_revenue,kb_daily_revenue_range…) |
| ○ | 5678 | `jc · Hilton · KB – Embed new chunks (every 5 min)` | `Hilton · KB – Embed new chunks (every 5 min)` | RUNS: every 5 min · OUTPUT: KB Postgres (kb_chunks_to_embed,kb_ingest,kb_store_embeddings…) |
| ● | 5679 | `jc · Hilton · KB – Embed new chunks (every 5 min)` | `Hilton · KB – Embed new chunks (every 5 min)` | RUNS: every 5 min · OUTPUT: KB Postgres (kb_chunks_to_embed,kb_ingest,kb_store_embeddings…) |
| ○ | 5678 | `jc · Hilton · KB – Hybrid Search (RAG tool)` | `Hilton · KB – Hybrid Search (RAG tool)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_rag,kb_reader…) |
| ● | 5679 | `jc · Hilton · KB – Hybrid Search (RAG tool)` | `Hilton · KB – Hybrid Search (RAG tool)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_rag,kb_rag_candidates,kb_reader…) |
| ● | 5678 | `jc · Hilton · KB – Manager's Daily totals (email body)` | `Hilton · KB – Manager's Daily totals (email body)` | RUNS: cron 45 9 * * *, cron 50 7 * * *, webhook · OUTPUT: KB Postgres (kb_ingest,kb_mgr_daily…) |
| ● | 5678 | `jc · Hilton · Lib · M3Labor Login Recovery` | `Hilton · Lib · M3Labor Login Recovery` | RUNS: manual · OUTPUT: Email |
| ● | 5678 | `jc · Hilton · Lib · M3Labor Upload · OneDrive` | `Hilton · Lib · M3Labor Upload · OneDrive` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · Hilton · Lib · M3Labor Upload · SharePoint Accounting` | `Hilton · Lib · M3Labor Upload · SharePoint Accounting` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · Hilton · Lib · OneDrive Upload` | `Hilton · Lib · OneDrive Upload` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jayp · Hilton · M3 Labor · I. Actual vs Schedule Report of Housekeeping` | `Hilton · M3 Labor · I. Actual vs Schedule Report of Housekeeping` | RUNS: manual, webhook, daily 05:00 UTC · OUTPUT: Email → Rayza.fernandez@hilton.com, pbiahskp@gmail.com |
| ● | 5678 | `jayp · Hilton · M3 Labor · J. Actual vs Schedule Report of Engineering` | `Hilton · M3 Labor · J. Actual vs Schedule Report of Engineering` | RUNS: manual, webhook, daily 05:00 UTC · OUTPUT: Email |
| ● | 5678 | `jayp · Hilton · M3 Labor · K. Actual vs Schedule Report of F&B Jobs` | `Hilton · M3 Labor · K. Actual vs Schedule Report of F&B Jobs` | RUNS: manual, webhook, daily 05:00 UTC · OUTPUT: Email → er@gemhosp.com |
| ● | 5678 | `jayp · Hilton · M3 Labor · L. Actual vs Schedule Report of Front Office` | `Hilton · M3 Labor · L. Actual vs Schedule Report of Front Office` | RUNS: manual, webhook, daily 05:00 UTC · OUTPUT: Email → Rayza.fernandez@hilton.com |
| ○ | 5678 | `jc · Hilton · M3Labor · ActVsSched · AllDepts · INACTIVE (old 2a/2p)` | `Hilton · M3Labor · ActVsSched · AllDepts · INACTIVE (old 2a/2p)` | RUNS: daily 02:00 UTC, daily 14:00 UTC, manual · OUTPUT: Email |
| ● | 5678 | `jc · Hilton · M3Labor · ActVsSched · FnB · Daily 2:30a` | `Hilton · M3Labor · ActVsSched · FnB · Daily 2:30a` | RUNS: daily 02:00 UTC, daily 07:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · ActVsSched · Hotel · Daily 2:30a` | `Hilton · M3Labor · ActVsSched · Hotel · Daily 2:30a` | RUNS: daily 02:00 UTC, daily 07:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · AIDetail · AllDepts · Daily 3:20a+10:30a` | `Hilton · M3Labor · AIDetail · AllDepts · Daily 3:20a+10:30a` | RUNS: daily 03:00 UTC, daily 10:00 UTC, manual · OUTPUT: Email, OneDrive, SharePoint |
| ● | 5678 | `jc · Hilton · M3Labor · LaborSummary · AllDepts · Daily 6a+8a Email` | `Hilton · M3Labor · LaborSummary · AllDepts · Daily 6a+8a Email` | RUNS: daily 06:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: KB Postgres (kb_ingest,kb_labor_punches…), OneDrive, Email → ek@cicerohg.com, ir@cicerohg.com, mp@cicerohg.com, rajul.pillai@hilton.com, sp@cicerohg.com |
| ● | 5678 | `jc · Hilton · M3Labor · Live · AllDepts · Hourly 6a-11p` | `Hilton · M3Labor · Live · AllDepts · Hourly 6a-11p` | RUNS: cron 15 6-23 * * *, manual · OUTPUT: KB Postgres (kb_ingest,kb_labor_live,kb_labor_live_load…) |
| ● | 5678 | `jc · Hilton · M3Labor · Login Preflight · Daily 2:10a` | `Hilton · M3Labor · Login Preflight · Daily 2:10a` | RUNS: cron 10 2 * * *, cron 25 7 * * * · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · PunchDetail · FnB-Hourly · Daily 2:30a` | `Hilton · M3Labor · PunchDetail · FnB-Hourly · Daily 2:30a` | RUNS: daily 02:00 UTC, daily 07:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · PunchDetail · FnB-Salary · Daily 2:30a` | `Hilton · M3Labor · PunchDetail · FnB-Salary · Daily 2:30a` | RUNS: daily 02:00 UTC, daily 07:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · M3Labor · PunchDetail · GroupA · INACTIVE (old 2a/2p)` | `Hilton · M3Labor · PunchDetail · GroupA · INACTIVE (old 2a/2p)` | RUNS: daily 02:00 UTC, daily 14:00 UTC, manual · OUTPUT: Email |
| ○ | 5678 | `jc · Hilton · M3Labor · PunchDetail · GroupB · INACTIVE (old 2a/2p)` | `Hilton · M3Labor · PunchDetail · GroupB · INACTIVE (old 2a/2p)` | RUNS: daily 02:00 UTC, daily 14:00 UTC, manual · OUTPUT: Email |
| ● | 5678 | `jc · Hilton · M3Labor · PunchDetail · Hotel-Hourly · Daily 2:30a` | `Hilton · M3Labor · PunchDetail · Hotel-Hourly · Daily 2:30a` | RUNS: daily 02:00 UTC, daily 07:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · PunchDetail · Hotel-Salary · Daily 2:30a` | `Hilton · M3Labor · PunchDetail · Hotel-Salary · Daily 2:30a` | RUNS: daily 02:00 UTC, daily 07:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · RawReports (19) · AllDepts · Daily + Sat Weekly` | `Hilton · M3Labor · RawReports (19) · AllDepts · Daily + Sat Weekly` | RUNS: daily 03:00 UTC, daily 07:00 UTC, manual, webhook, daily 04:00 UTC · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · M3Labor · Settle · AllDepts · Daily 4a (D-2 + open punches) + 11a (D-2, D-7)` | `Hilton · M3Labor · Settle · AllDepts · Daily 4a (D-2 + open punches) + 11a (D-2, D-7)` | RUNS: daily 04:00 UTC, daily 11:00 UTC, manual · OUTPUT: KB Postgres (kb_ingest,kb_labor_punches…) |
| ○ | 5678 | `jc · Hilton · M3Labor · TEMPLATE · Browserless Export` | `Hilton · M3Labor · TEMPLATE · Browserless Export` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Nicky · Guest Experience` | `Hilton · Nicky · Guest Experience` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_hotel_daily,kb_list_documents,kb_pnl,kb_reader…) |
| ● | 5679 | `jc · Hilton · Nicky · Guest Experience` | `Hilton · Nicky · Guest Experience` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_guest_scores,kb_hotel_daily,kb_list_documents,kb_pnl…) |
| ○ | 5678 | `jc · Hilton · Nicky · Guest Experience (v2)` | `Hilton · Nicky · Guest Experience (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_hotel_daily,kb_list_documents,kb_md,kb_playbook…) |
| ● | 5679 | `jc · Hilton · Nicky · Guest Experience (v2)` | `Hilton · Nicky · Guest Experience (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_guest_scores,kb_hotel_daily,kb_list_documents,kb_md…) |
| ○ | 5678 | `jc · Hilton · Ottimate backfill batch (inactive)` | `Hilton · Ottimate backfill batch (inactive)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Ottimate DEBUG copy (login capture)` | `Hilton · Ottimate DEBUG copy (login capture)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Ottimate DRY RUN (inactive)` | `Hilton · Ottimate DRY RUN (inactive)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Ottimate EXPLORE copy` | `Hilton · Ottimate EXPLORE copy` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Ottimate FIXED test copy` | `Hilton · Ottimate FIXED test copy` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Ottimate — Nightly Purchases → OneDrive` | `Hilton · Ottimate — Nightly Purchases → OneDrive` | RUNS: daily 02:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jayp · Hilton · Ottimate — Pull Invoice Lines → Data Table` | `Hilton · Ottimate — Pull Invoice Lines → Data Table` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Paris · nightly regression check` | `Hilton · Paris · nightly regression check` | RUNS: cron 0 2 * * * · OUTPUT: Email, KB Postgres (kb_ap_aging,kb_budget_detail,kb_daily_report,kb_daily_revenue_range,kb_gl_balances,kb_otb…) |
| ● | 5679 | `jc · Hilton · Paris · nightly regression check` | `Hilton · Paris · nightly regression check` | RUNS: cron 0 2 * * * · OUTPUT: Email, KB Postgres (kb_ap_aging,kb_budget_detail,kb_daily_report,kb_daily_revenue_range,kb_gl_balances,kb_otb…) |
| ○ | 5678 | `jc · Hilton · Rick · People & Labor` | `Hilton · Rick · People & Labor` | RUNS: no trigger · OUTPUT: KB Postgres (kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_dept_vs_budget,kb_folder_map,kb_get_document…) |
| ● | 5679 | `jc · Hilton · Rick · People & Labor` | `Hilton · Rick · People & Labor` | RUNS: no trigger · OUTPUT: KB Postgres (kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_dept_vs_budget,kb_folder_map,kb_get_document…) |
| ○ | 5678 | `jc · Hilton · Rick · People & Labor (v2)` | `Hilton · Rick · People & Labor (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_dept_vs_budget,kb_folder_map,kb_get_document…) |
| ● | 5679 | `jc · Hilton · Rick · People & Labor (v2)` | `Hilton · Rick · People & Labor (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_budget_vs_actual,kb_checkbook,kb_data_coverage,kb_dept_vs_budget,kb_folder_map,kb_get_document…) |
| ○ | 5678 | `jc · Hilton · TEMP - Backfill Feasibility Probe (delete after use)` | `Hilton · TEMP - Backfill Feasibility Probe (delete after use)` | RUNS: daily 05:00 UTC, manual, webhook · OUTPUT: Email, OneDrive |
| ○ | 5678 | `jc · Hilton · TEMP - Peek Folder Tool (delete after use)` | `Hilton · TEMP - Peek Folder Tool (delete after use)` | RUNS: webhook · OUTPUT: OneDrive |
| ○ | 5678 | `jc · Hilton · Toast Live – Sales, Menus, Labor` | `Hilton · Toast Live – Sales, Menus, Labor` | RUNS: webhook, manual · OUTPUT: in-workflow / tool response only |
| ● | 5679 | `jc · Hilton · Toast Live – Sales, Menus, Labor` | `Hilton · Toast Live – Sales, Menus, Labor` | RUNS: webhook, manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Toast · Backfill Legacy` | `Hilton · Toast · Backfill Legacy` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Toast · Daily Email Archive` | `Hilton · Toast · Daily Email Archive` | RUNS: cron 0 10 * * *, manual · OUTPUT: OneDrive |
| ● | 5678 | `jc · Hilton · Toast · Pull Business Date` | `Hilton · Toast · Pull Business Date` | RUNS: cron 30 6 * * * · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Hilton · Toast · Pull Restaurant Day (sub)` | `Hilton · Toast · Pull Restaurant Day (sub)` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ○ | 5678 | `jc · Hilton · Toast · Reference Snapshot (weekly)` | `Hilton · Toast · Reference Snapshot (weekly)` | RUNS: cron 0 7 * * 1, manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Toast · Snapshot Restaurant Config (sub)` | `Hilton · Toast · Snapshot Restaurant Config (sub)` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Toast — Backfill Missing Days (safety net)` | `Hilton · Toast — Backfill Missing Days (safety net)` | RUNS: daily 04:00 UTC, manual · OUTPUT: OneDrive |
| ● | 5678 | `jc · Hilton · Toast — Daily Recap Per Day Folder (OneDrive)` | `Hilton · Toast — Daily Recap Per Day Folder (OneDrive)` | RUNS: daily 03:00 UTC, manual · OUTPUT: Email, OneDrive |
| ● | 5678 | `jc · Hilton · Toast — Nightly Sales Report → OneDrive` | `Hilton · Toast — Nightly Sales Report → OneDrive` | RUNS: daily 02:00 UTC, daily 14:00 UTC, webhook · OUTPUT: Email, OneDrive |
| ○ | 5678 | `jc · Hilton · Toast — Which restaurants can Key C see? (diagnostic)` | `Hilton · Toast — Which restaurants can Key C see? (diagnostic)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Hilton · Toast — Which restaurants can Key C see? (diagnostic)` | `Hilton · Toast — Which restaurants can Key C see? (diagnostic)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Hilton · Waldorf · Food & Beverage` | `Hilton · Waldorf · Food & Beverage` | RUNS: no trigger · OUTPUT: KB Postgres (kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_checkbook,kb_daily_revenue_range…) |
| ● | 5679 | `jc · Hilton · Waldorf · Food & Beverage` | `Hilton · Waldorf · Food & Beverage` | RUNS: no trigger · OUTPUT: KB Postgres (kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_checkbook,kb_daily_revenue…) |
| ○ | 5678 | `jc · Hilton · Waldorf · Food & Beverage (v2)` | `Hilton · Waldorf · Food & Beverage (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_checkbook,kb_daily_revenue_range…) |
| ● | 5679 | `jc · Hilton · Waldorf · Food & Beverage (v2)` | `Hilton · Waldorf · Food & Beverage (v2)` | RUNS: no trigger · OUTPUT: KB Postgres (kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_checkbook,kb_daily_revenue…) |
| ● | 5678 | `jc · Hilton · Watchdog · Data freshness + automation health (hourly)` | `Hilton · Watchdog · Data freshness + automation health (hourly)` | RUNS: cron 20 8-18 * * *, cron 30 9 * * *, webhook · OUTPUT: Email, KB Postgres (kb_bevspot_order_lines,kb_daily_report,kb_data_issues,kb_documents,kb_feed_heartbeat,kb_files…) |

### Delta

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ● | 5678 | `jc · Delta · Lib · M3Labor Upload · OneDrive` | `Delta · Lib · M3Labor Upload · OneDrive` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · Delta · Lib · M3Labor Upload · SharePoint Accounting` | `Delta · Lib · M3Labor Upload · SharePoint Accounting` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · Delta · Lib · OneDrive Upload` | `Delta · Lib · OneDrive Upload` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · Delta · M3 Labor · I. Actual vs Schedule Report of Housekeeping` | `Delta · M3 Labor · I. Actual vs Schedule Report of Housekeeping` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email → Rayza.fernandez@hilton.com, pbiahskp@gmail.com |
| ● | 5678 | `jc · Delta · M3 Labor · J. Actual vs Schedule Report of Engineering` | `Delta · M3 Labor · J. Actual vs Schedule Report of Engineering` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email |
| ● | 5678 | `jc · Delta · M3 Labor · K. Actual vs Schedule Report of F&B Jobs` | `Delta · M3 Labor · K. Actual vs Schedule Report of F&B Jobs` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email → er@gemhosp.com |
| ● | 5678 | `jc · Delta · M3 Labor · L. Actual vs Schedule Report of Front Office` | `Delta · M3 Labor · L. Actual vs Schedule Report of Front Office` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email → Rayza.fernandez@hilton.com |
| ● | 5678 | `jc · Delta · M3Labor · ActVsSched · FnB · Daily 2:50a+8:05a` | `Delta · M3Labor · ActVsSched · FnB · Daily 2:50a+8:05a` | RUNS: daily 02:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Delta · M3Labor · ActVsSched · Hotel · Daily 2:50a+8:05a` | `Delta · M3Labor · ActVsSched · Hotel · Daily 2:50a+8:05a` | RUNS: daily 02:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Delta · M3Labor · AIDetail · AllDepts · Daily 3:40a+10:50a` | `Delta · M3Labor · AIDetail · AllDepts · Daily 3:40a+10:50a` | RUNS: daily 03:00 UTC, daily 10:00 UTC, manual · OUTPUT: Email, OneDrive, SharePoint |
| ● | 5678 | `jc · Delta · M3Labor · LaborSummary · AllDepts · Daily 6:20a+8:20a (stored, no email)` | `Delta · M3Labor · LaborSummary · AllDepts · Daily 6:20a+8:20a (stored, no email)` | RUNS: daily 06:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: OneDrive, SharePoint, Email → ir@cicerohg.com, mp@cicerohg.com, rajul.pillai@hilton.com, sp@cicerohg.com |
| ● | 5678 | `jc · Delta · M3Labor · Live · AllDepts · Hourly :35 6a-11p` | `Delta · M3Labor · Live · AllDepts · Hourly :35 6a-11p` | RUNS: cron 35 6-23 * * *, manual · OUTPUT: KB Postgres (kb_ingest,kb_labor_live,kb_labor_live_load…) |
| ● | 5678 | `jc · Delta · M3Labor · PunchDetail · FnB-Hourly · Daily 2:50a+8:05a` | `Delta · M3Labor · PunchDetail · FnB-Hourly · Daily 2:50a+8:05a` | RUNS: daily 02:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Delta · M3Labor · PunchDetail · FnB-Salary · Daily 2:50a+8:05a` | `Delta · M3Labor · PunchDetail · FnB-Salary · Daily 2:50a+8:05a` | RUNS: daily 02:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Delta · M3Labor · PunchDetail · Hotel-Hourly · Daily 2:50a+8:05a` | `Delta · M3Labor · PunchDetail · Hotel-Hourly · Daily 2:50a+8:05a` | RUNS: daily 02:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Delta · M3Labor · PunchDetail · Hotel-Salary · Daily 2:50a+8:05a` | `Delta · M3Labor · PunchDetail · Hotel-Salary · Daily 2:50a+8:05a` | RUNS: daily 02:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Delta · M3Labor · RawReports (19) · AllDepts · Daily + Sat Weekly` | `Delta · M3Labor · RawReports (19) · AllDepts · Daily + Sat Weekly` | RUNS: daily 03:00 UTC, daily 07:00 UTC, manual, webhook, daily 04:00 UTC · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Delta · Night Audit · DRY RUN discovery test (DELETE AFTER USE)` | `Delta · Night Audit · DRY RUN discovery test (DELETE AFTER USE)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Delta · Night Audit · Group mailbox → SharePoint (DRAFT)` | `Delta · Night Audit · Group mailbox → SharePoint (DRAFT)` | RUNS: cron 0 8 * * *, manual · OUTPUT: OneDrive, SharePoint |

### DoubleTree

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ● | 5678 | `jc · DoubleTree · Lib · M3Labor Upload · OneDrive` | `DoubleTree · Lib · M3Labor Upload · OneDrive` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · DoubleTree · Lib · M3Labor Upload · SharePoint Accounting` | `DoubleTree · Lib · M3Labor Upload · SharePoint Accounting` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · DoubleTree · Lib · OneDrive Upload` | `DoubleTree · Lib · OneDrive Upload` | RUNS: no trigger · OUTPUT: OneDrive, SharePoint |
| ● | 5678 | `jc · DoubleTree · M3 Labor · I. Actual vs Schedule Report of Housekeeping` | `DoubleTree · M3 Labor · I. Actual vs Schedule Report of Housekeeping` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email → Rayza.fernandez@hilton.com, pbiahskp@gmail.com |
| ● | 5678 | `jc · DoubleTree · M3 Labor · J. Actual vs Schedule Report of Engineering` | `DoubleTree · M3 Labor · J. Actual vs Schedule Report of Engineering` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email |
| ● | 5678 | `jc · DoubleTree · M3 Labor · K. Actual vs Schedule Report of F&B Jobs` | `DoubleTree · M3 Labor · K. Actual vs Schedule Report of F&B Jobs` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email → er@gemhosp.com |
| ● | 5678 | `jc · DoubleTree · M3 Labor · L. Actual vs Schedule Report of Front Office` | `DoubleTree · M3 Labor · L. Actual vs Schedule Report of Front Office` | RUNS: manual, webhook, daily 06:00 UTC · OUTPUT: Email → Rayza.fernandez@hilton.com |
| ● | 5678 | `jc · DoubleTree · M3Labor · ActVsSched · FnB · Daily 3:10a+8:25a` | `DoubleTree · M3Labor · ActVsSched · FnB · Daily 3:10a+8:25a` | RUNS: daily 03:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · M3Labor · ActVsSched · Hotel · Daily 3:10a+8:25a` | `DoubleTree · M3Labor · ActVsSched · Hotel · Daily 3:10a+8:25a` | RUNS: daily 03:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · M3Labor · AIDetail · AllDepts · Daily 4:00a+11:10a` | `DoubleTree · M3Labor · AIDetail · AllDepts · Daily 4:00a+11:10a` | RUNS: daily 04:00 UTC, daily 11:00 UTC, manual · OUTPUT: Email, OneDrive, SharePoint |
| ● | 5678 | `jc · DoubleTree · M3Labor · LaborSummary · AllDepts · Daily 6:40a+8:40a (email Fadi/Martin/Tosh)` | `DoubleTree · M3Labor · LaborSummary · AllDepts · Daily 6:40a+8:40a (email Fadi/Martin/Tosh)` | RUNS: daily 06:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: OneDrive, SharePoint, Email → FO@cicerohg.com, MP@cicerohg.com, SP@cicerohg.com, mp@cicerohg.com |
| ● | 5678 | `jc · DoubleTree · M3Labor · Live · AllDepts · Hourly :55 6a-11p` | `DoubleTree · M3Labor · Live · AllDepts · Hourly :55 6a-11p` | RUNS: cron 55 6-23 * * *, manual · OUTPUT: KB Postgres (kb_ingest,kb_labor_live,kb_labor_live_load…) |
| ● | 5678 | `jc · DoubleTree · M3Labor · PunchDetail · FnB-Hourly · Daily 3:10a+8:25a` | `DoubleTree · M3Labor · PunchDetail · FnB-Hourly · Daily 3:10a+8:25a` | RUNS: daily 03:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · M3Labor · PunchDetail · FnB-Salary · Daily 3:10a+8:25a` | `DoubleTree · M3Labor · PunchDetail · FnB-Salary · Daily 3:10a+8:25a` | RUNS: daily 03:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · M3Labor · PunchDetail · Hotel-Hourly · Daily 3:10a+8:25a` | `DoubleTree · M3Labor · PunchDetail · Hotel-Hourly · Daily 3:10a+8:25a` | RUNS: daily 03:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · M3Labor · PunchDetail · Hotel-Salary · Daily 3:10a+8:25a` | `DoubleTree · M3Labor · PunchDetail · Hotel-Salary · Daily 3:10a+8:25a` | RUNS: daily 03:00 UTC, daily 08:00 UTC, manual, webhook · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · M3Labor · RawReports (19) · AllDepts · Daily + Sat Weekly` | `DoubleTree · M3Labor · RawReports (19) · AllDepts · Daily + Sat Weekly` | RUNS: daily 03:00 UTC, daily 07:00 UTC, manual, webhook, daily 05:00 UTC · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · DoubleTree · Toast+M3 · F&B hourly pay + tips email · Daily 9:30a (webhook from dt-fnb-daily.timer)` | `DoubleTree · Toast+M3 · F&B hourly pay + tips email · Daily 9:30a (webhook from dt-fnb-daily.timer)` | RUNS: webhook · OUTPUT: Email → FO@cicerohg.com, MP@cicerohg.com, SP@cicerohg.com |

### Cicero HG

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Cicero HG · CHG - Attachment Automation Preflight` | `Cicero · CHG - Attachment Automation Preflight` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · CHG - Attachment Failure Alerts to IT` | `Cicero · CHG - Attachment Failure Alerts to IT` | RUNS: manual · OUTPUT: Email |
| ○ | 5678 | `jc · Cicero HG · CHG - Collect Company Mail Attachments` | `Cicero · CHG - Collect Company Mail Attachments` | RUNS: cron */15 * * * *, manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · CHG - Controlled E2E Test Sender` | `Cicero · CHG - Controlled E2E Test Sender` | RUNS: manual · OUTPUT: Email → rp@cicerohg.com |
| ○ | 5678 | `jc · Cicero HG · CHG - Controlled Production Alert Test` | `Cicero · CHG - Controlled Production Alert Test` | RUNS: cron * * * * * · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · CHG - File SharePoint Documents Every 2 Hours` | `Cicero · CHG - File SharePoint Documents Every 2 Hours` | RUNS: cron 0 */2 * * *, manual · OUTPUT: Email |
| ○ | 5678 | `jc · Cicero HG · CHG - Health Failure Alert to IT` | `Cicero · CHG - Health Failure Alert to IT` | RUNS: manual · OUTPUT: Email |
| ○ | 5678 | `jc · Cicero HG · CHG · Native · Classify (dry-run)` | `Cicero · CHG · Native · Classify (dry-run)` | RUNS: cron */15 * * * *, manual · OUTPUT: KB Postgres, SharePoint |
| ○ | 5678 | `jc · Cicero HG · CHG · Native · Collect (dry-run)` | `Cicero · CHG · Native · Collect (dry-run)` | RUNS: cron */15 * * * *, manual · OUTPUT: KB Postgres, SharePoint |
| ○ | 5678 | `jc · Cicero HG · GL Report - manual, OneDrive in, Excel out` | `Cicero · GL Report - manual, OneDrive in, Excel out` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Cicero HG · IT Mailbox - Categorize Emails (it@cicerohg.com)` | `Cicero · IT Mailbox - Categorize Emails (it@cicerohg.com)` | RUNS: manual · OUTPUT: Email |
| ○ | 5678 | `jc · Cicero HG · KB API – ChatGPT Actions (all businesses)` | `Cicero · KB API – ChatGPT Actions (all businesses)` | RUNS: webhook · OUTPUT: KB Postgres (kb_dept_vs_budget,kb_documents,kb_folder_map,kb_get_document,kb_list_documents,kb_reader…) |
| ● | 5679 | `jc · Cicero HG · KB API – ChatGPT Actions (all businesses)` | `Cicero · KB API – ChatGPT Actions (all businesses)` | RUNS: webhook · OUTPUT: KB Postgres (kb_dept_vs_budget,kb_documents,kb_folder_map,kb_get_document,kb_hidden_businesses,kb_list_documents…) |
| ○ | 5678 | `jc · Cicero HG · KB MCP – all businesses` | `Cicero · KB MCP – all businesses` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_documents,kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ● | 5679 | `jc · Cicero HG · KB MCP – all businesses` | `Cicero · KB MCP – all businesses` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_documents,kb_folder_map,kb_get_document,kb_hidden_businesses,kb_list_documents,kb_reader…) |
| ○ | 5678 | `jc · Cicero HG · KB – SharePoint Sync` | `Cicero · KB – SharePoint Sync` | RUNS: every 15 min, manual · OUTPUT: KB Postgres (kb_apply_delta,kb_claim_batch,kb_ingest,kb_settings,kb_sources…), OneDrive, SharePoint |
| ● | 5679 | `jc · Cicero HG · KB – SharePoint Sync` | `Cicero · KB – SharePoint Sync` | RUNS: every 15 min, manual · OUTPUT: KB Postgres (kb_apply_delta,kb_claim_batch,kb_exclude_patterns,kb_ingest,kb_settings,kb_sources…), OneDrive, SharePoint |
| ○ | 5678 | `jc · Cicero HG · My workflow` | `Cicero · My workflow` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · OneDrive File to Markdown Converter` | `Cicero · OneDrive File to Markdown Converter` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · QuickBooks - Company reporting (read-only)` | `Cicero · QuickBooks - Company reporting (read-only)` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Cicero HG · QuickBooks - Company reporting (read-only)` | `Cicero · QuickBooks - Company reporting (read-only)` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · QuickBooks - Connected company directory` | `Cicero · QuickBooks - Connected company directory` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Cicero HG · QuickBooks - Connected company directory` | `Cicero · QuickBooks - Connected company directory` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · QuickBooks - Read-only integration verification (manual)` | `Cicero · QuickBooks - Read-only integration verification (manual)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Cicero HG · QuickBooks - Read-only integration verification (manual)` | `Cicero · QuickBooks - Read-only integration verification (manual)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · QuickBooks - SANDBOX connection verification (manual)` | `Cicero · QuickBooks - SANDBOX connection verification (manual)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Cicero HG · QuickBooks - SANDBOX connection verification (manual)` | `Cicero · QuickBooks - SANDBOX connection verification (manual)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · Smart Memory - Document This` | `Cicero · Smart Memory - Document This` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ● | 5679 | `jc · Cicero HG · Smart Memory - Document This` | `Cicero · Smart Memory - Document This` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · Spaces credential test` | `Cicero · Spaces credential test` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · TEMP - IT Docs upload (delete after use)` | `Cicero · TEMP - IT Docs upload (delete after use)` | RUNS: manual · OUTPUT: OneDrive, SharePoint |
| ○ | 5678 | `jc · Cicero HG · TEMP - IT Docs upload DRY (delete after use)` | `Cicero · TEMP - IT Docs upload DRY (delete after use)` | RUNS: manual · OUTPUT: OneDrive, SharePoint |
| ○ | 5678 | `jc · Cicero HG · TEMP probe - mailbox size (read only)` | `Cicero · TEMP probe - mailbox size (read only)` | RUNS: manual · OUTPUT: Email |
| ○ | 5678 | `jc · Cicero HG · Temp Stick – Full API` | `Cicero · Temp Stick – Full API` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Cicero HG · Temp Stick – Full API` | `Cicero · Temp Stick – Full API` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · TMP - OneDrive folder listing (read-only)` | `Cicero · TMP - OneDrive folder listing (read-only)` | RUNS: manual · OUTPUT: OneDrive |
| ○ | 5678 | `jc · Cicero HG · Toast — Connection health (no Toast API calls)` | `Cicero · Toast — Connection health (no Toast API calls)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Cicero HG · Toast — Connection health (no Toast API calls)` | `Cicero · Toast — Connection health (no Toast API calls)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Cicero HG · Toast — Shared authentication (private cache)` | `Cicero · Toast — Shared authentication (private cache)` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ● | 5679 | `jc · Cicero HG · Toast — Shared authentication (private cache)` | `Cicero · Toast — Shared authentication (private cache)` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |
| ○ | 5678 | `jc · Cicero HG · zz · runtime smoke test (delete me)` | `Cicero · zz · runtime smoke test (delete me)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ● | 5678 | `jc · Cicero HG · ⚠️ Automation Failure Response (AI)` | `Cicero · ⚠️ Automation Failure Response (AI)` | RUNS: no trigger · OUTPUT: Email |
| ● | 5679 | `jc · Cicero HG · ⚠️ Automation Failure Response (AI)` | `Cicero · ⚠️ Automation Failure Response (AI)` | RUNS: no trigger · OUTPUT: Email |

### Access

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ● | 5679 | `Paris · Access · directory lookup + invite email` | `_(unchanged)_` | RUNS: webhook · OUTPUT: Email |

### Adelina

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Adelina · KB Agent` | `Adelina · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Adelina · KB Agent` | `Adelina · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Adelina · KB MCP` | `Adelina · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Adelina · KB MCP` | `Adelina · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Backfill DTWDF STR Reports to SharePoint

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Backfill DTWDF STR Reports to SharePoint` | `_(unchanged)_` | RUNS: manual · OUTPUT: Email → kk@cicerohg.com |

### Backfill DTWDF STR Reports to SharePoint (Graph app-only)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Backfill DTWDF STR Reports to SharePoint (Graph app-only)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Bell Bistro

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Bell Bistro · KB Agent` | `Bell Bistro · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Bell Bistro · KB Agent` | `Bell Bistro · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Bell Bistro · KB MCP` | `Bell Bistro · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Bell Bistro · KB MCP` | `Bell Bistro · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Blob backfill

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `_TMP · Blob backfill · Hilton OneDrive (Toast/Ottimate/BevSpot)` | `_(unchanged)_` | RUNS: manual · OUTPUT: OneDrive, SharePoint |

### Chat 9876f5ad-756e-42f7-a71a-4781cd1d14f3

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Chat 9876f5ad-756e-42f7-a71a-4781cd1d14f3` | `_(unchanged)_` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |

### Delta Novi

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Delta Novi · TEMP probe - group mailbox read (read only)` | `Delta Novi · TEMP probe - group mailbox read (read only)` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Delta Novi · TEMP probe - group mailbox read (read only)` | `Delta Novi · TEMP probe - group mailbox read (read only)` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Delta by Marriott

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Delta by Marriott · KB Agent` | `Delta by Marriott · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Delta by Marriott · KB Agent` | `Delta by Marriott · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Delta by Marriott · KB MCP` | `Delta by Marriott · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Delta by Marriott · KB MCP` | `Delta by Marriott · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Downers Grove

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Downers Grove · KB Agent` | `Downers Grove · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Downers Grove · KB Agent` | `Downers Grove · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Downers Grove · KB MCP` | `Downers Grove · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Downers Grove · KB MCP` | `Downers Grove · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Einsteins

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Einsteins · KB Agent` | `Einsteins · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Einsteins · KB Agent` | `Einsteins · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Einsteins · KB MCP` | `Einsteins · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Einsteins · KB MCP` | `Einsteins · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Essential Development

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Essential Development · KB Agent` | `Essential Development · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Essential Development · KB Agent` | `Essential Development · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Essential Development · KB MCP` | `Essential Development · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Essential Development · KB MCP` | `Essential Development · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Essential Development · TSheets - MCP` | `Essential Development · TSheets - MCP` | RUNS: MCP tool · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · Essential Development · TSheets - MCP` | `Essential Development · TSheets - MCP` | RUNS: MCP tool · OUTPUT: in-workflow / tool response only |

### Hilton DB MCP (direct tools, A/B vs agent)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ● | 5679 | `Paris · Hilton DB MCP (direct tools, A/B vs agent)` | `_(unchanged)_` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_booking_pace…) |

### Hilton Orchestrator (Claude Haiku 5.5)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Paris · Hilton Orchestrator (Claude Haiku 5.5)` | `_(unchanged)_` | RUNS: webhook · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_booking_pace…), OneDrive, SharePoint |
| ● | 5679 | `Paris · Hilton Orchestrator (Claude Haiku 5.5)` | `_(unchanged)_` | RUNS: webhook · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_booking_pace…), OneDrive, SharePoint |

### Hilton Orchestrator (Claude Haiku 5.5) (v2)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Paris · Hilton Orchestrator (Claude Haiku 5.5) (v2)` | `_(unchanged)_` | RUNS: webhook · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_booking_pace…), OneDrive, SharePoint |
| ● | 5679 | `Paris · Hilton Orchestrator (Claude Haiku 5.5) (v2)` | `_(unchanged)_` | RUNS: webhook · OUTPUT: KB Postgres (kb_ap_aging,kb_bevspot_inventory,kb_bevspot_purchases,kb_bevspot_recipes,kb_bevspot_transfers,kb_booking_pace…), OneDrive, SharePoint |

### Hilton PBI — Employee tips — 2026-10-20 (read only)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Hilton PBI — Employee tips — 2026-10-20 (read only)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Hilton Teams bot bridge

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Paris · Hilton Teams bot bridge` | `_(unchanged)_` | RUNS: webhook · OUTPUT: KB Postgres (kb_ingest,kb_progress_done…), OneDrive |
| ● | 5679 | `Paris · Hilton Teams bot bridge` | `_(unchanged)_` | RUNS: webhook · OUTPUT: KB Postgres (kb_ingest,kb_progress_done…), OneDrive |

### Italian Restaurant - Auburn Hills

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Italian Restaurant - Auburn Hills · KB Agent` | `Italian Restaurant - Auburn Hills · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Italian Restaurant - Auburn Hills · KB Agent` | `Italian Restaurant - Auburn Hills · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Italian Restaurant - Auburn Hills · KB MCP` | `Italian Restaurant - Auburn Hills · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Italian Restaurant - Auburn Hills · KB MCP` | `Italian Restaurant - Auburn Hills · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### KB – Index Document

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `KB – Index Document` | `_(unchanged)_` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ingest,kb_mark_error,kb_store_chunks…), OneDrive |
| ● | 5679 | `KB – Index Document` | `_(unchanged)_` | RUNS: no trigger · OUTPUT: KB Postgres (kb_ingest,kb_mark_error,kb_store_chunks…), OneDrive |

### M3Labor

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `_TMP · M3Labor · HTTP API test (Payroll Summary)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Marco's Pizza

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Marco's Pizza · KB Agent` | `Marco's Pizza · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Marco's Pizza · KB Agent` | `Marco's Pizza · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Marco's Pizza · KB MCP` | `Marco's Pizza · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Marco's Pizza · KB MCP` | `Marco's Pizza · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Monroe OBGYN

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Monroe OBGYN · KB Agent` | `Monroe OBGYN · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Monroe OBGYN · KB Agent` | `Monroe OBGYN · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Monroe OBGYN · KB MCP` | `Monroe OBGYN · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Monroe OBGYN · KB MCP` | `Monroe OBGYN · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### Starbucks

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · Starbucks · KB Agent` | `Starbucks · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Starbucks · KB Agent` | `Starbucks · KB Agent` | RUNS: manual · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5678 | `jc · Starbucks · KB MCP` | `Starbucks · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |
| ○ | 5679 | `jc · Starbucks · KB MCP` | `Starbucks · KB MCP` | RUNS: MCP tool · OUTPUT: KB Postgres (kb_folder_map,kb_get_document,kb_list_documents,kb_reader,kb_search…) |

### TEST content download (app-only)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `TEST content download (app-only)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Toast Live – Internal validation (manual only)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Toast Live – Internal validation (manual only)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `Toast Live – Internal validation (manual only)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Toast Live – Sales, Menus, Labor

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Bell Bistro + Einstein Bagel · Toast Live – Sales, Menus, Labor` | `_(unchanged)_` | RUNS: webhook, manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `Bell Bistro + Einstein Bagel · Toast Live – Sales, Menus, Labor` | `_(unchanged)_` | RUNS: webhook, manual · OUTPUT: in-workflow / tool response only |

### Toast – True Market + Adelina – API access check

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Toast – True Market + Adelina – API access check` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `Toast – True Market + Adelina – API access check` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Toast — Authentication fixture (no Toast network access)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Toast — Authentication fixture (no Toast network access)` | `_(unchanged)_` | RUNS: no trigger · OUTPUT: in-workflow / tool response only |

### Toast — Cold refresh fixture validation (synthetic tokens only)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Toast — Cold refresh fixture validation (synthetic tokens only)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Toast — Token reuse validation (no business data pulls)

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `Toast — Token reuse validation (no business data pulls)` | `_(unchanged)_` | RUNS: manual · OUTPUT: in-workflow / tool response only |

### Toast+M3

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ● | 5678 | `Hilton · Toast+M3 · F&B hourly pay + tips email · Daily 9a (webhook from fnb-daily.timer)` | `_(unchanged)_` | RUNS: webhook · OUTPUT: OneDrive, SharePoint, Email → MP@cicerohg.com, SP@cicerohg.com, er@gemhosp.com, rajul.pillai@hilton.com |

### True Market + Adelina

| act | inst | current name | → proposed | note (RUNS / OUTPUT) |
|---|---|---|---|---|
| ○ | 5678 | `jc · True Market + Adelina · Toast Live – Sales, Menus, Labor` | `True Market + Adelina · Toast Live – Sales, Menus, Labor` | RUNS: webhook, manual · OUTPUT: in-workflow / tool response only |
| ○ | 5679 | `jc · True Market + Adelina · Toast Live – Sales, Menus, Labor` | `True Market + Adelina · Toast Live – Sales, Menus, Labor` | RUNS: webhook, manual · OUTPUT: in-workflow / tool response only |