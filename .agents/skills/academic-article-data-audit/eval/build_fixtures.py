#!/usr/bin/env python3
"""build_fixtures.py — regenerates the eval's xlsx fixture.

openpyxl is required here, but it is also the skill's own declared Tier 1
dependency, so this introduces nothing new. The generated workbook is
committed, so `run_eval.py` never needs to rebuild it unless it is lost.

Cells (sheet 'Descritivas'):
  B14 = 0.4187   (gold G1 raw; weak W4/W6 raw)
  B15 = 0.5123   (weak W3's VALUE-MISMATCH bait — its ledger Raw says 0.4187)
  C3  = 87       (gold G4 raw — the n)
  E2  = 0.62     (weak W9's UNIT-MISMATCH bait — proportion printed as %)

Sheet 'Loops' (count entries over a range, gold G5 and weak W10):
  A2:A9 loop IDs R1-R3, B1-B5; D2:D9 = 3 x REINFORCING, 5 x BALANCING
"""
from pathlib import Path

import openpyxl

HERE = Path(__file__).parent
OUT = HERE / "repo" / "30 - Dados" / "Processados" / "survey_clean.xlsx"


def main():
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Descritivas"
    ws["A14"] = "share_bottleneck_networks"
    ws["B14"] = 0.4187
    ws["A15"] = "share_multirole_networks"
    ws["B15"] = 0.5123
    ws["B3"] = "valid_n"
    ws["C3"] = 87
    ws["D2"] = "response_rate"
    ws["E2"] = 0.62
    wb.create_sheet("Bruto-espelho")
    loops = wb.create_sheet("Loops")
    loops["A1"], loops["D1"] = "Loop_ID", "Type"
    for n, (lid, kind) in enumerate([("R1", "REINFORCING"), ("R2", "REINFORCING"), ("R3", "REINFORCING"),
                                     ("B1", "BALANCING"), ("B2", "BALANCING"), ("B3", "BALANCING"),
                                     ("B4", "BALANCING"), ("B5", "BALANCING")], start=2):
        loops["A%d" % n], loops["D%d" % n] = lid, kind
    OUT.parent.mkdir(parents=True, exist_ok=True)
    wb.save(OUT)
    print("written:", OUT)


if __name__ == "__main__":
    main()
