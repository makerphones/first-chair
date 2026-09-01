# First Chair — Design Log

For an open design, the log *is* part of the product. Every decision, every
measurement, every iteration goes here so anyone can follow the reasoning, not
just the result. Newest entries at the top.

This log starts at the fork. Daily Driver's log stayed with Daily Driver — it is
that product's history, not this one's.

---

## 2026-09-01 — The docs described a different product, and BOM.md was empty for a reason

No geometry changed today. A documentation pass, prompted from outside the repo, plus one real
bug found underneath it.

### `BOM.md` was empty because `bom.py` was broken, silently

The file had been 0 bytes since the fork and it looked like an omission. It wasn't.

`write_bom()` does `with open(path, "w") as f: f.write(_markdown(bom_rows()))`. **The open
truncates first, then `bom_rows()` raised** — `AttributeError: 'Params' object has no attribute
'slider_thumbscrew_insert_hole'`. So every `build.py` run since 2026-08-07 wiped BOM.md, hit the
exception, and carried on. `build.py` isolates part failures by design and this rode that
isolation.

The missing parameter is one of the 41 deleted with the thumbscrew height-lock on 2026-08-07.
**`bom.py` was the last place the dead mechanism survived** — five rows and three sourcing notes:
the ISO 7379 Ø6×M5 adjustment post, the 8-32 knurled knob, the pressure shoe, and the M5 and 8-32
heat-set inserts. All deleted. That is the propagation the fastener decision already called for
that day — *"propagate that and the BOM collapses to M3 on its own"* — and it does: **M3 is now
the only thread standard in the build**, with the pivot shoulder screw surviving as a bearing
surface rather than a second standard.

BOM.md now regenerates at 7.2 kB. `build.py` 13/13, `gate.py` PASS 0 HARD / 0 SOFT.

**Worth generalising: a generated file that is empty is not the same as a generated file that is
missing.** The first one is a crash that has already been swallowed. Nothing checks that BOM.md is
non-empty after a build, and the same shape would hide behind `docs/PARTS.md` and
`docs/ACOUSTICS.md` equally well.

### The pad row was already right; the notes around it were not

`bom.py`'s pad **row** had been corrected to Grado-pattern commodity. Its module docstring still
listed "Beyer pads" as maker-supplied, and a sourcing note still called Beyerdynamic DT 770/880/990
**the default** — a circumaural pad on an on-ear headphone, the exact contradiction flagged on
2026-08-06 when the site and the BOM were found to disagree. **The site was right; the BOM is now
right too.** The pad is a SPEC, not a MAKER item: we design the rim, the builder buys the pad.

### `README.md` described Daily Driver

It was a near-verbatim copy of the fork parent's, and it had been for a month. It called First
Chair a *"40 mm open-back headphone"* with no mention of on-ear, listed **Dekoni Universal 100 mm
Beyer-type pads** in its BOM table, and said the **headband parts (yoke, slider) are stubs** —
which was already wrong in Daily Driver and is now wrong in a different way here, since `slider.py`
does not exist at all.

Rewritten against the source. It now leads with supra-aural, states the Ø54/Ø48 lip reading, and
carries a status block that says what the honest position is: **13/13 parts build, the gate passes,
and nothing has been print-verified.** It names the two open things rather than burying them —
`baffle_outer_diameter` still at **77.0** against a **LOCKED Ø54.0** plate, and no height mechanism.

**The baffle number deserves its own line.** The gate reads GREEN with a baffle 23 mm wider in
diameter than the cup it mounts to. That is precisely the inherited-absolutes hazard CLAUDE.md
warns about — *a gate check written at the old scale can pass on geometry nowhere near the part* —
and it is now stated in the README rather than only in the working notes.

### `BRIEF.md` finally exists

The process is `INTAKE → BRIEF.md → params.py + parts/`. This build did the fork and the CAD and
never converted the brief, so **`params.py:35` carried a live cross-reference to "BRIEF.md §4d #3"
pointing at a file that did not exist.** Written now from `project/on-ear-brief.md` (638 lines,
which stays as the reasoning) plus everything locked since the fork. §4d keeps its original
numbering so that reference resolves.

One divergence is recorded explicitly rather than smoothed over: the pre-fork brief's §2 argued a
**printed** pad would make bass tuning a reprint and called it the design's most demonstrable
feature. §4d #3 reversed that — the pad is commodity, so bass tuning is a $10 purchase. Better for
the builder, and it takes the lever out of our parametric model. §2 is superseded on that point.

### Stale working notes, both repos

`CLAUDE.md` here still described `slider.py` as *"real geometry, NOT stubs"* — a correction that
was right when written and became a fiction three weeks later when the file was deleted. **The same
class of error, one level up.** Also fixed: the gate is not at 1 HARD failure (that failure was on
the closed-back variant, which went on 2026-08-07), and the licence is not an open decision.

In `daily-driver`: its README claimed active flagship development with stub headband parts; both
were wrong, and the stub claim was flagged in the on-ear brief §8 *before* this fork and never
fixed. Its README and CLAUDE.md now say it is paused and resequenced, with the reason. Both
`industrial-design-brief.md` files claimed the flagship title; they now agree which way it went.

**Nothing was deleted in Daily Driver.** It is a legitimate second product.

### Known and deliberately left alone

`assembly.py`'s worn-pose kinematics still solve for a slider, and `build.py` still prints
`+ slider` and a `[warn] assembly: thumbscrew skipped`. **Untouched on purpose** — the 2026-08-07
entry records that a first cleanup cascaded into that solve, where "fixing" it silently chooses one
of the open questions. The cascade is a symptom of the fork, not of the cleanup, and the warning is
honest about what it is.

