# Day 84 - 2026-12-29
# Tiffin Cost Calculator
# Practical everyday tool: school ba office er tiffin basha
# theke nile mashe koto khoroch hoy, ar bahire theke kinle
# koto lagto - duita pasapasi hisab kore koto taka bache
# seta ber kore dey. Protidin er tiffin khoroch, mashe koydin
# tiffin lage ar bahirer khabar er dam dilei hobe - student
# ba chakrijibi der masik khoroch er plan korte kaje lage.
# Dam gula nijer khoroch onujayi dite hobe.

import argparse


def tiffin_cost(home_cost_per_day, days_per_month,
                outside_cost_per_day=0):
    """Tiffin er masik khoroch ar bahire khawar sathe tulona.

    home_cost_per_day: bashar tiffin e protidin khoroch taka te
    days_per_month: mashe koydin tiffin lage
    outside_cost_per_day: bahire kinle protidin khoroch taka te
        (default 0, dile tulona kore saving ber kore)
    """
    if home_cost_per_day < 0:
        raise ValueError("tiffin er khoroch negative hote parbe na")
    if days_per_month <= 0 or days_per_month > 31:
        raise ValueError("mashe din 1 theke 31 er moddhe hote hobe")
    if outside_cost_per_day < 0:
        raise ValueError("bahirer khoroch negative hote parbe na")

    home_monthly = home_cost_per_day * days_per_month
    outside_monthly = outside_cost_per_day * days_per_month
    return {
        "home_monthly_cost": round(home_monthly, 2),
        "outside_monthly_cost": round(outside_monthly, 2),
        # bahirer dam na dile saving 0 (tulona nai)
        "monthly_saving": round(outside_monthly - home_monthly, 2)
        if outside_cost_per_day > 0 else 0.0,
    }


def run_tests():
    # protidin 60 taka tiffin, mashe 22 din
    # masik khoroch 1320 taka
    r = tiffin_cost(60, 22)
    assert r["home_monthly_cost"] == 1320.0, r
    assert r["outside_monthly_cost"] == 0.0, r
    # bahire protidin 150 taka hole mashe 3300 taka,
    # bashar tiffin e bache 1980 taka
    r = tiffin_cost(60, 22, outside_cost_per_day=150)
    assert r["outside_monthly_cost"] == 3300.0, r
    assert r["monthly_saving"] == 1980.0, r
    # free tiffin hole khoroch 0
    r = tiffin_cost(0, 20, outside_cost_per_day=100)
    assert r["home_monthly_cost"] == 0.0, r
    assert r["monthly_saving"] == 2000.0, r
    # vul input e error
    for bad in [(-60, 22), (60, 0), (60, 32), (60, 22, -150)]:
        try:
            tiffin_cost(*bad)
            raise AssertionError("error asha uchit chilo: %s" % (bad,))
        except ValueError:
            pass
    print("Sob test pass koreche ✅")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Tiffin Cost Calculator")
    parser.add_argument("--test", action="store_true", help="test chalao")
    args = parser.parse_args()
    if args.test:
        run_tests()
    else:
        # Example: protidin 60 taka tiffin, mashe 22 din
        print(tiffin_cost(60, 22))
        # Example: bahire protidin 150 taka er sathe tulona
        print(tiffin_cost(60, 22, outside_cost_per_day=150))
