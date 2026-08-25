# Making to-scale floor-plan diagrams with Claude (claude.ai) — SVG version

**Goal:** sketch and move fixtures around a room to-scale, as a clean **SVG** you can see, share (phone / laptop / contractor), and redline together. SVG is pixel-exact and needs no calibration — that's why we use it over ASCII.

---

## Paste this to Claude at the start of a chat (or save it as Project instructions)

> When I ask for a floor plan, or to move/resize/add anything in one, follow these rules:
>
> 1. **Always render it as an SVG in an Artifact, drawn to real scale.** Pick a pixels-per-inch (e.g. 3 px/inch) and size the room and every fixture to their *actual inches*. SVG only — never ASCII, never a raster description.
>
> 2. **Iterate in place.** When I say "move the tub" or "make the shower bigger," update the **same** artifact — don't spawn a new one each time.
>
> 3. **Encode what's fixed vs. movable.** Draw plumbing-fixed fixtures (the tub on the window wall, the shower, the toilet) with **solid** outlines. Draw movable or not-yet-decided things (the vanity, the annex until we place it) with **dashed** outlines. Label every fixture with its name and size.
>
> 4. **Sanity-check every render:** every fixture sits **fully inside the room's four walls** (nothing hanging outside). Use realistic sizes — freestanding tub 60"×32", single-sink vanity ~48–60" wide × 22" deep, toilet ~20"×28", shower ~36–42" square. The **2×4 annex is 24"×48"** and sits *inside* the room. Fixtures must not overlap.
>
> 5. **Mark the window** on the wall it's on, and **the door** as a gap/swing on its wall. Add a small scale note and a legend (solid = fixed, dashed = movable).

---

## Also paste this: the bathroom itself (so Claude knows what's fixed vs. movable)

> **The room**
> - About **9 ft wide × 12 ft deep**, **8 ft ceiling**, second floor.
> - **Window** on the 9-ft wall (the exterior "view" wall), ~57–60" wide, being replaced (single casement or fixed picture, vinyl, tempered glass).
> - **Door** on a 12-ft side wall, toward the entry end.
> - **2×4 annex:** a 2 ft × 4 ft pocket carved out of the adjoining closet and kept as part of the room. *(Exact position still being finalized — it's the move that lets the tub sit closer to the shower.)*
>
> **Fixtures**
> - **Freestanding tub** — 60" (5') acrylic soaker, ~32" wide. The centerpiece; lives on the window wall. Floor-mounted filler at its foot end. (Also doubles as our heat therapy — a hot soak.)
> - **Shower** — being rebuilt; **not** a steam shower. Roughly the right side.
> - **Toilet.**
> - **Single-sink vanity** — furniture-style, not built-in cabinetry.
> - **No sauna, no steam** (decided).
>
> **Stationary vs. movable**
> - **STATIONARY (plumbing-anchored — moving these costs real money):** the **toilet** and the **shower**, and the **tub stays on the window wall**.
> - **MOVABLE / still open:** the **vanity** and any **linen storage** (furniture-style — any wall); the **exact spot of the tub along the window wall**; and **how the 2×4 annex gets used**.
> - **Design rule:** everything except the shower and toilet is *furniture, not built-in* — but plumbing still fixes where a plumbed piece can sit.

---

## Draw this FIRST (paste this too): the current agreed layout

> **Before anything else, render THIS exact layout as an SVG, then stop and wait for my redlines.** Origin = top-left corner (the window wall is the top wall); x runs right, y runs down; everything in inches.
>
> - **Room:** 108" wide (window wall on top) × 144" deep.
> - **2×4 annex** — *dashed* (its use is still open): top-left / NW corner, **x 0–24, y 0–48**.
> - **Window** (~57" wide): centered in the original **7' section** — the part of the top wall to the **right of the annex** — so centered at about **x 66** (spans ~x 37–95).
> - **Tub** — *solid*, 60"×32": on the top/window wall, pushed **right** toward the shower — **x 44–104, y 6–38**.
> - **Shower** — *solid*, ~42"×48": right wall, upper, foot-to-foot with the tub — **x 66–108, y 44–92**.
> - **Toilet** — *solid*, ~20"×28": lower-right — **x 80–108, y 104–140**.
> - **Vanity** — *dashed* (movable), ~22"×60": left wall — **x 0–22, y 60–120**.
> - **Door:** gap + swing on the **bottom wall**, about **x 34–66**, with the **hinge on the right (toilet side)** and the leaf swinging into the room; the hinge lines up with the shower's projection (~x 66).

---

## How to use it

- **Describe the room + contents**, ask for a layout. *"Draw my bathroom to scale as an SVG."*
- **Redline:** *"Move the tub to the shower end,"* *"put the toilet in a private water closet,"* *"slide the vanity to the bottom wall."* It updates the same drawing.
- **Share it:** it's already an SVG — download or send it any time, no calibration, correct on every screen.
