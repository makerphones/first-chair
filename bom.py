# SPDX-FileCopyrightText: 2026 Jamey Warren
# SPDX-License-Identifier: MIT

"""
Hardware bill of materials — emitted by build.py to BOM.md.

This is part of the open product, same as the DESIGN-LOG: it's what a forker needs
to actually source the build. Quantities are DERIVED FROM params.py counts × 2
ears, so they track the design automatically (change baffle_screw_count or
pivot_boss_count and the BOM follows).

PART NUMBERS were researched against live supplier catalogs (2026-06-27) and each
is tagged with how confident we are. Per the project's accuracy rule we NEVER
invent a part number, supplier, or price — every catalog number below was read on
a real supplier page. Flags:

  VERIFIED — part # + spec read straight off the cited supplier page (price may
             still drift; confirm at cart). The default for the fasteners.
  REF      — a confirmed reference for a specific bought part (the Beyer bow).
  SPEC     — the SPEC is pinned, but the exact SKU is builder's choice / the
             small-qty source varies (commodity washers, cable) — verify live.
  MAKER    — maker-supplied; the maker already has these (Kingstate driver). No
             SKU pinned by design. Pads are NOT in this class: First Chair
             designs and ships none, and the pad row is a SPEC — a Grado-pattern
             interface, any brand.
  ESTIMATE — a working price/selection pending confirmation.

Source URLs live next to each part so a builder can click through. The ESTIMATE
rows are starting points, not quotes — verify against the live page when you source.
"""

from params import P

EARS = 2


def _pn(part, supplier, url=None):
    """Format a 'Part # — supplier' cell, linking the part number when we have a URL."""
    head = f"[{part}]({url})" if url else part
    return f"{head} — {supplier}"


