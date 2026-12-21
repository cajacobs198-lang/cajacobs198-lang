# Chaim Jacobs

I’m a GTM engineer and former founder. I build AI and data systems for sales teams. I work with the people who use them, from the first conversation about a problem to deployment and support. Before joining GTM teams, I founded a B2B data company and onboarded its customers myself.

My forward-deployed engineering work spans search, data quality and CRM integrations. The four examples below use public records or fictional data.

## [Sales Intelligence MCP](https://github.com/cajacobs198-lang/sales-intelligence-mcp)

**How can a rep check what a buyer actually said?** I built a read-only Python MCP server that searches sales calls with SQLite FTS5 and BM25. It returns a call ID and line number so a reader can check the source.

For example, the [procurement note](https://github.com/cajacobs198-lang/sales-intelligence-mcp/blob/main/demo/wiki/sales/procurement.md) says the buyer requested a retention policy and two customer references. You can verify both in [the second fictional call](https://github.com/cajacobs198-lang/sales-intelligence-mcp/blob/main/demo/calls.jsonl#L2).

The [offline evaluation](https://github.com/cajacobs198-lang/sales-intelligence-mcp/blob/main/evaluate.py) checks six fictional calls. All nine labeled searches returned the expected call and line first. Four negative queries returned no matches. The [integration test](https://github.com/cajacobs198-lang/sales-intelligence-mcp/blob/main/tests/test_mcp.py#L74-L127) starts the server, searches the corpus and checks the returned text against the underlying transcript.

## [FMCSA Carrier Outreach](https://github.com/cajacobs198-lang/fmcsa-carrier-outreach)

**How do you find new carriers when the update date is missing?** My first filter missed recent registrations. In one produce-hauler search, accepting a recent registration date as evidence of freshness changed the result from 18 records to 127.

The tool filters the public registry at the source, checks that every matching row arrived, merges duplicate records and flags ambiguous contacts for review. The [tests](https://github.com/cajacobs198-lang/fmcsa-carrier-outreach/blob/main/tests/test_contacts.py#L69-L103) cover missing dates, shared email addresses and incomplete downloads.

## [HubSpot Sync Engine](https://github.com/cajacobs198-lang/hubspot-sync-engine)

**What happens when a CRM sync runs twice?** The worker hashes each company payload and keeps track of the last successful write. [Tests](https://github.com/cajacobs198-lang/hubspot-sync-engine/blob/main/tests/test_idempotency.py#L25-L43) verify that an unchanged record gets skipped and a changed one is sent again.

This is a reference implementation tested with a mock client. The [integration notes](https://github.com/cajacobs198-lang/hubspot-sync-engine#known-limitations) cover what remains before connecting a live portal.

## [Lead Enrichment Pipeline](https://github.com/cajacobs198-lang/lead-enrichment-pipeline)

**Which employee count should a rep trust?** In the [sample conflict](https://github.com/cajacobs198-lang/lead-enrichment-pipeline/blob/main/tests/test_normalizer.py), one provider returns 8,500 and another returns 7,000. The service selects a value using a configurable provider ranking and saves the alternative alongside its source. A [timeout test](https://github.com/cajacobs198-lang/lead-enrichment-pipeline/blob/main/tests/test_api.py) checks that one failed lookup leaves the other provider’s results intact.

## More work

- [AI lead scoring](https://github.com/cajacobs198-lang/ai-lead-scoring) combines configurable rules with an optional Claude classifier.
- [Browser profile study](https://github.com/cajacobs198-lang/browser-profile-study) compares matched hotel rates with paired screenshots and reproducible analysis.
- [Writing](https://github.com/cajacobs198-lang/Writing) collects my essays on philosophy, go-to-market strategy and data modeling.

## Contact

[cajacobs198@gmail.com](mailto:cajacobs198@gmail.com)
