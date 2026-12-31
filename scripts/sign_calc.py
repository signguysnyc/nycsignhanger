#!/usr/bin/env python3
"""NYC sign arithmetic. Reference only: confirm against the current code.

  sign_calc.py zoning  --district C2 --frontage 30 --lit
  sign_calc.py hang    --area 60 --weight 40 [--projection 12] [--roof|--marquee|--digital|--projecting]
  sign_calc.py plastic --type wall --area 250
  sign_calc.py counterweight --load 1000 --overhang 2 --backspan 16 [--unit 50]
  sign_calc.py sling   --weight 2000 --legs 2 --angle 60
"""
import argparse
import math
import re

C5_LOW = {"C5-1", "C5-2", "C5-3", "C5-5"}


def base_district(d):
    d = d.strip().upper()
    if not re.fullmatch(r"(C[1-8]|M[1-3])(-\d+[A-Z]*)?", d):
        raise ValueError(f"{d}: not covered (only C1-C8 and M1-M3). Check zr.planning.nyc.gov")
    return d


def zoning(district, frontage, lit, residences=False, indirect=False):
    """Return (total_cap or None, per_sign_cap or None, note). None means no limit."""
    d = base_district(district)
    b = d.split("-")[0]
    if frontage <= 0:
        raise ValueError("frontage must be above zero")
    if d in ("C6-5", "C6-7"):
        return None, None, "No area limit; other rules still apply"
    if b in ("C5", "C6") and "-" not in d:
        raise ValueError(f"{b}: give the full district, such as {b}-2; limits differ inside {b}")
    if b in ("C1", "C2"):
        return min(3 * frontage, 50 if lit else 150), None, "ZR 32-642, 32-643"
    if b == "C3" or d in C5_LOW:
        if lit:
            raise ValueError(f"{d}: ZR 32-643 to 32-645 list no illuminated allowance. Treat as not permitted "
                             "unless DOB or a special district rule says otherwise")
        return (50 if b == "C3" else min(3 * frontage, 200)), None, "ZR 32-642"
    if b in ("C4", "C5", "C6", "C7"):
        return min(5 * frontage, 500), None, "ZR 32-642, 32-644"
    if b == "C8":
        return (5 if lit else 6) * frontage, 500 if lit else 750, "ZR 32-642, 32-645"
    if indirect:
        return 5 * frontage, 500 if residences else 750, "ZR 42-63"
    return (5 if lit else 6) * frontage, 500 if lit else (750 if residences else 1200), "ZR 42-63"


def hang(area, weight, projection=0, special=False):
    if min(area, weight) <= 0 or projection < 0:
        raise ValueError("area and weight must be above zero")
    if area <= 75 and weight <= 25:
        lic = "No sign hanger license needed (75 sq ft and 25 lb or less)"
    elif area <= 150 and weight <= 1200:
        lic = "Special or Master Sign Hanger"
    else:
        lic = "Master Sign Hanger only"
    ok = area <= 150 and weight <= 300 and projection <= 18 and not special
    filing = ("Licensed sign hanger may file IF wall-mounted accessory sign, entirely below the "
              "second-story ceiling, and anchored per 1 RCNY 105-04") if ok else \
        "Registered design professional (engineer or architect) must file"
    return lic, filing


def plastic(kind, area, inside=False):
    """Approved plastic allowed on the display surface, sq ft. inside = lit from inside: BC H107.1.2, any construction.
    Otherwise BC H107.1.3, for a sign that must be noncombustible."""
    if area <= 0:
        raise ValueError("area must be above zero")
    if inside:
        return min(area, 200)
    rate, cap = (0.5, 1050) if kind in ("wall", "ground") else (0.25, 575)
    return area if area <= 150 else min(150 + rate * (area - 150), cap)


def counterweight(load, overhang, backspan):
    if min(load, overhang, backspan) <= 0:
        raise ValueError("all values must be above zero")
    return 4 * load * overhang / backspan


def sling(weight, legs, angle):
    if weight <= 0 or legs < 1 or not 0 < angle <= 90:
        raise ValueError("weight above zero, at least 1 leg, angle above 0 and up to 90 degrees")
    return weight / legs / math.sin(math.radians(angle))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("zoning")
    a.add_argument("--district", required=True)
    a.add_argument("--frontage", type=float, required=True)
    a.add_argument("--lit", action="store_true")
    a.add_argument("--indirect", action="store_true", help="indirectly lit; only changes M districts")
    a.add_argument("--residences", action="store_true", help="M district that allows residences")
    a = s.add_parser("hang")
    a.add_argument("--area", type=float, required=True)
    a.add_argument("--weight", type=float, required=True)
    a.add_argument("--projection", type=float, default=0, help="inches from building face")
    for f in ("roof", "marquee", "digital", "projecting"):
        a.add_argument("--" + f, action="store_true")
    a = s.add_parser("plastic")
    a.add_argument("--type", required=True, choices=["wall", "ground", "roof", "projecting", "marquee"])
    a.add_argument("--area", type=float, required=True)
    a.add_argument("--internally-lit", action="store_true", help="lit from inside, such as a lightbox")
    a = s.add_parser("counterweight")
    for f in ("load", "overhang", "backspan"):
        a.add_argument("--" + f, type=float, required=True)
    a.add_argument("--unit", type=float, help="weight of one counterweight, lb")
    a = s.add_parser("sling")
    a.add_argument("--weight", type=float, required=True)
    a.add_argument("--legs", type=int, required=True)
    a.add_argument("--angle", type=float, required=True, help="degrees from horizontal")
    v = p.parse_args()
    try:
        if v.cmd == "zoning":
            total, each, note = zoning(v.district, v.frontage, v.lit or v.indirect, v.residences, v.indirect)
            print("Total sign area:", "no limit" if total is None else f"{total:g} sq ft")
            if each:
                print(f"Largest single sign: {each:g} sq ft")
            print("Basis:", note, "| interior or through lot; on a corner lot caps apply per frontage")
        elif v.cmd == "hang":
            lic, filing = hang(v.area, v.weight, v.projection,
                               v.roof or v.marquee or v.digital or v.projecting)
            print("Hang:", lic)
            print("File (if a permit is needed):", filing)
        elif v.cmd == "plastic":
            print(f"Approved plastic: {plastic(v.type, v.area, v.internally_lit):g} sq ft")
            print("Basis:", "BC H107.1.2, lit from inside" if v.internally_lit else
                  "BC H107.1.3, only for a sign that is not lit from inside and must be noncombustible. "
                  "Lit from inside: add --internally-lit. Combustible sign: look up H107.1.3.2 and H107.1.3.4")
        elif v.cmd == "counterweight":
            if v.unit is not None and v.unit <= 0:
                raise ValueError("unit must be above zero")
            c = counterweight(v.load, v.overhang, v.backspan)
            print(f"Counterweight: {c:.0f} lb" + (f" = {math.ceil(c / v.unit)} pieces" if v.unit else ""))
            print("STUDY USE ONLY: a qualified person must plan real lifts")
        else:
            print(f"Tension per leg: {sling(v.weight, v.legs, v.angle):.0f} lb")
            print("STUDY USE ONLY: a qualified person must plan real lifts")
    except ValueError as e:
        p.exit(2, f"Cannot answer: {e}\n")


if __name__ == "__main__":
    main()