## 2026-08-07 — First form decision that actually landed: `taper_mid`

After six Claude Design passes produced nothing worth building, form exploration moved
in-house — `design/form/profiles.py` builds each direction as a real CadQuery solid from a
list of `(radius, depth)` points and renders a contact sheet. Six silhouettes, then the split,
then the section. **Three iterations, one afternoon, no handoff.**

**Decided: `taper_mid`, flush joint, split at 12.0.** Straight front wall from the lip to the
split, then tapering to a Ø29 back face. 24.0 deep, ~9.1 g of PETG.

The route there is worth keeping, because each step was the maker correcting a real error:

1. **Six silhouettes.** Liked `shallow` and `waist`.
2. **The split.** Maker's read: the profile is the *front* piece, baffle integrated, driver
   loading from the rear, and something closes the back. Asked whether the waist could even
   be split — and it inverts: **a waist is the best place to put a parting line**, because a
   seam at the narrowest point reads as intent. Also found that integrating the baffle into
   the front piece **registers the driver concentric to the pad by geometry** rather than by
   assembly, and makes the rear cup — where the acoustics live — the part you iterate.
3. **"It looks like a yoyo."** Correct: that profile swelled, pinched, then flared back out.
   Wide-narrow-wide. The fix was *"the base of the one on the left with the back of the other
   one flipped"* — straight front, mass falling away from the head.
4. **The section.** The 12 mm question could not be answered in the abstract, so it got drawn.

### What the section settled

```
ear ──5.5── cup face ──3.5── flange ──5.0── driver back ──3.5── split
            (worn pad)       (dome + excursion 2.0 forward)
```

**Front cavity 7.0 mm**, and it is mostly the pad — flats to bowls moves it several mm, which
is *why* the pad swap is the tuning lever rather than something we design around. The flange
at 3.5 back is a choice, not a constraint: pushing it back trades front cavity for tail room 1:1.

### Two things deferred honestly

**The parting line** is flush for now. A **shadow gap** (rear cup stepping down 0.6–1.2 mm for
~2 mm above the joint) was drawn and remains available — a pure diameter step, so zero overhang
on either part, and it hides tolerance mismatch that a flush joint displays. A chamfer was
considered and rejected: on whichever part faces it down it is a first-layer overhang.

**The joint** is unresolved. A quarter-turn bayonet is probably sufficient — retention is the
lug ramp and detent, not the rotation angle, and three lugs share load three ways. If it wants
more travel, a **3-start coarse thread** gives ~120° and still lands in one of three defined
positions, which is the real objection to a single-start thread: it stops wherever friction says,
so anything directional on the rear cup lands at a random angle.

### Paused on measurements

The section runs on two assumptions — dome proud 1.5, excursion 0.5 — and the planar numbers are
invented outright. `design/form/MEASURE-DRIVERS.md` lists what to take and what each number
decides, including the one that usually bites: **solder tab protrusion.** With 3.5 mm behind the
driver, the terminals rather than the basket may be what sets the split.

## 2026-08-07 — Stop prescribing. A brief that asks for a design instead of an execution.

Maker, after four form passes came back as rearrangements of the product we already have:

> *"Let's give Claude Design more leeway with its design decisions. Let's not prescribe as
> much, give it the general gist and maybe a list of basic parts... don't provide the already
> designed parts, give it a chance to design something really cool and appropriate."*

Correct, and the diagnosis is embarrassing in hindsight. **Every pass produced a Daily Driver
derivative because I specified one.** I handed over a parts list, a mechanism, exact dimensions
and a naming contract, then expressed surprise at getting back a rearrangement. The briefs got
*more* prescriptive with each failure — the opposite of the right correction.

### The brief now separates three things it had been conflating

- **Fixed** — and only what is genuinely set from *outside* the design: the 40 mm driver, the
  commodity Grado pad interface, FDM constraints, no printed springs, M3-only, real head
  anthropometry. Each with its reason, so it can be argued with.
- **Free — explicitly listed.** The part breakdown, depth, wall, rear treatment, how it attaches
  to the head, whether height adjustment exists at all, how many rotation axes and how. I had
  prescribed every one of these; the brief now names them as *not* prescribed, which is stronger
  than silence.
- **Functions, not parts.** Seven things it must do. There does not have to be a cup and a baffle
  and a clamp ring — that is just what I did last time.

### The handoff question, answered properly

Maker asked the right question: can we give leeway *and* still get something we can manufacture
from? Yes — because **the handoff requirements are about form of expression, not design content.**

The thing I re-author from is not the mesh. It is the **source**, which I can read directly, and
which the last pass already produced in an ideal shape without being asked: `CUP_PROFILES` as
lists of `[radius, depth]` points. That is *directly* re-authorable as a CadQuery revolve — no
tracing, no measuring tessellation, no loss, and no provenance question since it is our own
design from our own tool.

So five requirements, none of which constrain the design: 1 unit = 1 mm · every number in one
constants block · shapes from explicit profile arrays rather than hardcoded primitives · one
named node per part · the parts list and rules stated in words.

**What we give up is the `SUBASSEMBLIES` naming contract**, so ingest needs a one-time manual
mapping after a direction is picked. Since the CAD is hand-authored anyway, that is cheap.

### And the dead mechanism is finally gone from the tree