def bom_rows():
    """Structured BOM rows (component, qty, spec/length, part#·supplier, price, flag).

    Counts come from params (× EARS) where the design fixes them; the part numbers
    are the researched best picks (see the module docstring + the Sourcing notes
    appended below the table for alternates and caveats)."""
    baffle_screws = P.baffle_screw_count * EARS          # M3×8, baffle → frame bosses
    clamp_screws = P.driver_clamp_count * EARS           # M3×6, driver clamp ring → baffle back
    pivot_screws = P.pivot_boss_count * EARS             # M3 shoulder screws (the tilt joint)
    pivot_nylon_washers = 2 * P.pivot_boss_count * EARS  # 2/joint: head-side + boss-side
    pivot_wave_washers = P.pivot_boss_count * EARS       # 1/joint: tilt-hold preload
    m3_inserts = (P.baffle_screw_count + P.driver_clamp_count + P.pivot_boss_count) * EARS
    # DELETED 2026-09-01: knobs, ts_inserts, shoes, rods, m5_inserts. Every one belonged to the
    # thumbscrew height-lock, which parts/ deleted on 2026-08-07 (slider.py, slider_shoe.py,
    # headband_clamp.py and 41 slider_*/thumbscrew_* params). This module was the last place it
    # survived, and `slider_thumbscrew_insert_hole` no longer resolving is WHY BOM.md was empty:
    # write_bom() truncates the file, then bom_rows() raised, so build.py left a 0-byte BOM behind
    # and never said so. Propagating the mechanism deletion is what the 2026-08-07 fastener
    # decision already called for -- "propagate that and the BOM collapses to M3 on its own."

    return [
        # --- Acoustic + soft goods (maker-supplied / builder's choice) -----------
        ("Kingstate 40 mm dynamic driver, ~32 Ω (common-40 mm assumption)", f"{EARS}",
         "Ø39.5 frame / ≤6 mm deep MEASURED; dome proud/excursion = common-40 mm ASSUMPTION until test "
         "drivers measured (drives baffle hub depth)",
         "Kingstate — maker-supplied (measure Fs/Qts/Z + dome/excursion when bench-testing)", "~$8–18", "MAKER"),
        # SUPRA-AURAL pad, not circumaural. This row said "Beyerdynamic DT 770/880/990,
        # OD ~100 / opening ~58 / depth 22–25" — a CIRCUMAURAL pad on an ON-EAR headphone,
        # inherited from Daily Driver at the fork and never reconciled. Same failure as the
        # Ø91 radii and the over-ear form brief. First Chair mounts a commodity GRADO-PATTERN
        # pad: the foam stretches over the Ø54 lip and grips the Ø48 body behind it.
        ("Ear pads — GRADO-pattern, commodity (we design and ship none)", "1 pair",
         f"stretches over the Ø{P.cup_outer_diameter:.0f} lip, grips the Ø{P.cup_body_diameter:.0f} body behind it; "
         "flats ~8–10 mm, bowls thicker — the swap is the main tonal lever",
         "genuine Grado or aftermarket (Geekria / Dekoni / YAXI et al.) — deliberately a wide field",
         "~$10–30", "MAKER"),

        # --- Headband spring -----------------------------------------------------
        ("Metal head bow (spring band)", "1",
         "DT-family sprung bow; 5 in relaxed dia, 33 mm wide",
         _pn("917017 (std) / 973361 (PRO)", "Beyerdynamic NA",
             "https://north-america.beyerdynamic.com/p/metal-head-bow"),
         "~$11", "REF"),

        # --- Headband height: NO PARTS, because there is no mechanism yet --------
        # The adjustment post (ISO 7379 Ø6 f9 × M5 × 50), the 8-32 knurled height-lock knob and
        # the pressure shoe used to be three rows here. All three were the Daily Driver
        # thumbscrew height-lock, deleted from parts/ on 2026-08-07. The yoke keeps its post --
        # the post is part of the yoke -- but the thing that RECEIVES it is undesigned, and
        # whether height adjustment exists at all is one of the questions the form brief
        # deliberately leaves free. There is nothing to buy for it until that is answered.

        # --- Yoke ↔ cup pivot (friction-tilt washer stack) -----------------------
        (f"Pivot shoulder screw — ISO 7379 Ø{P.shoulder_screw_shoulder_diameter:.0f} × M3 × {P.shoulder_screw_shoulder_length:.0f} mm, A2 SS",
         f"{pivot_screws}", "Ø4 smooth shoulder the fork eye rides; M3 into the cup heat-set",
         _pn("49844-SKH-M3-8-A2", "Accu",
             "https://accu-components.com/us/knurled-socket-shoulder-screws/49844-SKH-M3-8-A2"),
         "~$5 ea", "VERIFIED"),
        ("Nylon flat washer, M3 (DIN 125 / ISO 7089) — pivot tilt stack, protects PETG + adds drag",
         f"{pivot_nylon_washers}", "ID 3.2 / OD 7 / 0.5 mm, Nylon 6/6",
         _pn("465682-HPW-3-2-7-0-5-N", "Accu",
             "https://accu-components.com/us/metric-flat-washers/465682-HPW-3-2-7-0-5-N"),
         "~$0.10 ea", "SPEC"),
        ("Wave spring washer, M3 (DIN 137B) — pivot tilt PRELOAD (cup holds its angle, no detent)",
         f"{pivot_wave_washers}", "ID 3.2 / OD 8 / 0.5 mm, free height ~0.8 mm, SS",
         _pn("WW3BSS", "BelMetric",
             "https://belmetric.com/wave-washer-stainless-form-b-crinkled-din-137b/"),
         "~$0.09 ea", "VERIFIED"),

        # --- Baffle / driver-clamp screws ----------------------------------------
        ("M3 socket-head cap screw, 8 mm (DIN 912), 18-8/A2 SS — baffle → frame bosses",
         f"{baffle_screws}", "M3 × 8 mm",
         _pn("2170021", "FMW Fasteners",
             "https://www.fmwfasteners.com/products/m3-0-50-x-8-socket-cap-screw-din-912-18-8-a2-stainless-steel"),
         "$0.13 ea", "VERIFIED"),
        ("M3 socket-head cap screw, 6 mm (DIN 912), 18-8/A2 SS — driver clamp ring → baffle",
         f"{clamp_screws}", "M3 × 6 mm",
         _pn("2170020", "FMW Fasteners",
             "https://www.fmwfasteners.com/products/m3-0-50-x-6-socket-cap-screw-din-912-18-8-a2-stainless-steel"),
         "$0.13 ea", "VERIFIED"),

        # --- Heat-set inserts (brass, for FDM) -----------------------------------
        (f"M3 brass heat-set insert (install bore ⌀{P.m3_insert_hole_diameter:.1f}) — baffle/clamp/pivot bosses",
         f"{m3_inserts}", "M3×0.5, OD ~4.6, L 5.7 mm",
         _pn("RX-M3x5.7 (GE-M3x57-001)", "Ruthex / 3DJake",
             "https://www.3djake.com/ruthex/threaded-insert-m3-100-pieces"),
         "~$8.5 / 100", "VERIFIED"),
        # M5 and 8-32 inserts deleted 2026-09-01 with the mechanism they served. M3 is now the
        # only thread standard in this build, which is the whole point of the 2026-08-07 target:
        # one insert size, one bore, one driver bit.

        # --- Cable + consumables -------------------------------------------------
        ("Cable + 3.5 mm TRS plug (builder's choice)", "1",
         "any cable terminated in a 3.5 mm (1⁄8″) TRS plug, ~1.2–1.8 m",
         _pn("240-1032", "Parts Express",
             "https://www.parts-express.com/3.5mm-Stereo-Male-to-Male-Audio-Cable-Dual-Shielded-with-Gold-Plated-Connectors-6-ft.-240-1032"),
         "~$2", "SPEC"),
        (f"Front-seal foam gasket — driver↔baffle ({int(P.front_gasket_squeeze*100)}% squeeze)",
         f"{EARS}",
         f"~{P.front_gasket_thickness} mm foam ring, ~{P.front_gasket_width} mm wide (clamp compresses to {P.front_gasket_compressed} mm)",
         "foam tape — builder-cut", "~$1", "ESTIMATE"),
        (f"Rear damping felt disc (⌀{int(P.damping_felt_diameter)} × {int(P.damping_felt_thickness)} mm)",
         f"{EARS}",
         "acoustic felt / open-cell — drops into the cup's damping ring over the grille",
         "Parts Express / craft felt", "$3–5", "ESTIMATE"),
        (f"Front acoustic paper / mesh — {P.baffle_vent_strip_count} arc STRIPS per ear (~{P.baffle_paper_thickness} mm)",
         f"{P.baffle_vent_strip_count * 2} strips ({P.baffle_vent_strip_count}/ear)",
         "cut as straight-ish strips (low waste); each glues into a baffle FRONT 'hot-dog' depression "
         "over its vent holes — the paper sets back→front resistance. GRADE (weight / mesh count) "
         "measurement-gated to the driver",
         "acoustic paper (speaker-cone paper) / metal mesh", "~$1", "ESTIMATE"),
        ("Printed parts (per side: cup front + rear cup, baffle, yoke, driver clamp, grille dot)", "1 set",
         "PETG recommended", "own printer or print service", "$3–25", "ESTIMATE"),
    ]


