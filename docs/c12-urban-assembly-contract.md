# C12 urban assembly contract and proof gate

WO-C12-010 adds an assembly-level recipe gate beside the existing per-piece
`sand3d/c12_gate.py`. It does not change the per-piece badge or its acceptance
rules.

The implementation is `sand3d/c12_assembly_gate.py`. It uses deterministic
Python standard-library code only. Run it from the repository root:

```sh
python3 sand3d/c12_assembly_gate.py sand3d/fixtures/urban/valid_vertical_core.json
python3 sand3d/c12_assembly_gate.py --fixtures
python3 sand3d/c12_assembly_gate.py --fixtures --json
python3 sand3d/c12_assembly_gate.py --fixtures \
  --receipt out_sand3d/receipts/c12_urban_assembly_gate.txt
python3 -m unittest discover -s tests -p 'test_c12_assembly_gate.py' -v
```

A single recipe exits zero only when the recipe has no validation errors. The
`--fixtures` mode exits zero only when every positive fixture passes and every
negative fixture fails with all of its declared error codes.

## 1. Placement classes stay distinct

| Class | Instance pose | Meaning |
| --- | --- | --- |
| `c12` | Exact millimetre translation plus integer `yaw` 0..11 | Public plan interfaces and poses stay in `Z[1/2, sqrt(3)]`; yaw steps are 30 degrees. |
| `c12-hybrid` | Finite millimetre translation plus finite unit `rotation_quat_xyzw` | Free SO(3) outer placement beyond a declared exact C12 root boundary. Local interface declarations may remain exact. |
| `metric` | Finite millimetre translation plus finite unit `rotation_quat_xyzw` | A metric prop with no C12 lattice or exact-root claim. |

A pure `c12` assembly accepts only `c12` instances. A pure `metric` assembly
accepts only `metric` instances. A `c12-hybrid` assembly requires at least one
`c12` root instance and one `c12-hybrid` outer instance; it does not silently
admit metric props.

C12-hybrid mode does **not** relax the shore root. Every exact/SO(3) connection
must name a declared boundary, the boundary root must be exact C12, and every
outer instance must be connected to a declared boundary outer component. An
undeclared numeric join fails with `SO3_BOUNDARY_UNDECLARED`; an outer island
fails with `SO3_BOUNDARY_ORPHAN`.

The frame is right-handed with `+Y` up and `+Z` ground-forward. Exact yaw uses
the same transform and sine/cosine table as `sand3d/c12_gate.py`. SO(3)
quaternions are `xyzw`, must have norm 1 within `1e-9`, and are not converted to
C12 yaw indices.

## 2. Exact values and piece geometry

An exact coordinate has exactly these fields:

```json
{"a": 1500, "b": -250, "k": 2}
```

It means `(1500 - 250*sqrt(3)) / 2^2` millimetres. Decimal integers and decimal
integer strings are accepted; booleans and floats are not. `k` must be
non-negative. Arithmetic canonicalizes shared powers of two and comparison uses
integer arithmetic, including exact sign tests for `a + b*sqrt(3)`.

A three-dimensional exact point uses the existing kit axis names:

```json
{
  "x": {"a": 1500, "b": 0, "k": 0},
  "up": {"a": 200, "b": 0, "k": 0},
  "z_ground": {"a": 0, "b": -500, "k": 0}
}
```

A catalog is a versioned object with a `pieces` dictionary. A recipe may name a
catalog relative to the recipe file and may add or replace whole piece
definitions in its own `pieces` dictionary. Only pieces used by instances are
checked, so a shared catalog can contain deliberate negative variants.

A C12 or C12-hybrid piece declares:

```json
{
  "placement_class": "c12",
  "footprint_mm_exact": [
    {"point_mm_exact": {"x": {"a": -1500, "b": 0, "k": 0}, "up": {"a": 0, "b": 0, "k": 0}, "z_ground": {"a": -4500, "b": 0, "k": 0}}},
    {"point_mm_exact": {"x": {"a": 1500, "b": 0, "k": 0}, "up": {"a": 0, "b": 0, "k": 0}, "z_ground": {"a": -4500, "b": 0, "k": 0}}},
    {"point_mm_exact": {"x": {"a": 1500, "b": 0, "k": 0}, "up": {"a": 0, "b": 0, "k": 0}, "z_ground": {"a": 4500, "b": 0, "k": 0}}},
    {"point_mm_exact": {"x": {"a": -1500, "b": 0, "k": 0}, "up": {"a": 0, "b": 0, "k": 0}, "z_ground": {"a": 4500, "b": 0, "k": 0}}}
  ],
  "up_mm_exact": {"min": {"a": 0, "b": 0, "k": 0}, "max": {"a": 200, "b": 0, "k": 0}},
  "sockets": {},
  "apertures": {},
  "blockers": {},
  "joints": []
}
```