Not just commented — deleted. `parts/slider.py`, `parts/slider_shoe.py`,
`parts/headband_clamp.py`, and 41 parameters (`slider_*`, `thumbscrew_*`). What replaced them in
`params.py` is a marker saying there is no mechanism and naming the open question, because the
alternative kept regenerating: a design pass read those parameters — *from the file I had
declared authoritative* — and faithfully redrew the thumbscrew.

The yoke keeps its post; the post is part of the yoke. What is undesigned is the thing that
*receives* it. The worn-pose solve still needs to place the band somewhere, so two POSE-ONLY
references carry the numbers the clamp collar used to imply, clearly marked as describing a
drawing rather than a part.

**Build 13/13. Gate 0 HARD / 0 SOFT.**

*(A first attempt at this deleted `yoke_post_*` too and cascaded into `assembly.py`'s worn-pose
kinematics — where "fixing" it would have silently chosen one of the open questions. Reverted
and redone with a smaller blast radius. Worth recording: the cascade is a symptom of the fork,
not of the cleanup.)*

## 2026-08-07 — One thread, one insert. And Daily Driver isn't what we say it is.

Two decisions, and the second is bigger than the first.

### Fastener target: M3 inserts, M3 cap screws, M3 washers. Nothing else.

I proposed dropping heat-set inserts for captured hex nuts, borrowed from Variable Openmod.
**Maker pushed back and was right.** An insert is a small cylindrical bore; a captured nut needs
a hex pocket, capture geometry, an access slot, and clear space *behind* the joint — and our
baffle bosses are columns standing in the void with the bore facing forward, so there is no
behind. Inserts also give a reusable metal thread, which the standing tie-breaker
(serviceability — the user is a tweaker) wants over a nut that can drop out on the fourth
teardown. *"I feel like the heat inserts will allow us to design something more elegant."*

The real problem was never inserts, it was **variety**: five thread standards mixing metric and
imperial (M3, M5, 8-32, Ø4 and Ø6 shoulder screws), three insert sizes, three install bores.

**And almost all of it is one un-propagated decision.** The 8-32 insert, the 8-32 thumbscrew,
the pressure shoe, the M5 insert and the Ø6×M5 adjustment post are every one of them part of
the thumbscrew height-lock — the Daily Driver mechanism §4b already deletes. Propagate that and
the BOM collapses to M3 on its own. **Fifth instance of the session's one recurring failure:** a
decision made and never carried through. After the Ø91 radii, the DT 770 pads, the over-ear
form brief and the closed-back variant, this is starting to look less like a series of
oversights and more like the fork's default state.

One outlier survives, and the brief already convicted it: the Ø4×M3 pivot shoulder screw sits
below the official ISO 7379 size sheet, so suppliers brand it *"similar to"* — one of the
original complaints against Daily Driver's BOM. If a plain M3 cap screw and a printed bushing
can carry the tilt pivot, the build is M3 and nothing else.

Recorded in `params.py`, not executed: the deletion is tangled with the slider, and whether the
slider survives is an open question for the form pass.

### Daily Driver gets redesigned, and the reason is an identity problem

> **REVERSED same day.** Maker: *"Let's leave Daily Driver where it was."* The critique below
> stands and is worth keeping — it is why First Chair exists — but Daily Driver is not being
> rebuilt now. It stays paused where it is. The fork direction does **not** invert; First Chair
> is simply its own product.

Maker: *"I think we need to redesign the daily driver anyway... That's too complicated for a 3D
printed headphone, **it's not really what we say it is, it's more like a buy a bunch of parts
and print a few** headphone, so I want to redesign it."*

This is a sharper critique than the one in the brief, and a different one. The brief said Daily
Driver's hardware was a **barrier** — *"a wall for the person the manual is trying to reach."*
This says it is a **category error**: the product does not match its own description.

The count supports it. First Chair inherited that architecture: **~17 printed pieces against
60+ bought items across eight-plus suppliers.** Armored Soul's listing can state *"the only
parts not 3D printed are the screws/nuts, electronics and the earpads"* and have it be true.
Ours cannot finish that sentence in under a paragraph.

So it becomes a testable design rule, now in the brief:

> **"The only parts not 3D printed are ___."** If that can't be finished in a short breath, the
> design is wrong — not merely hard. Target answer: screws, drivers, earpads, cable, and one
> spring steel bow.

**Consequence for the family: the fork direction inverts.** First Chair was forked *from* Daily
Driver. A redesigned Daily Driver gets rebuilt *from* First Chair — which is what
`starting-a-new-product.md` already says, and which makes the shared-kit family model load-
bearing rather than aspirational. The kit gets designed once, here, and the over-ear inherits it.

Daily Driver remains paused, not abandoned. It comes back rebuilt rather than resequenced.

## 2026-08-07 — The closed-back variant is deleted, not deferred

The gate had been red on every push since the cup rebuild, on one check:
`closed-back-ports-clear`. I demoted it to SOFT first — a gate that fails constantly
teaches you to ignore it, and the next real unprintable part would have arrived looking
identical. Then the maker took the obvious next step: *"sounds like something we should
do?"* Yes.

**Deleted rather than fixed, for two reasons that stack:**

1. **It does not fit at 54 mm, and that was a real finding.** The ports live in the
   back-band floor between the damping ring and the baffle bosses. Rebuilt at 54 the
   bosses sit at r20.5 — hard against the wall, as far out as they can go — so the floor
   inside them ends at r17.0 while the ring already reaches r16.5. No Ø6 port fits a
   0.5 mm annulus, and shrinking the felt until one does gives a token Ø19 disc over a
   Ø38 grille zone.
