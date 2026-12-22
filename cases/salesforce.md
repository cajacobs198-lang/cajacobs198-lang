# Cleaning up Salesforce before an external audit

At a cybersecurity startup, sales and marketing needed reliable account and contact records for segmentation and assignment. Counting duplicate rows alone would miss contacts that had lost their connection to an account.

## Three separate cleanup decisions

| Problem | Work I did |
| --- | --- |
| Duplicate accounts and contacts | Merged records representing the same account or person |
| Leads and orphaned contacts | Migrated leads and reassigned contacts |
| Inconsistent segmentation | Tagged the full Fortune 500 for segmentation |

I also built an event intake pipeline that turned 4,095 booth scans into 2,524 unique contacts. The pipeline deduplicated and enriched the contacts, matched each to an account and assigned an account executive. The gap between scans and contacts describes that event workflow. It does not measure the initial error rate across Salesforce.

## What the audit established

A few months after cleanup, an external audit found issues in less than 1% of records. Without an equivalent baseline audit, I can report the subsequent finding but cannot calculate the percentage improvement.

My [public duplicate finder](https://github.com/cajacobs198-lang/salesforce-dedupe-merge) illustrates how to shortlist pairs for review on a CSV export. Its merge adapter is a simulation. For a future cleanup, I’d collect comparable samples before and after the work, tracking mistaken merges separately from unresolved duplicates.