That example is a 3 m by 9 m rectangular prism. Rectangles are first-class;
there is no triangle decomposition requirement. Footprints must be strictly
convex, counter-clockwise in the x/z plane, and have nonzero area. The piece is
the vertical prism between its inclusive lower and upper bounds. Touching faces
or edges do not count as overlap.

Metric pieces may instead use numeric `footprint_mm` (`[[x,z], ...]`),
`up_mm`, and socket `mid_mm`. Exact local declarations are also accepted and
are converted only when applying a numeric instance transform.

## 3. Instances and exact poses

Each instance has a unique `id`, a catalog `piece`, and a `pose`. The optional
instance `placement_class` overrides the piece default, subject to the assembly
class rules above.

Exact C12 pose:

```json
{
  "translation_mm_exact": {
    "x": {"a": 0, "b": 1500, "k": 0},
    "up": {"a": 3000, "b": 0, "k": 0},
    "z_ground": {"a": -2250, "b": 0, "k": 0}
  },
  "yaw": 4
}
```

A 17 degree C12 claim can be represented as `yaw_degrees: 17`; it fails with
`C12_YAW`. An integer yaw outside 0..11 fails the same way. Supplying only a
numeric translation fails with `C12_POSE_NOT_EXACT`.

SO(3) pose for hybrid or metric instances:

```json
{
  "translation_mm": [3811.572248112763, 0.0, 3930.356710805001],
  "rotation_quat_xyzw": [0.0, 0.14780941112961063, 0.0, 0.9890158633619168]
}
```

These are numeric values, not lattice candidates. The fixture generator derives
its values deterministically from a 17 degree quaternion and an exact target
corner.

## 4. Sockets and structural connections

A socket has a name, `kind` (`edge`, `top`, or `cell`), a local exact
`mid_mm_exact`, and a C12 `yaw` for exact-local pieces. A connection names two
instance/socket references:

```json
{
  "a": {"instance": "floor_a", "socket": "east"},
  "b": {"instance": "floor_b", "socket": "west"},
  "kind": "edge"
}
```

- `edge` requires two edge sockets. Exact endpoints must have identical exact
  coordinates and opposed world yaws, differing by 6 modulo 12.
- `stack` requires two top sockets and exact/numeric positional alignment. It
  supports vertical stacking without treating the shared horizontal face as an
  overlap.
- `cell` checks positional alignment without an edge-yaw condition.

Exact/exact mismatches never use a tolerance. Numeric or exact-to-numeric joins
use `tolerance_mm`, defaulting to 0.001 mm and constrained to `(0, 1]`. Numeric
edge connections check positions but do not claim an exact opposed-yaw proof.

A hybrid boundary repeats the endpoint identities explicitly:

```json
{
  "name": "shore_to_water",
  "root": {"instance": "shore", "socket": "northeast"},
  "outer": {"instance": "water", "socket": "shore"},
  "tolerance_mm": 0.001
}
```

The corresponding connection has `"boundary": "shore_to_water"`. This separate
record is the SO(3) honesty boundary: exact root metadata remains exact, and
the free outer transform remains visibly numeric.

## 5. Storeys, rooms, circulation, and landings

A storey declares a walking datum. C12 and hybrid assemblies use
`floor_up_mm_exact`; metric assemblies may use `floor_up_mm`.

A room has an `id`, a `storey`, and the instance IDs that belong to it. Rooms
are nodes in a circulation graph. Every room must be reachable from the first
sorted room through declared links or the gate reports
`DISCONNECTED_CIRCULATION`.

A circulation link has `kind` `walk`, `door`, `stair`, or `elevator`, plus two
landings:

```json
{
  "kind": "stair",
  "landings": [
    {
      "room": "ground_room",
      "instance": "stair",
      "socket": "bottom",
      "aperture": "bottom_clear",
      "room_socket": {"instance": "ground", "socket": "stair_bottom"}
    },
    {
      "room": "upper_room",
      "instance": "stair",
      "socket": "top",
      "aperture": "top_clear",
      "room_socket": {"instance": "upper", "socket": "stair_top"}
    }
  ]
}
```

Every landing socket must belong to its room and its elevation must equal the
room's storey datum. `room_socket` is optional but, when present, the link
landing must also coincide exactly/numerically with that room portal. Walk and
door links join coincident endpoints on one storey. Stair and elevator links
join different storeys; their plan positions may differ.

Door, stair, and elevator landings require a named clear aperture. An elevator
socket at 2500 mm against a 3000 mm storey fails with `LANDING_HEIGHT` and, if a
room portal is declared, `SOCKET_MISMATCH` as well.

## 6. Apertures, blockers, and functional joints

An aperture is a required clear rectangular volume, not a label asserting that
a door exists. A blocker is a declared solid rectangular volume. Both use
`min_mm_exact` and `max_mm_exact`, or their numeric metric equivalents. Their
local boxes are transformed with the owning instance.

Every declared aperture is tested against every declared blocker in the
assembly using the same exact/numeric prism interference rules. Positive-volume
intersection fails with `APERTURE_BLOCKED`. This catches a sealed door panel
and a solid cap through a stair's required top-landing clearance.

