# Breakdown Radar — pitch

**KM-Wächter** answers "who is worn?". **Breakdown Radar** answers "who is likely to break down?" — and
shows the fleet team exactly where the classic 80% service rule is blind.

## Who it is for
Fleet managers, car-rental and car-subscription operators, and workshop partners who service
hundreds or thousands of vehicles on a fixed kilometre interval.

## What it does
- Keeps the existing, trusted rule: a car is flagged at 80% of its 15,000 km service interval.
- Adds a 0–100 breakdown-risk score per car, learned from labelled history.
- Shows on one web page where the rule is silent but the risk is high, and which breakdowns it never warned about.
- Proves, with the company's own data, that the "obvious" factors (total mileage, car age) do not predict breakdowns here. Km since last service and how hard the car is used do.

## What it is worth
- A breakdown is an unplanned cost: a tow, a loan car, a missed booking and an upset customer. A planned service is a scheduled, cheaper visit.
- On the sample history (120 cars, 26 breakdowns), using the same 32 alerts per cycle as the 80% rule, the Radar surfaces **19** of the breakdowns versus **17** for the rule. The rule alone never warned about **9** of them.
- Scaled to a 6,000-car fleet, each extra breakdown avoided per cycle is a cost the team can count, and the same alert budget is simply pointed at better cars.

## Honest limits
- The sample is small (120 cars) and the scores are measured on the same cars they were learned from. The next step is to validate on fresh months of data before relying on it.
- It ranks risk. It does not replace the service rule, and the rule is unchanged.

## Run it
```
python analyze.py        # the analysis in the terminal
python radar_web.py      # then open http://127.0.0.1:8000
```
