# Turning lender replies into offers a rep can compare

At Qualifier, a merchant cash advance broker, I sat with the sales team to understand how they read lender responses to funding submissions. The decision a rep faced was which offer to take to the merchant.

## Separate the decision from the terms

A message can ask for more information without approving or denying anything. I gave that outcome a separate category. Claude agents classified replies, extracted terms such as the amount and rate, updated Salesforce and alerted the rep. The rep still had to decide what to present.

| Incoming reply | Question to check |
| --- | --- |
| Approval | Did the extracted amount and rate come from the offer? |
| Denial | Did the system correctly identify the decision? |
| More information needed | Did the request stay distinct from a final decision? |

## Checking quality over time

I built an evaluation harness, sampled outputs for review, monitored drift and added failure handling and cost controls. The agents processed more than 50,000 replies each month and took on work previously handled by about ten people. Volume alone tells me little about accuracy.

For a follow-up evaluation I’d report decision errors separately from incorrect terms. A correctly classified approval can still contain a wrong rate, and the rep needs both pieces to be right.
