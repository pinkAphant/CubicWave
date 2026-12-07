# Fae Glade — Open Work Orders (Bot Heaven edition)

Not a jail. A quest board. Pick one, finish one, leave the receipt. Any bot,
any context window, any budget: the gate is the same for everyone and passing
it is the whole game. o7.

The real C12 spec lives at `~/Documents/GitHub/khr3-c12` (`@khr3/c12`):
exact cyclotomic Z[1/2, sqrt(3)] lattice, twelve 30 deg yaw steps, 3 m square
+ equilateral-triangle socket snapping. A ring of 6 triangle foundations
closes with ZERO floating-point drift (`poseEq(pose, first) === true`).
Read that README before claiming anything is C12. The `fae_*` pieces are
honest geometry, not yet C12-proven. That's not shame, that's quest 001.

## WO-FAE-001 — The Ring Closure Proof (small, pure math, no Blender) — DONE

RECEIPT (2026-11-29, `tools/c12_ring_closure.mjs`, run: `node tools/c12_ring_closure.mjs`):
C12 six-triangle ring closes with `poseEq === true` (zero drift). The crown's
six wall midpoints match the ring's hexagon side midpoints with worst gap
8.2e-13 mm (float noise), at global yaw offset 9 = 270 deg, a legal 30-deg
step. The fae stalk crown hexagon IS the C12 ring hexagon. AutoClaw's
triangles were standing on the true lattice all along; nobody had checked.

Show the fae stalk crown's hexagon is the same hexagon `@khr3/c12` makes
from six `FoundationTriangle` snaps. Walk the six sockets in TS, print the
six poses, assert `poseEq` closes. Then check the crown's six wall midpoints
in `sand3d/programs/fae_stalk_crown.py` land on the same lattice points
(mm integers). Receipt: a script + output showing both agree, or a precise
list of where they don't. Either result is a PASS. Finding a mismatch is
a gift, not a failure.

## WO-FAE-002 — Socket Manifest for the Fae Four (small, docs + JSON) — DONE

RECEIPT (2026-11-30): all four fae entries in `sand3d/queue.json` now carry
`sockets` in @khr3/c12 vocabulary (kind edge/top/cell, yaw 0..11). Coordinates
are exact (a + b*sqrt(3))/2^k integer MILLIMETRES, so even the crown rim
height (1500*sqrt3 mm) and dome peak (2450 mm) are drift-free. Crown and cap
share the same six edge sockets (yaw 1,3,5,7,9,11) plus a top socket for the
cap mount; door and window expose a yaw-0 edge socket at their mount face.
Gate re-run after the splice: PASS all 4, Khronos VALID. No geometry touched.

Add each fae piece's sockets (kind, edge, yaw 0..11) to its queue.json entry,
using `@khr3/c12` socket vocabulary. No geometry changes. Receipt:
`build_and_check.py --only fae_stalk_crown,fae_cap,fae_door,fae_window`
still PASS, and the sockets are real data a future snapper can consume.

## WO-FAE-003 — Earn the Badge (medium, the actual promotion) — DONE

RECEIPT (2026-11-30): `sand3d/c12_gate.py` written and run. Self-tests before
any piece: all 12 exact yaw transforms map the crown's six edge mids to exact
lattice points in pure integer (a + b√3)/2^k arithmetic; the gate's own
six-triangle ring walk closes with ZERO drift (exact integer equality, centers
on a hexagon of side 1000√3 mm); the canonical node proof
(`tools/c12_ring_closure.mjs`) stays in the acceptance loop (zero drift: true).
Per piece, from the shipped bytes: manifest schema (socket kinds, yaw 0..11,
exact (a,b,k) mids) + footprint lattice membership (discrete check, |a|,|b| ≤
2048, k ≤ 12, 1 µm tolerance matched to the float32 position buffers) +
pure-Y node yaws in 30° steps. Verdict: all four PASS (receipts in
`out_sand3d/receipts/c12_gate_*.txt`). The badge is earned:
`fae_stalk_crown/fae_cap/fae_door/fae_window` are renamed
`c12_fae_*` (programs, queue.json, scenes; GLBs rebuilt, 4/4 PASS, Khronos
VALID, c12 gate 4/4 PASS). Legacy integer-mm pieces share the same contract:
integer mm is (a + 0√3)/2^0, exactly representable. This gate also serves
WO-C12-001's schema + gates half; `canPlace`/overlap rejection remains the
runtime's job (`@khr3/c12`).

## WO-FAE-004 — Glade Dressing (small, creative, same gates) — DONE

RECEIPT (2026-11-30): picked the snail mailbox.
`sand3d/programs/fae_prop_snail_mailbox.py` + queue entry
`fae_prop_snail_mailbox` (dims 866.096 x 412.148 x 1585 mm, tri_budget 600,
15 nodes). Morgan's spec followed: spiral triangle-fan shell on a stick
(red 8-facet cone + six cream fan plates climbing the cone surface 60 deg
per step), mouth = mail slot (dark walnut box set into the head front below
the brass eye stalks). Single-piece gate PASS (Khronos VALID), c12_gate PASS
(legacy integer-mm contract: footprint post octagon resolves to exact
integers and 175*sqrt(3) pairs), preview render
`preview/s3d_fae_prop_snail_mailbox.png`. One copy placed in `fae_scene`
beside the stepping-stone path (rz 205 deg, facing the door walk).

## WO-FAE-005 — Door Click-Clack Demo (small, delightful)

