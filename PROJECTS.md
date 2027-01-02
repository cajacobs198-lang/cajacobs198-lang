# Projects and experiments

[Back to my profile](README.md) · [Professional case studies](README.md#systems-in-production)

## Sales tools and account data

| Project | Question | Built with |
| --- | --- | --- |
| [CRM Explorer](https://github.com/cajacobs198-lang/crm-explorer) | Why can a brand-new listing show 10 days on market, and what else depends on that field? | JavaScript, Python, Salesforce metadata |
| [Sales Intelligence MCP](https://github.com/cajacobs198-lang/sales-intelligence-mcp) | Which transcript line supports the rep’s conclusion? | Python, SQLite FTS5, MCP |
| [FMCSA Carrier Outreach](https://github.com/cajacobs198-lang/fmcsa-carrier-outreach) | Which new carriers disappear when a record has no update date? | Python, SoQL |
| [GraphCRM](https://github.com/cajacobs198-lang/graphcrm) | How should an anonymous visit affect an account score and the people a rep can contact? | Python, JavaScript, optional Neo4j |
| [Lead Enrichment Pipeline](https://github.com/cajacobs198-lang/lead-enrichment-pipeline) | When providers disagree, what value should we keep and how do we explain it? | Python, FastAPI, Celery, PostgreSQL |
| [JSON-LD CRM Schemas](https://github.com/cajacobs198-lang/jsonld-crm-schemas) | How do sales and billing share customer identity across lifecycle stages? | JSON-LD, Python |
| [NAIC License Lookup](https://github.com/cajacobs198-lang/naic) | How can we bring together producer licenses and appointments across states? | Node.js, Express, EJS |

## Integrations and automation

| Project | Question | Built with |
| --- | --- | --- |
| [TLO mTLS Proxy](https://github.com/cajacobs198-lang/tlo-mtls-proxy) | When could retrying a SOAP request cause a second billable lookup? | Node.js, Docker, mutual TLS |
| [HubSpot Sync Engine](https://github.com/cajacobs198-lang/hubspot-sync-engine) | Which edit should win when a CRM and a source system disagree? | Python, FastAPI, SQLAlchemy |
| [Salesforce Dedupe & Merge](https://github.com/cajacobs198-lang/salesforce-dedupe-merge) | How do we shortlist duplicate accounts for review without comparing every possible pair? | Python, RapidFuzz |
| [Warehouse-to-CRM Reverse ETL](https://github.com/cajacobs198-lang/warehouse-to-crm-rev-etl) | How do we spot schema changes between syncs? | Python, YAML, SQLite |
| [Edge Bot Defense](https://github.com/cajacobs198-lang/edge-bot-defense) | How can we flag suspicious form submissions without losing requests from real buyers? | Cloudflare Workers, TypeScript |

The HubSpot and reverse ETL prototypes run against mock systems. The Salesforce tool reads CSV exports and simulates merges. The TLO demo runs a local certificate exchange against a fictional service.

## Prospecting and measurement

| Project | Question | Built with |
| --- | --- | --- |
| [ICP Finder](https://github.com/cajacobs198-lang/icp-finder) | Which companies resemble existing customers, and what does that tell us about intent? | Python, sentence-transformers, NumPy |
| [AI Lead Scoring](https://github.com/cajacobs198-lang/ai-lead-scoring) | How much of a lead score comes from rules and how much comes from the classifier? | Python, YAML, Claude |
| [Attribution Modeling Toolkit](https://github.com/cajacobs198-lang/attribution-modeling-toolkit) | How does channel credit change under five attribution models? | Python, Markov chains, Streamlit |
| [Personalized Outbound Engine](https://github.com/cajacobs198-lang/personalized-outbound-engine) | Which research signal supports a draft’s opening line? | Python, Claude, CSV |
| [Meeting Prep Agent](https://github.com/cajacobs198-lang/meeting-prep-agent) | What belongs in a one-page sales brief? | Python, Markdown |
| [Deliverability Monitor](https://github.com/cajacobs198-lang/deliverability-monitor) | How do we associate each test message with its placement run? | Python, SendGrid, Postmark |

Outbound drafts and meeting briefs use sample research. The deliverability demo simulates mailbox polling.

### Supervised scoring examples

These projects use synthetic outcomes. Their evaluations measure how well the models recover patterns in generated data. Real conversion, funding and enrollment rates require separate validation.

- [Lead Scoring Engine](https://github.com/cajacobs198-lang/lead-scoring-engine) ranks business leads by conversion probability.
- [MCA Lead Scoring](https://github.com/cajacobs198-lang/mca-lead-scoring) explores funding decisions and the effect of class imbalance.
- [MCA Debt Settlement Scoring](https://github.com/cajacobs198-lang/mca-debt-settlement-scoring) separates eligibility rules from enrollment likelihood.

## Infrastructure and side projects

- [Proxify](https://github.com/cajacobs198-lang/proxify) traces a program’s network connections on Linux using C and Python.
- [Warm TLS Pool](https://github.com/cajacobs198-lang/warm-tls-pool) measures when keeping a proxy tunnel open saves time in a local simulation.
- [Browser Profile Study](https://github.com/cajacobs198-lang/browser-profile-study) compares hotel prices returned for paired mobile and desktop searches.
- [1.Nf3 Opening Study](https://github.com/cajacobs198-lang/nf3-opening-study) looks for rare chess moves that preserve White’s opening advantage.

## Writing

I studied philosophy at York University. In [Why a Whale Isn’t a Fish](https://github.com/cajacobs198-lang/Writing/blob/main/why-a-whale-isnt-a-fish-and-what-that-means-for-your-data-model.md), I ask when two teams should use different definitions of a customer.

[More essays on go-to-market strategy and data modeling](https://github.com/cajacobs198-lang/Writing)
