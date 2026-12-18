## Chaim Jacobs · GTM engineer

I build the systems that sit between a company's data, its CRM and its revenue team: enrichment, scoring, CRM sync, and AI tools that cite their sources instead of guessing.

### Start here

**[sales-intelligence-mcp](https://github.com/cajacobs198-lang/sales-intelligence-mcp)**: an MCP server that lets an AI assistant answer questions about sales calls ("which B2B calls bring up procurement, and what was said?") with cited call IDs and line numbers. It uses SQLite full-text search with BM25 ranking and opens the database read-only with a time limit on every query. It treats transcript text as untrusted input, rebuilds databases atomically after checksum checks, and runs a full MCP integration test on Linux and macOS in CI.

**[browser-profile-study](https://github.com/cajacobs198-lang/browser-profile-study)**: a reproducible experiment on whether websites show different content to different browsers. Booking.com offered mobile-only prices 8–9% lower on 4 of 8 matched hotel rates, and Python.org picks the installer from the User-Agent in 12 of 12 visits. It includes the capture scripts, the raw observations and an offline re-analysis. It also says plainly what the data can't show.

### GTM reference implementations

Small repos, one GTM problem each. Most run offline with mock providers or bundled sample data, so you can clone one and run it without API keys. The table shows which integrations call a real API and which are still mocked.

| Repo | Problem | Real integrations | Offline mode |
| --- | --- | --- | --- |
| [lead-enrichment-pipeline](https://github.com/cajacobs198-lang/lead-enrichment-pipeline) | Reconcile several enrichment vendors into one record that keeps provenance | Apollo, People Data Labs, Clearbit HTTP clients | Mock provider |
| [ai-lead-scoring](https://github.com/cajacobs198-lang/ai-lead-scoring) | Rules + LLM lead scoring with a reason for each signal | Claude | Rules only |
| [icp-finder](https://github.com/cajacobs198-lang/icp-finder) | Five seed customers in, ranked lookalike companies out | sentence-transformers or OpenAI embeddings, Claude re-rank | Bundled company list |
| [hubspot-sync-engine](https://github.com/cajacobs198-lang/hubspot-sync-engine) | Postgres ↔ HubSpot sync with per-field conflict policies and an audit log | HubSpot CRM v3 API, webhook signature check | Mock HubSpot client |
| [salesforce-dedupe-merge](https://github.com/cajacobs198-lang/salesforce-dedupe-merge) | Fuzzy account dedupe with a dry run and audit log before any merge | Salesforce (simple-salesforce), Claude tiebreaker | CSV input |
| [personalized-outbound-engine](https://github.com/cajacobs198-lang/personalized-outbound-engine) | Cold emails that must cite a specific research signal | Claude (research sources are stubbed) | Fixture prospects |
| [deliverability-monitor](https://github.com/cajacobs198-lang/deliverability-monitor) | Inbox vs. spam placement tracking per sending domain | SendGrid, Postmark (mailbox polling is mocked) | Mock sender + poller |
| [warehouse-to-crm-rev-etl](https://github.com/cajacobs198-lang/warehouse-to-crm-rev-etl) | YAML-defined reverse ETL with incremental sync and schema-drift checks | None yet: adapter interface + mocks | Mock warehouse + CRM |
| [meeting-prep-agent](https://github.com/cajacobs198-lang/meeting-prep-agent) | One-page pre-call brief from company and people research | None yet: planner loop + fixture tools | Fixture data |
| [attribution-modeling-toolkit](https://github.com/cajacobs198-lang/attribution-modeling-toolkit) | First-touch, last-touch, linear, time-decay and Markov attribution side by side | n/a (pandas + Streamlit) | Synthetic touchpoints |

Two repos include an architecture decision record in `docs/`: warehouse-to-crm-rev-etl (build vs. buy for reverse ETL) and meeting-prep-agent (LangGraph vs. a plain loop).

### Stack

Python first: FastAPI, SQLAlchemy, pydantic, pandas, Celery, the Anthropic SDK and the MCP Python SDK. SQLite or Postgres for state, Docker Compose where it helps.

### Contact

[cajacobs198@gmail.com](mailto:cajacobs198@gmail.com)
