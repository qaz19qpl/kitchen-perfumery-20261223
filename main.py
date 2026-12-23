import os

ENTRY = """Creamy Dry Sandalwood, inspired by Santal 33 (not the original)
10.00g spray, 18% concentrate; weigh to 0.01g.

Top: cardamom oil 0.08g; violet leaf absolute 0.02g.
Heart: alpha-ionone (iris/violet) 0.18g; cypriol oil (papyrus-like) 0.10g.
Base: sandalwood oil 0.55g; Polysantol 0.30g; Virginia cedarwood 0.22g;
leather accord (Suederal type) 0.08g; Ambroxan 0.12g;
ethylene brassylate musk 0.15g.
Concentrate 1.80g + perfumer's alcohol (190 proof) 8.20g.

Method: weigh base, heart, then top into a clean amber vial. Add alcohol;
shake until Ambroxan/musk dissolve (warm-water bath if needed, no direct
heat). Macerate dark/cool 21 days, shaking daily in week 1; filter only if
cloudy, then bottle, label and date.

Safety: verify each supplier's IFRA Category 4 limit at these finished
percentages; lower anything over its limit. Patch test: one spray inside
the elbow, wait 48h; do not use if red, itchy or burning. Flammable; keep
from eyes, broken skin, children and flame. Do not ingest.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
