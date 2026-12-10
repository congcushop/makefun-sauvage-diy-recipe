#!/usr/bin/env python3
"""Entry for make.fun bounty: Sauvage at Home: One DIY Recipe"""
import os

TEXT = "Sauvage-inspired EDP — 100 ml at 12% fragrance load.\nAroma oils (12.0 ml total): Calabrian bergamot 3.2 ml; lavender 2.4 ml; Sichuan pepper CO2 0.8 ml; star anise 0.5 ml; ambroxan 10% dilution 4.0 ml (0.4 g ambroxan); vanilla absolute 1.1 ml. Carrier: 88 ml perfumer's alcohol (190 proof).\nMix in order: base first (ambroxan dilution, vanilla), then heart (lavender, Sichuan pepper, star anise), then top (bergamot); stir, add the alcohol, shake 2 minutes.\nMacerate 4 weeks in a cool dark cupboard, shaking once a week; chill-filter through a coffee filter, rest 48 hours, decant into an amber glass spray bottle.\nSafety: patch-test on the inner forearm and wait 24 hours; bergamot is phototoxic, so never apply before sun exposure; alcohol is flammable — no open flame, work ventilated; keep from children and pets; never exceed the pepper and anise amounts (skin irritants); store cool and dark, discard if the scent turns sour; never ingest."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