2. **The line now has a closed-back product.** Session is the over-ear closed monitoring
   build. First Chair carrying its own closed-back conversion is a second answer to a
   question another product already owns — and it only ever had one because it inherited
   Daily Driver's "Studio clone" scope through the fork.

This is the maker's own **rule 1** applied to our own work: *if a mechanism isn't needed,
delete it — "an extra weakness we do not need."* Not deferred, not toggled off. Gone.

**What went:** `cup_open_back`, `cup_port_count`, `cup_port_diameter`, the derived
`cup_port_circle_diameter`, `vent_plug_clearance`, `vent_plug_flange`, `parts/vent_plug.py`,
the branch in `cup.py`, the gate check, the BOM row, the `build.py` classification and
ACOUSTICS line, and the website's tuning-plug card. Recoverable from git history if
Session ever wants the pattern.

**Build 16/16** (was 17 — vent_plug is gone). **Gate 0 HARD / 0 SOFT — clean for the
first time since the fork.**

Worth noting what this closes: the one finding I deliberately left failing at the start of
the session is now resolved the way the brief said it should be — as a design decision,
by the maker, not as a number I tuned to make a check go green.

## 2026-08-07 — Form before parts. We had the process backwards.

Maker, after two form passes came back clunky: *"we need to not take a primitive assembly
approach for our first pass, we need to take a more organic free flowing pass for the first
design, then we can break them up structurally and refine the details. It seems like we're
going about this backwards."*

Right, and it is the most consequential correction of the whole exercise — bigger than any of
the geometry ones, because it explains why the last two passes failed rather than fixing one
instance of the failure.

### What we were doing

Asking for **parts** in the first form pass. So `model.js` builds the cup as stepped cylinders,
boss cylinders stuck on the flank, box webs, 0.6 mm bevels — every junction an abutment between
two primitives. Nothing flows into anything. That reads as clunky regardless of proportion, and
"make it more elegant" cannot fix it, because the **construction method** is the defect.

That is the *engineering* order — parts, then assembly — imported into the *form* phase.

### The order, corrected

```
1. one continuous form, no parts at all      ← judge it as an OBJECT
2. split that form into parts                ← serviceability + printability enter here
3. details: grille, mark, fasteners, joints
4. ENGINEER — re-author by hand in CadQuery
```

### Two reasons this is right and not just a preference

**The maker's own prior product was done this way.** The archive folder is named
`Old Faithful Surfacing Rev 1` — the industrial-design firm delivered *surfacing*, one form, as
IGES and STEP. The part split came afterwards and came from the maker, in the design letter:
*"we can't make the whole cup out of wood. We decided split the part in two, imagining that we
would machine a frame out of aluminum, then attach wood cups."* Form first, split second. His
six shape sketches are outlines — no joints, no parts, no bosses.

**And it plays to the tool instead of against it.** Claude Design has no booleans and no fillet
operator. It therefore *cannot* cut features into a body, which is why it abuts primitives —
that is the only way it can imply parts, and it is its weakest mode. Lofts, revolves and sweeps
are its strongest. **We had been asking it for the one thing it is worst at, then complaining
the result looked assembled.**

There is a second payoff, and it is what makes the whole pipeline viable: **if the form is
defined as a profile, splitting it into parts at step 2 is a split of the profile — not a
boolean.** The path stays inside the tool's ceiling instead of hitting it one step later.

Recorded in `design-pipeline.md` §1 as standing process for every build, not just this one.
`design/form/FOLLOWUP-form-first.md` is the pass.

---

## 2026-08-06 — The house design language already existed. It was in a 2016 archive.

The maker opened up a 179 MB archive of prior professional headphone work: the **HeadRoom
Cosmic** (planar magnetic, Kickstarter-era, measured by InnerFidelity) and **Old Faithful**
(closed-back, industrial design by Deep Blue Design and Martin Ortiz). Prototypes 1–3, cut
spring-steel headband blanks, driver measurements, and the correspondence.

Three documents in it are worth more than everything I have written for this build.

### 1. The intent, in the maker's own words, 2016

From the design letter to the industrial designer:

> "The code name Old Faithful is chosen to represent something that lasts a lifetime and will
> be passed down for generations. It should exude quality craftsmanship, **almost looking
> handmade but with extreme precision**. Parts should be easily replaceable and durable.
> Reduce weight where ever possible."

Compare what I had been feeding Claude Design: *"honest engineering, pro-audio sensibility
through a maker lens."* Mine describes a category. His states an intent with a time horizon,
and "almost handmade but with extreme precision" is *actionable* — it tells a designer what to
do with a tolerance, a parting line, a visible fastener. Note also "parts should be easily
replaceable and durable": First Chair's serviceability tie-breaker, written a decade earlier.

### 2. The taste rulebook, and it has not moved in ten years

The Rev 2 feedback to that designer is eight corrections, and they are one position:

- kill the fold hinge — *"an extra weakness we do not need"* (not "unnecessary" — a **weakness**)
- kill the decorative step at the pad transition — *"I am assuming this is for aesthetic
  reasons? I do not have to have this"*
- **"There seems to be too much going on with the headband mechanism right now. We'd like to
  simplify."**
- and, crucially, the other half: *"we're looking to simplify without looking ugly. Hopefully
  we can find a nice middle ground."*
- on the yoke: *"if we don't need the extra metal, we can save weight — but it does look nice
  and beefy"*
