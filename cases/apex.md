# Replacing a failing document workflow in three weeks

Qualifier’s operations team regularly had to rerun failed document workflows in Zapier. Each rerun consumed staff time, and the business was paying thousands of dollars per month in platform fees.

## The implementation decision

The company was considering a developer hire or a three- to four-month consulting engagement. I chose a third route. I built the integration directly in Salesforce Apex so the team could maintain the workflow in the system it already used.

## What changed

I completed the replacement in three weeks. The document workflow ran about ten times faster, operations errors fell roughly 70%, and we eliminated thousands of dollars in monthly Zapier fees. The consulting estimate was a planning alternative. We never ran a parallel consulting project to compare the two.

I keep these results separate from a broader effort to automate operations across Python and Apex. The larger effort covered workflows beyond documents.

For a similar migration, I’d record the processing time distribution and manual reruns per thousand documents before cutover. That would make it easier to distinguish improvements in typical cases from changes in the slowest ones.
