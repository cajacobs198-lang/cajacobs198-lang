# Delivering a data product into five customers’ systems

I founded Revealbase as a solo, bootstrapped B2B data company. I ran outbound sales, signed the contracts, built the product and handled support. A sale meant I also had to get the records into a system the customer could use.

## From source records to customer records

```mermaid
flowchart LR
  A[Hundreds of sources] --> B[Python pipelines and distributed workers]
  B --> C[Standardize and validate fields]
  C --> D[Resolve identities and merge duplicates]
  D --> E[Customer delivery]
  E --> F[Salesforce]
  E --> G[MongoDB or Elasticsearch]
  E --> H[JSONL files]
```

I used PostgreSQL, Docker and distributed workers to process hundreds of millions of B2B records. I designed the data model and wrote rules for identity resolution, deduplication, validation and enrichment. Standardizing phone numbers and email addresses made it possible to compare fields across sources with different conventions.

## Delivery shaped the product

I ran discovery and onboarding personally. Some customers needed a direct integration while others could use a file. When an integration broke, the support call came to me. Two customers paid for quarterly refreshes on top of their contracts.

I signed five annual contracts at $30,000 each. I wound down Revealbase in 2023 and moved into finding high-value leads at Qualifier.

A design question I’d prioritize today is how to explain why a specific field changed between deliveries. My [public enrichment example](https://github.com/cajacobs198-lang/lead-enrichment-pipeline) explores that question by retaining a selected value and the alternatives supplied by other providers.