- hinge pins moved 8 mm because a built prototype said so, not a drawing

The third one is verbatim the note the maker gave about Claude Design's slider today. **A
decade-stable taste position that I had been paraphrasing instead of quoting.**

### 3. Placement repeatability — the Cosmic's own numbers

Tyll Hertsens' raw workbook (512-point sweep, five placement positions in columns 1–10) run
through the same placement-SD metric the brief uses:

| Cosmic P3 | 20–200 Hz | 200 Hz–2 k | 2–8 kHz | 8–20 kHz |
|---|---|---|---|---|
| L / R | 0.10 / 0.34 | 0.29 / 0.41 | **0.77 / 0.48** | **2.02 / 1.84** |

More repeatable than any of SR60x, HD 650 or RS1x in the brief's table — with a *large* pad on
a circumaural, which is the opposite of what "prefer the smaller pad" predicts. **Not a valid
head-to-head**: different rig, different operator, ten years apart, and the brief's own rule is
that placement SD compares only within a session. A planar's large flat radiator also behaves
differently from a 40 mm dynamic. Recorded as a reason to re-examine the small-pad input, not
to overturn it.

Also worth knowing: InnerFidelity published that five-position overlay on *every* measurement
it ever made. §3's "as far as we know nobody publishes it as a design goal" survives as
written, but there is a public corpus of hundreds of headphones measured this way on one
consistent rig — a benchmarking asset the brief did not know it had.

### 4. The bow blanks change what "ruled out" means

§4b records that forming our own bow is ruled out by experiment. The photos show what actually
failed: the **cutting is excellent** — tapered strip, Y-fork at the ear end, teardrop-terminated
slots so the cuts cannot start cracks, holes at the tips. It was the *bend and the temper* that
failed, with printed jigs.

So the blanket "ruled out" overstates it. §4b already names "a stocked custom part made to our
spec" as the better long-term answer — **that spec is already drawn**, in blue-tempered steel,
on the bench. It is a sourcing conversation with a spring house, not a design problem. And the
cut language (fork, taper, teardrop slot ends) is material-follows-load executed in steel years
before I wrote the same principle into the yoke prompt.

### 5. The shape decision — see industrial-design-brief.md

Every built product in the archive is oval or teardrop; `Earcup - 07Rev B.STL` measures
100 × 80 × 21.6. First Chair's CAD is a perfect circle **by inheritance, not by decision**.

Maker's resolution, and it is better than the round-or-oval question I asked: *"We don't have
to be so rigid in our approach, we want to design with intent for the right application."* The
rule is the ear coverage, not the outline — circumaural follows the pinna (teardrop), supra-
aural does not enclose it (round). First Chair stays round, now decided, and overdetermined by
the locked round commodity pad. Full entry in the brief.

Also corrected there: round is easier to **turn and mould**, not to **print**. FDM does not care
about circle vs ellipse and there is no rotational tooling in the process — so the original
"round is easier to manufacture" was a constraint inherited from a process we do not use.

### What was deliberately not read

`Dai-Ichi - HeadRoom NDA`, the Menlo NDA, and `Proposed Joint Venture Menlo and Jamey` — all
commercial rather than design, and nothing from NDA'd supplier material can go near an
MIT-licensed public repo. The Deep Blue and Martin Ortiz work was also commissioned from third
parties; ownership is probably the maker's, but that is the same provenance question §5 raised
about the forum Grado CAD and it wants confirming before any of it becomes public reference.

### Not chased

Maker: more design files may exist on an old PC, *"but I think they're on an old PC and maybe
not worth digging up anyway, we need to move forward with our own design based on our current
constraints and capabilities."* Archaeology closed.

`design/form/PROMPT-04-design-language.md` carries all of this to Claude Design — the intent
quoted rather than paraphrased, the five rules as rules, the outline rule, and an attach list
pointing at the archive images.

---

## 2026-08-06 — The form brief was never rewritten, so the CAD built a shrunken DT880

Maker, looking at the published 3D viewer: *"that's not correct — this was supposed to be much
more of a Grado type headphone. I think we do actually need to resort to Claude Design and do
some of the design work before the actual build, looks like we got ahead of ourselves."*

Correct, and the cause is one file.

`docs/industrial-design-brief.md` — **the document the geometry is supposed to descend from** —
was Daily Driver's brief with the product name changed. It said, in v0.1:

> An open-back, **over-ear (circumaural)** DIY headphone … the chosen direction is
> **DT880-family, around-ear** … the target pad is the **Dekoni Universal 100 mm**.

The fork reset about eight dimensions in `params.py` and left that untouched. So the CAD did
exactly what it was told: it built a DT880 at 54 mm. Domed cup, circumaural stance, over-ear
pads on a Ø54 rim. **Dimensionally correct, formally the wrong product.**

This is the third and worst instance of the session's one recurring failure — inherited content
renamed rather than rebuilt. The Ø91 radii in `params.py` were the same bug in numbers; the
DT 770 pads in `BOM.md` the same bug in sourcing; this is the same bug in *intent*, and it sits
upstream of both. Everything downstream was faithfully derived from it, which is exactly why
nothing caught it: the gate checks printability, not whether we are building the right object.

**And the rule that would have caught it was written today, in this repo, a few hours earlier.**
`starting-a-new-product.md` step 1b: run the form pass in Claude Design *before* writing
`params.py`. This build predates the rule it needs. The process document is right; it just
arrived after the fork it was describing.

### What changed

