import argparse

LENGTH_TO_M = {
    "mm": 1e-3, "cm": 0.01, "m": 1.0, "km": 1000.0,
    "in": 0.0254, "ft": 0.3048, "yd": 0.9144, "mi": 1609.344
}
MASS_TO_KG = {
    "mg": 1e-6, "g": 1e-3, "kg": 1.0, "lb": 0.45359237, "oz": 0.028349523125
}
TIME_TO_S = {
    "ms": 1e-3, "s": 1.0, "min": 60.0, "h": 3600.0, "d": 86400.0
}
TEMP = {"c", "f", "k"}

def is_length(u): return u in LENGTH_TO_M
def is_mass(u):   return u in MASS_TO_KG
def is_time(u):   return u in TIME_TO_S

def convert_temp(v, f, t):
    f, t = f.lower(), t.lower()
    # go via Celsius
    if f == "c": c = v
    elif f == "f": c = (v - 32.0) * 5.0/9.0
    elif f == "k": c = v - 273.15
    else: raise ValueError("unknown temperature unit")
    if t == "c": return c
    if t == "f": return c * 9.0/5.0 + 32.0
    if t == "k": return c + 273.15
    raise ValueError("unknown temperature unit")

def convert(value, from_u, to_u):
    f = from_u.lower(); t = to_u.lower()
    if f in TEMP and t in TEMP:
        return convert_temp(value, f, t)
    if is_length(f) and is_length(t):
        return value * LENGTH_TO_M[f] / LENGTH_TO_M[t]
    if is_mass(f) and is_mass(t):
        return value * MASS_TO_KG[f] / MASS_TO_KG[t]
    if is_time(f) and is_time(t):
        return value * TIME_TO_S[f] / TIME_TO_S[t]
    raise ValueError("incompatible or unknown units")

def list_supported():
    return {
        "length": sorted(LENGTH_TO_M.keys()),
        "mass":   sorted(MASS_TO_KG.keys()),
        "time":   sorted(TIME_TO_S.keys()),
        "temp":   ["C","F","K"]
    }

def main():
    p = argparse.ArgumentParser(
        description="Unit converter (non-web CLI). Examples: '10 km mi', '32 F C', '5 kg lb'"
    )
    p.add_argument("value", type=float, help="numeric value")
    p.add_argument("from_unit", help="source unit (e.g., km, C, kg)")
    p.add_argument("to_unit", help="target unit (e.g., mi, F, lb)")
    p.add_argument("-p", "--precision", type=int, default=4, help="decimal places (default 4)")
    p.add_argument("--list", action="store_true", help="show supported units and exit")
    args = p.parse_args()

    if args.list:
        sup = list_supported()
        print("Supported units:")
        for k, v in sup.items(): print(f"  {k}: {', '.join(v)}")
        return

    try:
        out = convert(args.value, args.from_unit, args.to_unit)
    except ValueError as e:
        print(f"Error: {e}")
        print("Tip: run with --list to see supported units.")
        return

    v = f"{out:.{args.precision}f}"
    print(f"{args.value} {args.from_unit} = {v} {args.to_unit}")

if __name__ == "__main__":
    main()

