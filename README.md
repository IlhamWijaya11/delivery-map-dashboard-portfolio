# US Delivery Performance Map

An interactive map dashboard for a fictional online retailer. It answers one question: which states get late deliveries, and why?

![Dashboard](images/dashboard.png)

## Key findings
- Orders sent from a farther warehouse were 16.4% of shipments but 54.8% of late deliveries.
- Their late rate was 47.2%, compared with 7.6% from the nearest warehouse.
- California had 404 late shipments. 84% of them were sent from a farther warehouse.

**Recommendation:** keep more stock at the Reno warehouse. Company-wide, moving half of the farther shipments to the nearest warehouse would cut the late rate from 14.1% to an estimated 10.8%.

## Features
- Map with four metrics, plus click-to-drill-down with warehouse routes
- Filters by quarter, warehouse, carrier, service and state
- Carrier and distance heatmap, monthly trend and state ranking
- What-if slider that estimates late deliveries avoided and shipping cost saved
- Sortable table of all states; works on mobile and in dark mode

## What's inside
| Path | Contents |
|---|---|
| `index.html` | The dashboard. Open it in any browser |
| `data/shipments.csv` | 16,000 synthetic shipments |
| `sql/analysis.sql` | The main findings as SQL queries |
| `scripts/` | Python that generates the data and builds the page |

Rebuild: `pip install pandas numpy`, then `python scripts/build.py`

State shapes come from [us-atlas](https://github.com/topojson/us-atlas) (license in `data/us_states_LICENSE.txt`).

*Demo project. All shipment data is synthetic and the company is fictional.*