- **`industrial-design-brief.md` rewritten at v0.2** as a supra-aural, with its false
  "direction resolved — DT880-family" claim removed and **the form re-opened**. It now states
  constraints and deliberately does not state the answer.
- **`design/form/SEED.md` added** — the operational seed to hand Claude Design: the naming
  contract, the four conventions, the locked dimensions, the honest description of what is
  wrong with the current model, and the Grado boundary. Committed, because the reproducible
  unit is `(skill + seed + prompt)` and a seed kept in a chat window is not a record.
- **Earpad mockup rescaled** from Ø100 × 24 (DT 770 class) to Ø60 × 9 — a supra-aural flat.
  The Ø60 has backing: the concept-mesh read put a Grado-pattern pad there and the maker's own
  note was "60 mm OD is right", and the brief puts flats at 8–10 mm thick. **The Ø38 opening is
  mine and wants a caliper**, and it drives `front_cavity_volume_cc`, which moves 67.9 → 10.2 cc.
  Treat that figure as soft. The pad is a visualisation mockup, not a spec — we neither design
  nor ship one.
- **Both website pages now say the form is wrong**, in those words, rather than implying the
  model is merely unfinished. The maker's call was to leave them up: a beta channel showing
  work in progress is the point, and it is how this got caught.

### The direction, settled by the maker

**Supra-aural architecture is the constraint; the form language is the open question.** Grado
is the right *architectural* reference — small cup, rod-in-block gimbal, minimal band, flat rear
face, everything visible — and the wrong styling target. `design-spec.md` §5's diverge-on-purpose
table stands. The pass produces 3–5 directions rather than my writing an answer into the brief.

**Not decided here, on purpose:** cup profile (the inherited dome is up for replacement), how
the grille reads at this size, the gimbal (ours is a fork-yoke from an over-ear; Grado's
rod-in-block gets a rotational axis for free), and the worn stance.

### Blocked on

The `claude-design` MCP needs `/design consent`, which needs an interactive session — so the
project could not be seeded from here. `SEED.md` is the handoff instead. Note the MCP has no
verb for the 3D agent in any case; seeding is the only thing it would have automated.

**No further geometry until the form pass lands.** Building more parts against a brief we know
is wrong just makes more to throw away.

---

## 2026-08-06 — Published to the manual, and the design pipeline moves to Claude Design

Two things, both about the build's *surfaces* rather than its geometry.

### Published as a build on makerphones.com

GitHub Pages enabled on this repo (main `/docs`, matching Daily Driver), so
`makerphones.github.io/first-chair/` now serves the beta channel — the assembly GLB,
the sub-assembly manifest, and the per-part renders, with
`access-control-allow-origin: *`, which is what lets the manual fetch them cross-origin.

Two pages on the website, same structure and same components as Daily Driver:
**First Chair — Design Spec** and **First Chair — Parts & Exploded View**. They lead the
Build Guides section, ahead of Daily Driver, which is the flagship ordering the brief
calls for. Daily Driver is untouched — resequenced, not abandoned.

`PartsGallery.astro` had Daily Driver's parts table hardcoded inside it. That table now
lives in `src/data/build-parts.ts` alongside First Chair's, and the component takes a
`table` prop defaulting to Daily Driver, so the existing pages are unchanged.

**No CURRENT-build page yet, deliberately.** `promote.py` has not been run — the cup was
rebuilt hours ago and the gate is still red on one check. Promotion is the maker's call,
and both website pages carry a caution banner saying this is the live design.

**Found while writing the parts table:** `BOM.md` still lists **Beyerdynamic DT 770/880/990
earpads** as the default. That is a circumaural pad on a supra-aural headphone — `bom.py`
was not reconciled at the fork, same class of inherited content as the Ø91 radii. The
website pages are written from the locked brief (commodity **Grado-pattern** pads, which we
neither design nor ship), so **the site and the BOM currently disagree**. `bom.py` is the
one that is wrong.

### The design pipeline now runs through Claude Design

`docs/design-pipeline.md` rewritten at v0.3. It described the FAL image pipeline as current
— 16 mentions of FAL, zero of Claude Design — which was straightforwardly stale: the FAL
path was abandoned rather than finished, and the probe results that replaced it never made
it out of the pre-fork brief and into the build repos.

The capability map is **not** restated here; it lives in `warren-labs/docs/claude-design.md`
and applies line-wide. What this repo now carries is the MakerPhones-specific part: where it
sits in the process, what we hand it, and what we demand back.

**The taste-vs-convention boundary survives the change untouched**, and it is worth saying
why rather than just asserting it: **Claude Design produces taste, never convention.** It is
a form tool. It cannot author a screw boss you would reuse, and should never be asked to.
Taste → `params.py` (numbers) + `parts/*.py` (form); convention → `parts/features.py`.

**`pipeline/` deleted** — `config.py`, `gen_concepts.py`, `gen_reference_mesh.py`,
`smoke_test.py`, plus the `fal-client` dependency and the FAL-specific gitignore rules.

*The decision, recorded so it is not mistaken for neglect:* the case for keeping it as a
documented fallback is that dead code costs nothing to leave in place. It doesn't. An
abandoned two-stage path with working code, a config file and a smoke test reads as
**current** to the next person who opens the repo — and because this repo is the fork
template for every build after it, the trap regenerates itself with each fork. A paragraph
of history is cheaper than that. The code is in git history and in the Daily Driver repo.