# Sourcing notes — alternates, caveats, and the DIY routes that don't fit the table.
SOURCING_NOTES = [
    "**Metal head bow** — `917017` is the lower-clamp bow (DT 770/880/990 + Edition, T1/T5p/T70/T90); "
    "`973361` is the *PRO* bow (higher clamp; DT 770/880/990 PRO, DT 1770/1990, Custom One). "
    "DIY route: a ~33 mm × ~0.8 mm 1095 blue-tempered spring-steel strip (OnlineMetals PID 26230, "
    "0.032″) or a laser-cut + formed arc (SendCutSend).",
    "**Pivot shoulder screw** — Accu `49844-SKH-M3-8-A2` (knurled head) or plain-head `10379-SSH-M3-8-A2`; "
    "Accu's site blocks price scraping, so for a read-verified US price use Mädler `619804008` ($5.41 ea). "
    "Note: Ø4-M3 is below the official ISO 7379 size sheet, so all suppliers brand it \"similar to.\"",
    "**One thread standard: M3.** Inserts, cap screws, washers — nothing else, decided 2026-08-07. "
    "The build used to carry five (M3, M5, 8-32, and Ø4 and Ø6 shoulder screws) across three insert sizes "
    "and three install bores, and almost every one of the extras belonged to a single un-propagated "
    "decision: the thumbscrew height-lock. Deleting that mechanism collapsed the fastener BOM on its own. "
    "The only survivor above M3 is the pivot shoulder screw, which is a bearing surface rather than a "
    "thread standard.",
    "**M3 heat-set** — Ruthex actual OD is 4.6 mm; params keep the McMaster 4.70 as the *conservative* "
    "wall-check reference (larger OD → stricter gate). CNC Kitchen `M3×5.7` is an equivalent US second source.",
    "**Nylon + wave washers** — small-quantity SKUs vary; Accu (no MOQ) and BelMetric (US, Amazon 200-pc "
    "ASIN B08FXFQZT8 for the wave washer) are the practical hobbyist buys. Aspen Fasteners has read-verified "
    "prices but only in bulk boxes.",
    "**The driver is maker-supplied** — the Kingstate 40 mm driver specs get measured at bench-test.",
    "**The pads are not ours, deliberately.** First Chair builds a rim to the GRADO pattern and the builder "
    "buys whatever pad they like — genuine Grado, or Geekria / Dekoni / YAXI and others. This is an "
    "INTEROPERABILITY dimension, not a design one: the Ø54 baffle plate overhangs the Ø48 body, so the foam "
    "stretches over the lip and grips the body behind it, and the same pads fit cups across a Ø54-56.7 family. "
    "Swapping FLATS for BOWLS is the builder's main tonal lever, and on this build it is a purchase rather "
    "than a reprint. (This note used to name Beyerdynamic DT 770/880/990 as the default: a CIRCUMAURAL pad "
    "on an ON-EAR headphone, inherited from Daily Driver at the fork and corrected 2026-09-01.)",
]