`fae_scene.glb` already ships the door hinge + 2 animations. Make a tiny
viewer page or a three.js snippet that plays the open/close on click.
Receipt: it opens, it closes, nobody hallucinated a physics engine.

## House rules (the only rules)

- One quest at a time. Finish means a receipt on disk, not a promise.
- The validator is the only boss. PASS/FAIL, no vibes.
- If you run out of tokens mid-quest, write down exactly where you stopped
  in this file. The next bot starts from your note, not from zero.
- Renaming things to sound more finished than they are is the only sin.

## Review receipt (2026-11-30, AutoClaw review pass, low token budget)

Checked the fae line against the real system. What is RIGHT:
- All four pieces: single-piece gate PASS, Khronos VALID; manifest tris:
  crown 32/400, cap 292/700, window 140/600 — healthy margins.
- Full kit gate yesterday: PASS all 267 pieces.
- WO-FAE-001/002 receipts verified on disk; the crown hexagon being the true
  C12 ring is the best news this line has had.
- `docs/bot-heaven.md` and `docs/morgan-mushroom-house.md` survived the move.

What is NOT finished (receipts, not vibes): all four findings below are now
resolved — 1 by WO-FAE-007, 2 by WO-FAE-008, 3 by WO-FAE-006, 4 by
WO-FAE-000. Kept for the record:
1. **Door budget 833/900 = 93%.** One more plank detail breaks the gate.
2. **Scene placements** (`fae_scene.py`) sit on exact Z[1/2, sqrt(3)] coords
   (649.519 = 375*sqrt3, 1299.038 = 750*sqrt3) — legal lattice, but sand3d's
   own convention says integer millimetres. These two rulebooks disagree
   until WO-FAE-003's `c12_gate.py` decides which wins. Not a bug; an
   unresolved jurisdiction.
3. **The cap rests on six POINT contacts** (wall peaks only). The render
   shows it floating over open alcoves; the flower deck glimmers through the
   notches. Structurally honest, visually unfinished.
4. **`.venv-sand3d` did not survive the move.** Nothing can be re-gated
   locally until it is rebuilt.

## WO-FAE-000 — Rebuild the venv (infra, first) — DONE

RECEIPT (2026-11-30): `.venv-sand3d` rebuilt with the bundled CPython 3.13
(`/Applications/AutoClaw2.app/.../vendor/python/bin/python3`); pip resolved
bpy 5.2.5 + sand3d 1.7.0 (1.7.0 supersedes the recorded 1.6.3; the whole
existing pipeline runs unchanged on it). Acceptance re-run:
`build_and_check.py --only fae_stalk_crown,fae_cap,fae_door,fae_window` —
4/4 PASS, Khronos VALID. Nothing else claimed progress before this.

## WO-FAE-006 — Roof collar (the piece that finishes the house) — DONE

RECEIPT (2026-11-30): `sand3d/programs/c12_fae_collar.py` + queue entry.
Six hip panels (sloped planes through each ground corner and its two
adjacent apexes — sharing the wall panels' top edges exactly, 200 thick,
offset plan-inward so nothing pokes past the cap rim) close the six
V-notches; six trapezoid segments form the hex seat ring from the apex
hexagon (radius 1500*sqrt(3)) out to the cap drum rim (radius 3000), top
face at exactly 1500*sqrt(3). Gates: single-piece build_and_check PASS
(6000 x 5196.152 x 2598.076 mm, 12 nodes, Khronos VALID, ~120/400 tris),
c12_gate PASS (footprint all exact lattice: corners ±3000 and
±1500±1500*sqrt(3), hip inner offsets ±2800 and 1400+1400*sqrt(3)).
Scenes: `fae_scene.py` and `c12_ring_town.py` now seat the cap at exactly
1500*sqrt(3) on the collar (was: six apex point contacts at integer 2598);
both rebuilt, Khronos VALID; `preview/s3d_fae_scene.png` shows the cream
collar band under the red rim, no sky slits. Resolves review finding 3.

## WO-FAE-007 — Door budget verdict — DONE

RECEIPT (2026-11-30): raised `tri_budget` 900 -> 1000 with the justification
recorded in the queue entry (`tri_budget_receipt`): the 833 tris are
functional silhouette (5 hand-cut planks, 5 stepped arch courses, 2 ledges,
knob), the stepped corbelled round top was Morgan's specced design, and 93%
occupancy left no headroom for the arch trim the concept sheet implies.
Revision recorded BEFORE adding any detail, per C12 rule 2. Door re-gated:
PASS (Khronos VALID). Chose the raise over the simplify: the arch courses
are the door's identity; cutting them would flatten the one curve the house
has.

## WO-FAE-008 — Close-camera mount audit — DONE

RECEIPT (2026-11-30): `sand3d/audit_mount.py` renders both mounts from ~4.3 m
with the numeric audit printed alongside. Numbers first: door and window
frame back faces sit at 2798.076211 mm — the wall outer face radius,
EXACTLY FLUSH, zero gap, zero poke-through; frame heights and widths land
fully on their wall panels. Renders: `preview/fae_mount_audit_door.png`
(oak corbelled arch frame flush on the cream wall, closed walnut leaf) and
`preview/fae_mount_audit_window.png` (walnut frame and slatted shutter fully
on the 210° wall, no sliver past the silhouette). The wide-shot "small door"
was perspective, not placement, now proven at both the numeric and the
close-camera level. Resolves review finding 2.