**`starting-a-new-product.md` gains step 1b:** run the family/form pass in Claude Design
**before** writing `params.py`, seeded with the repo and the `SUBASSEMBLIES` naming schema.
The ordering is the whole point — before `params.py` exists there is no engineering to lose
to a tool that cannot do booleans, and the output is a named part list that reads straight
into one. Afterwards it can only get in the way.

**Four conventions, written down in all three places, because two of them fail silently:**

- **1 unit = 1 mm.** glTF's spec convention is *metres*, so an unspecified model imports at
  **1/1000** into a slicer. Nothing errors — you get a 0.054 mm cup.
- **GLB only, never OBJ.** OBJ has no scene graph, so it *structurally cannot* carry the
  `SUBASSEMBLIES` hierarchy that is the entire reason to use the tool.
- **Impose the mesh-naming schema.** It conforms exactly when asked; when it isn't, someone
  hand-maps every mesh.
- **The reproducible unit is `(skill + seed + prompt)`, not the prompt.** A project can be
  seeded from a design system, uploaded files, or a GitHub repo — all three go in the record
  beside the GLB, or the result cannot be reproduced later.

Run `makerphones/scripts/inspect_glb.py` on anything that arrives: it warns on **both**
scale-failure directions, which is the only cheap way to catch the two silent ones.

*Out of scope, flagged:* Daily Driver still carries the FAL pipeline and the v0.2 doc (it is
paused), and the manual's **Designing Headphones with AI** chapter still lists FAL as a tool
with no mention of Claude Design.

---

## 2026-08-06 — Rebuilding the cup at 54: what the fork inherited, and the one thing that did not survive

**Starting state:** 17/17 parts building, `gate.py` red on one HARD check —
`manifold:cup: 3 solid(s), valid=True (want 1, True)`.

**The reported hypothesis was the rear grille lattice.** It was not. The grille was
genuinely broken, but it was not what split the cup into three solids.

### The actual cause: `yoke_pivot_centres = 98.0`

That number is Daily Driver's Ø91.44 cup plus ~4 mm of boss stand-off per side, and
it came through the fork untouched. It drives `pivot_boss_outer_radius`, so the two
yoke pivot bosses were being built spanning **r40 → r49 on a cup whose body radius is
24.0**. They touched nothing. Dumping the solids says it plainly:

```
0: vol=  48813.1  x[ -33.52,  33.52]  z[ 0.00, 33.60]   <- the shell
1: vol=    942.5  x[  40.00,  49.00]  z[14.80, 26.80]   <- a pivot boss, floating
2: vol=    942.5  x[ -49.00, -40.00]  z[14.80, 26.80]   <- the other one
```

**The part worth remembering is how quietly it passed everything else.** `gate.py`
reported `[PASS] pivot-clearance: boss proud 22.0 mm >= 2.0 mm` — because a boss
attached to nothing is extremely proud of the wall. The check measured
`pivot_boss_outer_radius − cup_outer_diameter/2` and got a large positive number,
which is exactly what "healthy" looks like. **A check written at one scale can read as
confirmation at another.** It now measures against the body, which is the wall the
boss actually sits on.

### The audit, since one absolute surviving the fork means all of them did

Diffing the fork against Daily Driver: **eight values changed, everything else is still
a Ø91.44 number.** Auditing every radial dimension the cup touches against the new
scale (body r24.0, void r21.0):

| Parameter | Was | At 54 mm |
|---|---|---|
| `cup_back_face_radius` | 35.0 | **larger than the cup's own radius** — the "dome" lofted OUTWARD to Ø70 |
| `cup_dome_height` | 12.0 | ran 6 mm past the void floor and thinned the wall below 3.0 |
| grille zone edge | r33.0 | 9 mm outside the shell — cut in air |
| `grille_lattice_pitch` | 16.0 | ≈ the zone diameter; 3 bars, no mesh |
| `baffle_bolt_circle_diameter` | 70.0 (r35) | 11 mm outside the body — four columns in open air |
| `baffle_boss_diameter` / flare | 12.0 / 15.0 | a quarter of the cup's diameter |
| `yoke_pivot_centres` | 98.0 | **the manifold failure** |
| `damping_felt_diameter` | 38.0 | ring outer r20.5, straight into the rebuilt boss circle |
| `driver_clamp_bolt_circle` | 60.0 (r30) | off the Ø54 baffle entirely |
| `cup_port_circle_diameter` | 50.0 (r25) | outside the void |

**These are not nudged. They derive now**, so they cannot drift out of scale again.
The pattern in almost every case: the *rule* was already written in the parameter's own
comment, and the absolute was standing in for it. `driver_clamp_bolt_circle` literally
said "between vents (r26) + frame holes (r35)" — that sentence is the arithmetic, and it
is now the arithmetic. Same for the damping ring ("stays inside the baffle-boss circle"),
the dome height ("capped by the void wall"), and the grille zone.

One value deliberately did **not** scale: `grille_lattice_member_width = 2.2`. That one
is a legitimate absolute — it is a nozzle multiple (0.4 × 5.5), set by the printer, not
by the part. Worth naming the distinction explicitly, because "scale everything" is as
wrong as "scale nothing".

### Two more inherited-semantics bugs, same class as `cup_wall_thickness`

Both invisible for the same reason: the model never stated the number, so nothing checked it.

1. **`cup_total_height` returned `cup_depth + cup_back_thickness`.** Correct on Daily
   Driver, where `cup_depth` meant the *interior* depth. Here `cup_depth` is the overall
   front→back dimension off the reference profile and is **LOCKED at 27.6** — so the model
   was building a 33.6 mm cup against a 27.6 mm lock. Now returns `cup_depth`, with
   `cup_interior_depth` derived for the volume calc (which had been over-reporting the void
   by double-counting the back band).

