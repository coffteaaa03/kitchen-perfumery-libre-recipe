import os

ENTRY = "Libre-inspired travel mini, one 15.0g bottle at 20% oils, for my daughter Lila's recital night. Top: mandarin 0.3g, blackcurrant 0.2g, petitgrain 0.2g, lavender 0.3g. Heart: lavender 0.4g, orange blossom 0.4g, jasmine 0.3g. Base: vanilla 0.2g, musk accord 0.3g, cedarwood 0.2g, ambergris accord 0.2g. Carrier: perfumer's alcohol 12.0g. Weigh everything into the mini spray bottle, alcohol last, shake 30 seconds. Macerate 5 days in a drawer, shaking daily; rush it and raw alcohol, not flowers, is what Lila wears on stage. Patch-test 1 spray inside the elbow 24 hours ahead; any itch or redness means do not wear it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
