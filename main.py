import os

ENTRY = """Mahogany Teakwood Kitchen Jar — an original inspired-by blend from the public notes
Makes one 200g candle in a 70mm jar. Warm the jar and stick a centred ECO-14 cotton wick to its base. Melt 184g soy-coconut wax in a water bath to 75°C. Cool to 65°C, then add 16g candle fragrance oil (8% load): rich mahogany 7g, black teakwood 5g, dark oak 3g, frosted lavender 1g. Stir gently for 2 minutes so the oils bind without whipping in air. At 57°C, reserve 15g and pour the rest slowly down the jar wall. After 30 minutes, rewarm the reserve to 57°C and top up any sinkhole around the wick. Cool undisturbed for 24 hours, then lid and cure 10 days. The three woods form the deep base; the single gram of frosted lavender lifts the top without turning soapy. On the first burn, let the melt pool reach the jar edge. Safety: trim the wick to 5mm before each burn, burn for at most 4 hours, never leave it unattended, and stop when 1cm of wax remains.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