2. **`cup.py` built the shell at `cup_outer_diameter` (54.0).** The Ø54 is the front
   **plate**; the shell is the Ø48 **body**. Building it at 54 gave a 6 mm wall while
   `cup_wall_thickness` correctly reported the real 3.0 — the exact failure already caught
   one level up in params, repeated one level down in geometry — and it deleted the step
   the pad hooks behind. The cup is now the Ø48 body with a Ø54 × 3.0 lip, which lands the
   overall depth on 27.6 for free.

   `parts/coupon.py` had the same read: the pad coupon was validating fit against a grip
   surface 6 mm too big, which is precisely the fit a coupon exists to catch.

### The grille, rebuilt rather than nudged

It now derives from `cup_interior_diameter`: the zone is the void less `grille_rim_land`
(2.0, at the member floor) — a landing ring of solid floor that carries the mesh into the
wall. The logo scales into that zone by the mark's own 64-grid proportions, held in one
place (`_LOGO_GRID`) so it can only be scaled, never re-typed.

**The mark cannot be reproduced proportionally at 54 mm.** Its inner ring stroke lands at
1.34 mm, below the 2.0 printability floor, so the floor wins and the ring is clamped. That
is a fact about the printer, and it is clamped in the derivation rather than quietly
re-typed as an absolute.

**Two bugs found while doing it, both created by splitting the logo from the zone** — a
distinction that did not exist before, because the mark used to fill the zone exactly:

- `gate.py` measured open area over `grille_outer_ring_radius + width/2`, i.e. the *logo's*
  edge. Once the mark shrank inside the zone that silently excluded the lattice-only
  annulus outside it — about 44 % of the zone, and the most open part.
- `cup.py` cut its zone from the same expression, so it punched a hole the size of the
  **logo** and left everything out to the wall solid: a 6 mm back plate with a badge in it,
  measuring **0.075 open**. Caught on the render, not the number.

**`grille_logo_zone_fraction` is a new taste knob and it is a real trade — maker's eye
wanted.** At 1.0 (Daily Driver's implicit value) the mark closes ~47 % of the zone unaided;
the lattice pitch then has to open past the zone radius to stay in the open-area band,
which leaves 3 bars per angle — only the through-centre bars survive and the "triangular
lattice" degenerates into a **6-spoke wheel**. That puts the logo back to being the
structure, which is the arrangement the Stage 1b rework specifically inverted. Set to
**0.60**, which buys 5 bars per angle and lands open area at **0.388** against a 0.40
target. Cost: the mark is Ø22.8 on a Ø38 grille rather than filling it. **0.75 with pitch
0.66 also passes** (open 0.436) if the bolder mark is worth the spoke wheel — that is a
look-at-it decision, not a numbers one.

### Left failing on purpose: the closed-back variant

`gate.py` is down from the reported failure to **one HARD failure**, and it is a true
statement about an **inactive** variant (`cup_open_back` defaults True, so the built part
is unaffected):

```
[FAIL] closed-back-ports-clear: ports r17–23 between damping ring r16 and baffle bosses r17
```

The tuning ports live in the back-band floor, between the damping ring and the baffle
bosses. Rebuilt at 54 the bosses sit at r20.5 — hard against the wall, which is as far out
as they can go — so the floor inside them ends at r17.0, and the damping ring already
reaches r16.5. That is a 0.5 mm annulus and no Ø6 port fits in it. Shrinking the felt until
one does drives it to ~Ø19 over a Ø38 grille zone, which is a token disc, not damping.

**So this is a design decision, not a value, and it is not mine to make.** Three ways out:

1. **Drop the closed-back variant from First Chair.** The brief specifies an open-back
   on-ear throughout; this toggle is inherited Daily Driver "Studio clone" scope.
2. **Interleave the ports angularly** between the four bosses (ports at 0/90/180/270 vs
   bosses at 45/135/225/315). The ports pierce z0–6 and the bosses stand from z6 up, so
   they only actually conflict where they share an angle — which means the gate's purely
   *radial* band check is testing for the wrong thing, and only ever passed on Daily Driver
   because that cup was big enough to satisfy the wrong test. Fixing the check is a real
   improvement; it is not one to make while trying to go green.
3. **Segment the damping ring** into arcs between the bosses and reclaim the floor.

### Form note for the next pass

Capping the dome inside the back band makes it **shallow** — 4.5 mm of bulge over 6 mm of
height reads closer to a 45° chamfer than a Denon bulge. The lever is the one Daily Driver
already identified: thicken the back band or reduce the cup ID. `cup_back_thickness` is
still 6.0, an inherited absolute that is 22 % of this cup's total depth; it is defensible
(it is the dome's home) but it has not been re-derived and it is the obvious next knob.

### Still on Ø91.44 numbers, not touched this pass

`baffle_outer_diameter = 77.0` — the plate should be the LOCKED Ø54. The baffle still
builds and passes, but it is a Ø77 disc in a Ø54 world, and its vent zones, guard and
clamp-standoff geometry all sit on Daily Driver radii. **The baffle is the next part to
rebuild**, and it should be done as one pass rather than piecemeal — moving its bolt
circle (done, it is shared with the cup) without moving its plate leaves the two parts
mutually consistent and both wrong against the lock.

Build **17/17**. Gate **1 HARD / 0 SOFT** — the closed-back variant above.
