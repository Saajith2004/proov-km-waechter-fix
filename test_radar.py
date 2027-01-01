# test_radar.py
from radar import factor_report, load_history, ranked_fleet


def test_mileage_and_age_carry_no_signal():
    report = factor_report(load_history()).set_index("factor")
    assert abs(report.loc["odometer_km", "effect"]) < 0.1
    assert abs(report.loc["age_years", "effect"]) < 0.1
    assert report.loc["km_since_service", "effect"] > 0.5


def test_risk_is_0_to_100_and_sorted_highest_first():
    fleet = ranked_fleet(load_history())
    assert fleet["risk"].between(0, 100).all()
    assert fleet["risk"].is_monotonic_decreasing


def test_rule_flag_uses_the_80_percent_rule():
    fleet = ranked_fleet(load_history()).set_index("car_id")
    assert fleet.loc["VOS-1822", "rule_flag"]          # 93% worn
    assert not fleet.loc["VOS-1471", "rule_flag"]      # 76% worn