def _markdown(rows):
    lines = [
        "# First Chair — hardware bill of materials",
        "",
        "**Generated by `build.py` — do not hand-edit; change `bom.py` / `params.py`.**",
        "",
        "Quantities are per complete headphone (2 ears) and are derived from the",
        f"design (`baffle_screw_count={P.baffle_screw_count}`, "
        f"`pivot_boss_count={P.pivot_boss_count}`, × {EARS} ears). Part numbers were",
        "read off live supplier pages (2026-06-27); prices drift, so confirm at cart.",
        "Flags: **VERIFIED** part#/spec read on the cited page · **REF** confirmed",
        "bought-part reference · **SPEC** spec pinned, SKU is builder's choice ·",
        "**MAKER** maker-supplied · **ESTIMATE** pending confirmation.",
        "",
        "| Component | Qty | Spec / length | Part # — supplier | Price | Flag |",
        "|---|---|---|---|---|---|",
    ]
    for item, qty, spec, partno, price, flag in rows:
        lines.append(f"| {item} | {qty} | {spec} | {partno} | {price} | {flag} |")
    lines += [
        "",
        "## Sourcing notes",
        "",
    ]
    lines += [f"- {n}" for n in SOURCING_NOTES]
    lines += [
        "",
        "Own-printer builds land near the low end (filament only); print-service",
        "sourcing near the high end. The driver is maker-supplied (Kingstate 40 mm,",
        "params MEASURED) — its price is the widest estimate.",
        "",
    ]
    return "\n".join(lines)


def write_bom(path="BOM.md"):
    with open(path, "w") as f:
        f.write(_markdown(bom_rows()))
    return path


if __name__ == "__main__":
    print("wrote", write_bom())
