# Moving sales call search from Slack to Claude

At a cybersecurity startup, reps preparing for meetings needed to know what buyers had actually said. A summary could point to an issue, but each rep still needed a way to check the original wording.

## Where the first version fell short

I built a Slack bot with an OpenAI agent. It saw little use. The team already worked in Claude, so I moved search into that workflow through an MCP server. Usage picked up after the move. I don’t have a before-and-after adoption percentage.

## Deciding what belonged in search

The sales archive included conversations that a rep had no reason to retrieve. I excluded internal, partner and board calls. I deployed the server in a private AWS network accessible through the company VPN and issued individual tokens. Reps could retrieve quotations and use account briefs to review previous conversations before a first new-business meeting.

The system made roughly 1,000 recorded calls searchable for about 25 reps and executives. Those figures describe archive size and audience, not weekly active users.

## Reproducing the retrieval step

The [public rebuild](https://github.com/cajacobs198-lang/sales-intelligence-mcp) uses fictional calls and a local read-only index. Try the phrase “our pricing” in the B2B segment and check line 1 of `demo-b2b-001`. That exercises the citation path independently of the private deployment.

If I repeated the rollout, I’d track the fraction of users who return to search each week and how often they open the supporting evidence.
