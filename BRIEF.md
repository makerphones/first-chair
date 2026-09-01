# First Chair — design brief

**Status: LIVE · converted to `BRIEF.md` 2026-09-01.** Paused on driver measurements.

The project's own process (`docs/starting-a-new-product.md` → `docs/new-build-intake.md`) says a
build gets a `BRIEF.md` before `params.py` and `parts/`. **First Chair skipped that step.** The
pre-fork brief was written and argued out, the fork happened, and the conversion was never made —
so for three weeks `params.py` carried a live cross-reference to *"BRIEF.md §4d #3"* pointing at a
file that did not exist. This is that file.

> **The pre-fork argument lives at
> [`makerphones/project/on-ear-brief.md`](../../project/on-ear-brief.md) (638 lines)** and is not
> duplicated here. That document is the reasoning — including the parts it got wrong and amended
> against our own measurements. **This one is the decisions**, plus what has been locked since the
> fork. Where they disagree, this file wins and the divergence is noted.

---

## 1. Use-case & vibe

A **first build**. makerphones is explicitly a learning path, so the flagship should be the first
rung of it, not the last. First Chair replaced Daily Driver in that role on **2026-08-06** — not
because Daily Driver is wrong, but because it is the wrong *first* build: roughly $60–70 of
hardware across eight suppliers, three insert sizes, and a shoulder screw the suppliers themselves
only call "similar to" its ISO standard. That is a fine BOM for the person the manual creates and a
wall for the person the manual is trying to reach.

**Design target, stated as a target rather than an absolute:** printer, filament, drivers, and one
elastic element. Every fastener, insert, bearing and spring-steel part that survives to the final
BOM has to justify itself individually.

