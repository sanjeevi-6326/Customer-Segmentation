# RFM Customer Segmentation

**Bottom line:** win back the At Risk group first. 30 customers gave ₹39.8 lakh (25.3% of sales) but last ordered about 214 days ago on average.

![Segments](rfm_chart.png)

## Segments and actions
| Segment | Customers | Sales (₹ lakh) | Share | Action |
|---|---|---|---|---|
| Loyal | 36 | 51.5 | 32.8% | Loyalty points and related-product offers |
| Champions | 25 | 48.0 | 30.6% | Early access and referral rewards |
| At Risk | 30 | 39.8 | 25.3% | Personal win-back offer |
| Needs Attention | 13 | 8.8 | 5.6% | Reminder with a limited-time offer |
| New or Recent | 6 | 6.1 | 3.9% | Welcome message and second-order discount |
| Lost | 10 | 2.9 | 1.8% | Low-cost email only |

## Method
- Recency: days since last order. Frequency: number of orders. Monetary: total spend.
- Each is scored 1 to 3 by ranking customers into equal-sized thirds (3 is best).
- Segments are assigned by the rules in `rfm.py`, checked in order.

## Choices
Three score levels suit a small base of 120 customers. Rank-based scoring keeps groups balanced.

## Limitations
The data is randomly generated. Tied values are split by rank, so similar customers can get different scores. The actions are untested.

## What I would do differently next time
Use real data and test each action with a control group.

## Run
`python build_db.py && python rfm.py`
