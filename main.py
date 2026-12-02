import os

# Cinnamon-caramel midnight toast: 1 slice + 3 pantry staples (butter, sugar,
# cinnamon). Fried butter-side down so the sugar crackles into caramel in 90s.
RECIPE = "Butter one slice thickly, dust it with 1 tsp sugar mixed with half a tsp cinnamon, then fry it butter-side down for 90 seconds until the sugar crackles into caramel. Eat it standing over the sink at 2 a.m. — the caramel snaps, the middle stays soft, and the whole kitchen smells like a bakery that never closed."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
