# First Chair

An open-source **on-ear (supra-aural) open-back headphone** you can build yourself,
modify, and make your own. Parametric CAD — change a driver, a pad, or a head size
and the model follows. A project of [makerphones](https://makerphones.com) /
Warren Labs.

> **🧊 Spin it in 3D** — inspect the assembly in your browser before you build:
> **[live 3D preview →](https://makerphones.github.io/first-chair/)**

**The cup sits ON the ear, not around it.** That is the whole design, and everything
else follows from it — see *Why on-ear* below. If you are looking for the over-ear
build, that is [Daily Driver](https://github.com/makerphones/daily-driver), which
First Chair was forked from on 2026-08-06.

## Status — read this before you print anything

**Nothing has been print-verified.** All 13 parts build, the geometry gate passes
0 hard / 0 soft, and the assembly exports — but no one has held one.

| | |
|---|---|
| Parts build | **13 / 13** |
| Geometry gate | **PASS** — 0 hard, 0 soft |
| Print-verified | **no** |
| Currently | **paused on driver measurements** |

**Two open things, stated plainly rather than buried:**

1. **The baffle is still on Daily Driver's numbers.** `baffle_outer_diameter` is
   **77.0 mm** against a **locked Ø54.0** cup plate. It is the last major part not
   rebuilt at the new scale, and it is the reason the gate passing is not the same
   as the design being right — *a gate check written at the old scale can read green
   on geometry nowhere near the part.* This is the standing hazard of the fork:
   only eight parameter values changed at it, so **any hardcoded radius you meet is
   suspect until it has been rebuilt at 54.**
2. **There is no height-adjustment mechanism.** The yoke keeps its post; the thing
   that *receives* the post is undesigned. Daily Driver's thumbscrew height-lock was
   deleted on 2026-08-07 rather than inherited — along with 41 parameters and three
   part files — because a design pass kept faithfully redrawing it from parameters
   that were still in the file. **Whether height adjustment exists at all is
   deliberately an open question**, not an unfinished part.

Follow along — and fork freely. The reasoning behind every decision is in
[`docs/DESIGN-LOG.md`](docs/DESIGN-LOG.md); for an open design, the log *is* part
of the product.

## Why on-ear

**On a supra-aural, front-cavity volume and leak geometry dominate the bass.** The
pad is most of that cavity — the section drawing puts the front cavity at about
**7.0 mm**, and swapping pad flats for bowls moves it by several millimetres. So
**the pad swap is the tuning lever**, not something the design works around.

Honest sonic target: a bright, open, detailed open-back with strong mids and treble
and modest bass. That is the nature of a 40 mm driver in an open baffle on the ear,
and the design leans into it rather than chasing bass the hardware cannot make.

## The cup

```
front face / baffle plate   Ø 54.0   ← LOCKED
  step in 3.0 per side
cup body                    Ø 48.0   ← LOCKED
```

**The "lip" is not a feature on the cup — it is the baffle plate overhanging the
body.** That one reading explains the whole profile and gives pad retention for
free: the foam stretches over the Ø54 rim and grips the Ø48 body behind it.
Retention is axial (the lip stops the pad climbing forward) and only lightly radial,
which is why lip *depth* matters more than rim-diameter precision. The interface is
forgiving — the same pads fit cups across a Ø54–56.7 family.

**Form:** straight front wall from the lip, tapering to a Ø29 back face, split at
12.0 mm, flush joint. 27.6 mm overall depth. The parting line sits at the waist
deliberately: a seam at the narrowest point reads as intent. The baffle is
integrated into the front piece, which **registers the driver concentric to the pad
by geometry rather than by assembly**, and makes the rear cup — where the acoustics
live — the part you iterate.

**It is open-back, full stop.** A closed-back variant came across with the fork and
was deleted on 2026-08-07: it does not fit at 54 mm (the tuning ports need a floor
that a Ø54 cup does not have), and the line has a separate closed-back product.

## How it's made

The parts are defined in code with [CadQuery](https://cadquery.readthedocs.io)
(Python). That means the whole design is plain text you can read, diff, and
modify — and it exports both **STL** (ready to print) and **STEP** (to edit in
other CAD).

### Build the parts

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python build.py                 # all parts → output/
python build.py baffle          # just one
```

STLs and STEPs land in `output/`. `python gate.py` runs the geometry checks.

For the live VS Code [OCP CAD Viewer](https://github.com/bernhard-42/vscode-ocp-cad-viewer)
(`python show.py`), also install the viewer-only deps and point VS Code's Python
interpreter at this `.venv`:

```bash
pip install -r requirements-dev.txt
```

### Modify it

Open `params.py` — every dimension lives there with a comment, and each one is
labelled **LOCKED**, **SET**, **MEASURED** or **ESTIMATE** so you can tell a decision
from a placeholder. Common changes:

- **Different driver?** Measure it with calipers and update `driver_od`. The
  aperture, recess and guard all derive from it, so a different driver size is a
  regenerate rather than a redesign.
- **Different pad?** Adjust `cup_outer_diameter` to the diameter your pad stretches
  over. This is an *interoperability* dimension — see the BOM note on pads.
- **Bigger/smaller head?** Adjust the bow and yoke parameters.

The full functional spec is in [`docs/design-spec.md`](docs/design-spec.md); the
design brief is [`BRIEF.md`](BRIEF.md).

## Bill of materials

**[`BOM.md`](BOM.md) is generated from `bom.py` — read that, not this section.** It
carries real part numbers read off live supplier pages, with a confidence flag on
every row. The summary:

| Component | Source | Est. cost |
|---|---|---|
| 2× 40 mm dynamic driver, ~32 Ω | Parts Express / Madisound / maker-supplied | $8–18 |
| 1 pair **Grado-pattern** pads — any brand | Grado, Geekria, Dekoni, YAXI… | $10–30 |
| 1× sprung metal head bow (Beyerdynamic DT-family, or DIY spring steel) | Beyerdynamic NA / SendCutSend | ~$11 |
| M3 heat-set inserts, cap screws, washers | hardware / online | ~$3 |
| Pivot shoulder screws (ISO 7379 Ø4 × M3) | Accu / Mädler | ~$5 ea |
| Foam gasket + damping felt + acoustic paper | Parts Express / hardware | $4–7 |
| Cable + 3.5 mm TRS plug | online | $2–15 |
| Printed parts | own printer or print service | $3–25 |

**One thread standard: M3.** Inserts, cap screws, washers, nothing else. The build
used to carry five standards across three insert sizes; almost all of the extras
belonged to the deleted height-lock mechanism, and removing it collapsed the
fastener list on its own.

**The pads are not ours, deliberately.** First Chair builds a rim to the Grado
pattern and you buy whatever pad you like. Swapping flats for bowls is your main
tonal lever — and on this build that is a purchase, not a reprint.

No printer? FDM print services (JLCPCB, Xometry) will print the set cheaply.

## License

**This project is open source under the [MIT License](LICENSE).** You are free
to use, modify, build, and **sell** the First Chair — commercially or
otherwise. No "personal use only" restriction, no fee. One license over the
whole repo, code and docs alike; full text in [`LICENSE`](LICENSE).

**Attribution requested:** when you share or build on it, credit *makerphones by
Warren Labs (makerphones.com)*.

The **makerphones** and **Warren Labs** names and brands are *not* covered by
the license and are protected separately by trademark — it covers the design
and code, not the names.

## Contributing

This is a learning-in-public project. Builds, measurements, and fixes are
welcome — open an issue with what you tried and what happened. A print-verified
report on any part would be the single most useful thing anyone could send.