**Reference:** Grado, for the architecture — and explicitly *not* for the clamp force (see §4d #2).

## 2. Driver

- **Size / impedance / model:** 40 mm dynamic, ~32 Ω. Kingstate on hand, maker-supplied.
- `driver_od` **39.5 mm** — outermost frame diameter — **[MEASURED]**
- Body depth ≤6 mm — **[MEASURED]**
- **Dome proud (1.5) and excursion (0.5) are the common-40 mm ASSUMPTION** — **[ESTIMATE]**, and
  they gate `baffle_thickness`. Re-measuring them reclaims depth.
- Fs / Qts / Z — **[TBD]**, at bench test.

> **This is the gate on everything else.** The pre-fork brief called measuring the candidate
> drivers on one fixture in one session *"the highest-leverage day in the project,"* and the build
> is paused on exactly that. `design/form/MEASURE-DRIVERS.md` lists what to take and what each
> number decides — including the one that usually bites, **solder tab protrusion**: with 3.5 mm
> behind the driver, the terminals rather than the basket may be what sets the cup split.

## 3. Earpad

- **Model: none. Commodity Grado-pattern — we design and ship no pad.** See §4d #3.
- **Mount:** the pad stretches over the **Ø54.0 baffle-plate rim** and grips the **Ø48.0 body**
  behind it. Retention is **axial** (the lip stops it climbing forward) and only lightly radial —
  it rotates freely on the cup. **Lip depth matters more than rim-diameter precision.**
- Outer Ø **60.0** — **[REF]**, the one number with backing: the concept-mesh read put a
  Grado-pattern pad at Ø60 OD and the maker's note was *"60 mm OD is right."*
- Ear ID **38.0** — **[ESTIMATE — CALIPER PENDING]**. The least-supported number in the build.
  It drives `front_cavity_volume_cc`, so treat that figure as soft too.
- Depth **9.0** — **[ESTIMATE]**. The brief puts Grado FLATS at ~8–10 mm; 9.0 is the middle. The
  concept mesh's 17.6 was bowl thickness, i.e. *a bass decision made by accident*.
- **The pad is deliberately NOT measured before the first print** (maker's call — compliant foam
  reads badly and the fit is forgiving). The pad in the assembly is a **visualisation mockup**, not
  a spec.

> **Divergence from the pre-fork brief, recorded.** §2 there argued that *a printed pad makes bass
> tuning a reprint rather than a purchase*, and called it the design's most demonstrable feature.
> **§4d #3 reversed it**: bass tuning is now a $10 aftermarket purchase, which is better for the
> builder and removes the lever from our parametric model. **Read §2 of the pre-fork brief as
> superseded on this point.** The tonal lever is real and it is still the main one — flats vs bowls
> moves the ~7.0 mm front cavity by several millimetres — it is just not ours.

## 4. Headband / bow

- **Type: bought.** Sprung metal bow, Beyerdynamic DT-family — `917017` (standard clamp) or
  `973361` (PRO, higher clamp) — **[REF]**. DIY route: ~33 mm × ~0.8 mm 1095 blue-tempered spring
  steel, or laser-cut and formed.
- Width 33 mm, relaxed diameter ~5 in — **[REF]**
- **End-tab holes: screwed.** See §4d #1.

**Spring steel is the line-wide decision, and forming our own is ruled out by experiment, not by
analysis.** Live follow-on and it is *sourcing*, not design: standardise on an off-the-shelf bow,
or find a supplier who will make one to spec for every Warren Labs headphone.

## 5. Mechanism

- **Cup pivot:** free rotation, Grado-style — no detent, no hard stop. The old pin-on-cup +
  arc-slot-in-yoke-eye stop was dropped (the pin was a snap-off risk and the slot weakened the
  eye). **The shoulder screw is the only tilt joint.**
- **Degrees of freedom: three** — swivel and tilt at the cup, plus vertical travel.
- **Band ↔ yoke attach:** bolt-on through the bow's own end tabs, M3.
- **Height adjustment: UNDESIGNED, and deliberately open.**

> **This is the largest open item in the build.** The yoke keeps its post; **what receives the
> post does not exist.** Daily Driver's thumbscrew height-lock came across with the fork and was
> **deleted on 2026-08-07** — `parts/slider.py`, `parts/slider_shoe.py`, `parts/headband_clamp.py`
> and 41 `slider_*`/`thumbscrew_*` parameters — because leaving them in `params.py` meant every
> design pass faithfully redrew the thumbscrew *from the file declared authoritative*.
>
> **Whether height adjustment exists at all** is one of the things the form brief now names as
> explicitly free, rather than leaving to silence.
>
> **Known residue, do not trip over it:** `assembly.py`'s worn-pose kinematics still solve for a
> slider, and `build.py` still prints `+ slider` and a `[warn] assembly: thumbscrew skipped`. That
> is *known and deliberately untouched* — a first cleanup attempt cascaded into the worn-pose solve,
> where "fixing" it would have silently chosen one of the open questions above. Reverted and redone
> with a smaller blast radius. **The cascade is a symptom of the fork, not of the cleanup.**

**Consequence of three DoF, not free:** the detent coupon's rail is rectangular, so it cannot rotate
in its sleeve. That pushes **both** rotational axes out to designed joints at the yoke — where Grado
gets one of them free from a round rod — and the yoke becomes the crowded part. If it will not take
both, **the first thing to revisit is the rectangular rail**: a round rod returns swivel to the
slider, at the cost of letting the cup twist under load.

## 6. Fit

- **Clamp target: HD 600 / DT 770 class.** Explicitly *not* Grado — a Grado's light clamp is not
  the goal. See §4d #2 for the watch item.
- **Worn seated-contact depth 5.5 mm** — the cup-front-to-head gap in the worn pose, which sets cup
  spacing. The assembly shows the full 9.0 mm pad, compressing ~3.5 mm into the head.
- **Tilt range:** free (no stop).

## 7. Aesthetic

- **Open-back, full stop.** A closed-back variant arrived with the fork and was **removed
  2026-08-07** — it does not fit at Ø54 (the tuning ports need floor a Ø54 cup does not have), and
  the line has a separate closed-back product.
- **Form: `taper_mid`.** Straight front wall from the lip, tapering to a Ø29 back face. Split at
  12.0, flush joint. 24.0 deep in the form study, 27.6 overall on the part. ~9.1 g of PETG.
- **The parting line sits at the waist deliberately** — a seam at the narrowest point reads as
  intent. A **shadow gap** (rear cup stepping down 0.6–1.2 mm for ~2 mm above the joint) is drawn
  and available: a pure diameter step, so zero overhang either side, and it hides tolerance mismatch
  that a flush joint displays. A chamfer was considered and rejected — on whichever part faces it
  down, it is a first-layer overhang.
- **The baffle is integrated into the front piece.** That registers the driver concentric to the pad
  **by geometry rather than by assembly**, and makes the rear cup — where the acoustics live — the
  part you iterate.

## 8. Constraints

- **Material:** PETG.
- **Hardware: M3 only** — inserts, cap screws, washers. Nothing else. (The pivot shoulder screw
  survives as a *bearing surface*, not a second thread standard.)
- **No printed springs.**
- **License: MIT**, whole repo, code and docs. Commercial use and resale permitted.
- **Real head anthropometry**, not a guess.

## 9. Prior-art studied (look-don't-copy)

- **Grado** — the architecture reference and the pad pattern. **Third-party Grado CAD exists and
  the boundary on using it is stated in the pre-fork brief §5** ("Provenance — the boundary, stated
  before anyone writes CAD"). Read that before opening any of it.
- **Variable Openmod** — captured-hex-nut idea, **considered and rejected** in favour of heat-set
  inserts (see §4d and DESIGN-LOG 2026-08-07).
- **Beyerdynamic DT family** — the bow is a bought part, used as designed.

---

## §4d — Settled by the maker, 2026-08-06

*Kept under its original number because `params.py:35` cites `BRIEF.md §4d #3` directly. Do not
renumber these.*

1. **Screws are allowed at the bow joint.** The fastener-free through-post sandwich is dropped. The
   bow has end-tab holes and is designed to be screwed. This spends a small number of M3s at the
   *one* joint carrying sustained spring load, which is the right place to spend them.
2. **Clamp target: the HD 600 / DT 770 class.** Not Grado.
   > **Watch item, not a challenge to the call.** Both references are circumaural, so their clamp
   > force spreads around the ear onto the skull. The same *force* on a supra-aural concentrates on
   > the ear itself, so the **pressure** is much higher. Expect the first wear test to be the
   > arbiter, and expect pad compliance (#3) to be the mitigation rather than backing the force off.
3. **Grado-pattern pads — commodity, not designed.** Aftermarket manufacturers exist and end users
   can buy Grado pads directly. **We design a rim the foam stretches over and ship no pad at all.**
   > This makes the cup rim OD an **interoperability dimension fixed from outside**, not a free
   > one. It is the single largest constraint in the build and it points inward: the annulus between
   > driver seat and outer wall was already marginal at Ø54 with a 40 mm driver.
4. **Suspension strap: dropped.**
5. **Separate baffle — confirmed**, and for a better reason than print flatness: **manufacturing,
   tweaking and repair.** The baffle is the part a builder iterates on.
6. **Two degrees of freedom at the cup — confirmed**, then **extended to three** the same day
   (swivel + tilt at the cup, plus vertical travel). See §5.
7. **Clamp ring for driver retention** — *"Not ideal for a manufactured model, but for a
   tweaker/DIY it's great."*

> **The standing tie-breaker for this whole build, from #7:** *when serviceability and
> manufacturability conflict, **serviceability wins**, because the user is a tweaker.* It resolves
> #5 and #7 the same way, and it settles future trade-offs without re-litigating them.

---

## Open questions / next measurements

- [ ] **Measure the drivers.** FR + distortion + impedance + Fs on one fixture in one session, plus
      dome proud, excursion and **solder tab protrusion**. Everything below is downstream of this.
      `design/form/MEASURE-DRIVERS.md`.
- [ ] **Rebuild `baffle.py` at Ø54.** `baffle_outer_diameter` is still **77.0** — Daily Driver's
      number, against a **LOCKED Ø54.0** plate. It is the last major inherited absolute, and the
      geometry gate reads **green** anyway, which is the trap: *a gate check written at the old
      scale can pass on geometry nowhere near the part.*
- [ ] **Design the height mechanism, or decide there isn't one.** §5.
- [ ] **Caliper the pad's inner diameter.** `earpad_inner_diameter` 38.0 is the weakest number here
      and it drives the front-cavity figure.
- [ ] **Measure the pad's mounting skirt/groove** (`params.py:325`, still TBD).
- [ ] **Resolve the rear-cup joint.** Quarter-turn bayonet is probably sufficient — retention is the
      lug ramp and detent, not the rotation angle, and three lugs share load three ways. If it wants
      more travel, a **3-start coarse thread** gives ~120° and still lands in one of three *defined*
      positions. That is the real objection to a single-start thread: it stops wherever friction
      says, so anything directional on the rear cup lands at a random angle.
- [ ] **Source a standard bow** — off-the-shelf, or a supplier who will stock one to spec for the
      whole line.
- [ ] **First print. Nothing in this build has been print-verified.**
