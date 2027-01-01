# analyze.py
# SUMMARY: Breakdown risk is driven by km since the last service (biggest effect), then by how hard
# the car is used (daily km and load factor, which move together). Total mileage and age show NO
# signal: broken-down cars average the same odometer and age as healthy ones.
#
# Run:  python analyze.py     (the scoring logic lives in radar.py)

import pandas as pd

from radar import factor_report, load_history, ranked_fleet

pd.set_option("display.width", 120)

df = load_history()
print(f"{len(df)} cars, {int(df['broke_down'].sum())} broke down ({df['broke_down'].mean():.0%})\n")

print("1. Which columns separate broke-down cars from healthy ones?")
print(factor_report(df).round(2).to_string(index=False))

fleet = ranked_fleet(df)
rule = fleet[fleet["rule_flag"]]
missed = fleet[(~fleet["rule_flag"]) & (fleet["broke_down"] == 1)]
print("\n2. The 80% rule on this history")
print(f"   flagged {len(rule)} cars, {int(rule['broke_down'].sum())} of them broke down "
      f"({rule['broke_down'].mean():.0%})")
print(f"   missed {len(missed)} of the {int(df['broke_down'].sum())} cars that broke down")

print("\n3. Risk score check (same 120 cars the weights come from, so treat it as a guide)")
for n in (10, 20):
    print(f"   top {n} by risk: {fleet.head(n)['broke_down'].mean():.0%} broke down "
          f"(fleet average {df['broke_down'].mean():.0%})")
budget = len(rule)
print(f"   same budget as the rule ({budget} cars): Radar catches {int(fleet.head(budget)['broke_down'].sum())}"
      f" breakdowns, the 80% rule catches {int(rule['broke_down'].sum())}")

print("\n4. Cars ranked by risk, highest first (top 15)")
view = fleet.head(15)[["car_id", "risk", "wear_pct", "rule_flag", "broke_down"]].copy()
view["wear_pct"] = view["wear_pct"].round(0)
print(view.to_string(index=False))