A piece's `joints` list contains functional joint names. An instance may list
required names in `functional_joints`. A door circulation link may additionally
name a joint in its `joint` object. Unknown names fail with `JOINT_UNKNOWN`.
The gate checks contract presence and naming only; it does not simulate joint
motion.

## 7. Direct shipped-GLB interface evidence

A piece may declare a `geometry` binding. When present, every public socket
must have a binding:

```json
{
  "glb": "square_interfaces.glb",
  "units": "m",
  "tolerance_mm": 0.001,
  "interfaces": {
    "east": {"node": "east", "vertex_indices": [0]},
    "west": {"node": "west", "vertex_indices": [0, 1]}
  }
}
```

The gate parses the GLB header, JSON and BIN chunks, accessors, buffer views,
and scene node transforms with stdlib `struct` and matrix code. For each
binding it reads the named node's shipped `POSITION` vertices, applies scene
transforms, and averages the selected vertices. One vertex represents a direct
point; two can represent an edge midpoint; more can represent a declared face
centroid.

The measured point is compared component-wise with the declared exact/numeric
local socket point. `units` is `m` by default (a scale of 1000) or `mm` (a scale
of 1). Missing nodes, indices, and sockets fail with `GEOMETRY_INTERFACE`;
coordinate disagreement fails with `GEOMETRY_INTERFACE_MISMATCH`.

This path never searches for a nearby lattice value. The exact coordinate is
the input; the shipped float is evidence compared against that input. Geometry
bindings are optional for structural-only recipes, and their presence is not a
claim that the entire mesh has been proven equivalent.

## 8. Overlap arithmetic

- Two exact C12 instances use exact integer/surd arithmetic: strict vertical
  interval overlap plus a two-dimensional separating-axis test over their
  transformed convex footprints.
- A pair involving SO(3) uses a full three-dimensional separating-axis test
  over both convex prisms, including face axes and pairwise edge-cross axes.
  Axes are normalized before projection, so the numerical separation epsilon
  remains in millimetres.
- Duplicate instance IDs fail independently with `DUPLICATE_INSTANCE`.
  Duplicate geometry at the same pose fails with `OVERLAP`.

The numeric path is not promoted to an exactness proof. It is the declared
SO(3)/metric collision approximation, with finite transforms and explicit
socket tolerances.

## 9. Fixture acceptance matrix

Positive fixtures:

- `valid_square.json`: two opposed 3 m squares and a direct GLB interface proof.
- `valid_triangle_ring.json`: six equilateral triangles, six exact seams,
  opposed yaws, connected circulation, and zero accumulated center drift.
- `valid_rectangle_3x9.json`: two 3 m by 9 m rectangles snapped end to end.
- `valid_vertical_core.json`: exact stacked storeys, stair and elevator portals,
  landing datums, and clearances.
- `valid_door.json`: connected rooms, a clear walkthrough, and a named hinge.
- `valid_hybrid_dock.json`: exact shore root, declared corner boundary, and a
  17 degree SO(3) water deck that does not overlap the root.
- `valid_metric.json`: numeric metric prop without a C12 claim.

Negative fixtures and required reasons:

| Fixture | Required error code |
| --- | --- |
| `invalid_off_lattice_socket.json` | `C12_SOCKET_NOT_EXACT` |
| `invalid_c12_yaw_17.json` | `C12_YAW` |
| `invalid_sealed_door.json` | `APERTURE_BLOCKED` |
| `invalid_stair_capped.json` | `APERTURE_BLOCKED` |
| `invalid_elevator_between_floors.json` | `LANDING_HEIGHT` |
| `invalid_overlapping_foundation.json` | `OVERLAP` |
| `invalid_disconnected_rooms.json` | `DISCONNECTED_CIRCULATION` |
| `invalid_duplicate_instance.json` | `DUPLICATE_INSTANCE` |
| `invalid_hybrid_undeclared.json` | `SO3_BOUNDARY_UNDECLARED` |
| `invalid_geometry_interface.json` | `GEOMETRY_INTERFACE_MISMATCH` |

`sand3d/fixtures/urban/generate_fixtures.py` deterministically regenerates the
catalog, JSON fixtures, and two tiny interface-only GLBs. These are gate
fixtures, not production building meshes or visual delivery assets.

## 10. Explicit limits

This gate proves the declared recipe and selected shipped interface points. It
does not provide:

- arbitrary non-convex footprint booleans or whole-mesh equivalence;
- automatic extraction of solid blockers from every GLB triangle;
- character/capsule traversal, vehicle traversal, stair-step collision, or
  headroom sampling beyond the declared clear boxes;
- articulated door/leaf sweep simulation, physics reload, mass checks, or joint
  limit/drive validation;
- arbitrary terrain conformance, render review, or Khronos validation;
- exact arithmetic for free SO(3) outer transforms.

Those checks remain separate scene, geometry, runtime, and preview
responsibilities. The gate does not weaken or replace the legacy per-piece C12
checks.
