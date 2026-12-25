# Chaim Jacobs

I’m a GTM engineer and former founder. I build software for sales teams, from the first conversation about a problem through deployment and support.

At Revealbase I built pipelines that processed hundreds of millions of records. More recently, I built agents to read 50,000+ lender replies a month and a search tool for roughly 1,000 sales calls.

## Selected engineering work

These public projects illustrate engineering problems in GTM systems, data infrastructure and network tooling. They use fictional data, public records or mock integrations where appropriate. The professional case studies below describe systems I worked on in practice.

### AI, data engineering and infrastructure

| Project | Engineering question | Stack |
| --- | --- | --- |
| [Sales Intelligence MCP](https://github.com/cajacobs198-lang/sales-intelligence-mcp) | Can a rep check a claim against the exact line in a call? | Python, SQLite FTS5, MCP |
| [Proxify](https://github.com/cajacobs198-lang/proxify) | How can you trace a program's TCP connections without modifying the application? | Python, C, Linux, SOCKS5 |
| [Edge Bot Defense](https://github.com/cajacobs198-lang/edge-bot-defense) | How do you protect a B2B funnel from bots without losing qualified prospects or breaking CRM integrations? | Cloudflare Workers, TypeScript |
| [TLO mTLS Proxy](https://github.com/cajacobs198-lang/tlo-mtls-proxy) | When could a retry cause a second billable lookup? | Node.js, SOAP, mutual TLS |
| [Lead Enrichment Pipeline](https://github.com/cajacobs198-lang/lead-enrichment-pipeline) | What should the CRM store when two providers disagree? | Python, FastAPI, Celery, PostgreSQL |
| [JSON-LD CRM Schemas](https://github.com/cajacobs198-lang/jsonld-crm-schemas) | How do sales and billing share a customer identity across lifecycle stages? | JSON-LD, Python |
| [Warm TLS Pool](https://github.com/cajacobs198-lang/warm-tls-pool) | When do warm proxy tunnels to an enrichment provider stop saving time? | Python, asyncio, TLS |
| [Browser Profile Study](https://github.com/cajacobs198-lang/browser-profile-study) | Did paired desktop and mobile searches return the same hotel rates? | Python, JavaScript |
| [1.Nf3 Opening Study](https://github.com/cajacobs198-lang/nf3-opening-study) | How much of White’s advantage does a rare chess opening move cost? | Python, Stockfish, Lichess |
| [NAIC License Lookup](https://github.com/cajacobs198-lang/naic) | How can an application consolidate insurance producer licenses and appointments across states? | Node.js, Express, EJS |
| [FMCSA Carrier Outreach](https://github.com/cajacobs198-lang/fmcsa-carrier-outreach) | Which new carriers disappear when an update date is missing? | Python, SoQL |

### GTM intelligence and applied machine learning

| Project | Engineering question | Stack |
| --- | --- | --- |
| [ICP Finder](https://github.com/cajacobs198-lang/icp-finder) | How can seed customers define a searchable lookalike audience without confusing similarity with purchase intent? | Python, sentence-transformers, NumPy |
| [AI Lead Scoring](https://github.com/cajacobs198-lang/ai-lead-scoring) | Where does an LLM add value beyond deterministic, auditable scoring rules? | Python, YAML, Claude |
| [Attribution Modeling Toolkit](https://github.com/cajacobs198-lang/attribution-modeling-toolkit) | How does channel credit change under five competing attribution models? | Python, Markov chains, Streamlit |
| [Lead Scoring Engine](https://github.com/cajacobs198-lang/lead-scoring-engine) | How can firmographic and engagement signals become a ranked lead queue? | Python, scikit-learn, SQLite, FastAPI |
| [MCA Lead Scoring](https://github.com/cajacobs198-lang/mca-lead-scoring) | How can underwriting rules and domain-specific features inform funding prioritization? | Python, scikit-learn, FastAPI |
| [MCA Debt Settlement Scoring](https://github.com/cajacobs198-lang/mca-debt-settlement-scoring) | How can eligibility, distress and intent signals inform enrollment prioritization? | Python, scikit-learn, SQLite |

The three supervised lead-scoring engines are synthetic demonstrations, not models validated on real conversion, funding or enrollment outcomes.

### CRM automation and integration prototypes

| Project | Engineering question | Stack |
| --- | --- | --- |
| [GraphCRM](https://github.com/cajacobs198-lang/graphcrm) | How can a CRM use anonymous pricing page visits to score an account without guessing who visited? | Python, JavaScript, optional Neo4j |
| [HubSpot Sync Engine](https://github.com/cajacobs198-lang/hubspot-sync-engine) | How should a bidirectional sync resolve conflicting edits and avoid duplicate writes? | Python, FastAPI, SQLAlchemy |
| [Salesforce Dedupe & Merge](https://github.com/cajacobs198-lang/salesforce-dedupe-merge) | How can fuzzy entity matching produce reviewable merge proposals without comparing every account pair? | Python, RapidFuzz, optional LLM |
| [Warehouse-to-CRM Reverse ETL](https://github.com/cajacobs198-lang/warehouse-to-crm-rev-etl) | How do incremental syncs handle schema drift and preserve replayable state? | Python, YAML, SQLite |
| [Personalized Outbound Engine](https://github.com/cajacobs198-lang/personalized-outbound-engine) | How can supplied research signals produce specific, reviewable email drafts? | Python, Claude, YAML |

These prototypes demonstrate core engineering logic with mock connectors or fixture inputs; their live integration limits are documented in each repository.

## Engineering case studies

- [Moving sales call search from Slack to Claude](cases/calls-wiki.md)
- [Turning lender replies into offers a rep can compare](cases/lender-replies.md)
- [Replacing a failing document workflow in three weeks](cases/apex.md)
- [Delivering a data product into five customers’ systems](cases/revealbase.md)
- [Cleaning up Salesforce before an external audit](cases/salesforce.md)

## Writing

I studied philosophy at York University. I [write about classification, evidence and go-to-market strategy](https://github.com/cajacobs198-lang/Writing). A question I keep coming back to is [when two teams need different definitions of a customer](https://github.com/cajacobs198-lang/Writing/blob/main/why-a-whale-isnt-a-fish-and-what-that-means-for-your-data-model.md).

[Email me](mailto:cajacobs198@gmail.com)
