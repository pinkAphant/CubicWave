# KHR Extensions for Moving Parts — Verified Research (doors, hinged leaves, sliding gates)

**Research question.** Which Khronos glTF 2.0 extensions can tag and animate moving parts
(door leaves, hinged parts, sliding gates); what is the exact status and JSON shape of each;
and what do core glTF 2.0 animation and extension-usage rules require?

**Method.** Primary sources only: the `KhronosGroup/glTF` repository (spec sources on branch
`main`, extension specs and JSON schemas), the official glTF 2.0 Extension Registry, and
official Khronos sample/test asset repositories. Every URL below was fetched on **2026-11-20**
from branch `main`; quotes are verbatim; line numbers refer to the file as fetched on that
date (they can drift — section names are the stable anchors). Anything not verifiable from
these sources is marked **unknown**. Verification was done with `curl` against
`raw.githubusercontent.com/KhronosGroup/glTF/main/...` and the GitHub contents API, plus a
local parse of the official `eventOnSelect.glb` JSON chunk (see §3.4).

**Context.** The current glTF version is 2.0 (published maintenance revision 2.0.1), per the
Khronos glTF Registry landing page: https://registry.khronos.org/glTF/ — no glTF 3.0 exists
in that registry as of 2026-11-20. The AsciiDoc source of the 2.0 spec lives in
`KhronosGroup/glTF` under `specification/2.0/` (confirmed by direct listing).

## Summary

| Extension | Exists? | Status (registry, 2026-11-20) | What it adds |
|---|---|---|---|
| KHR_node_hoverability | yes | **Ratified** | per-node optional boolean `hoverable` (default `true`) |
| KHR_node_selectability | yes | **Ratified** | per-node optional boolean `selectable` (default `true`) |
| KHR_interactivity | yes | **Ratified** | behavior graphs: pointer events, animation control, math/flow ops |
| KHR_animation_pointer | yes | **Ratified** | animate any Object-Model property via JSON pointer |
| KHR_metadata | **no** | — | does not exist in the glTF 2.0 registry |

Registry (single source listing all statuses):
https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md — "glTF 2.0 Extension
Registry", section "Ratified Khronos Extensions" (fetched 2026-11-20).

---

## 1. KHR_node_hoverability

**Status: exists, ratified.** The extension README states verbatim: *"Status — Complete,
Ratified by the Khronos Group"* and *"Dependencies — Written against the glTF 2.0 spec."*
It is listed under "Ratified Khronos Extensions" in the registry (URL above). Contributors:
Dwight Rodgers (Adobe), Peter Martin (Adobe), Emmett Lalish (Google), Alexey Knyazev.
Copyright notice in the spec is 2026; the ratification date itself is not stated in the spec
or registry (**unknown**).

**Exact node-level JSON shape.** The extension object is added to elements of the `nodes`
array and contains a single optional boolean:

```json
{
  "nodes": [
    {
      "children": [1],
      "mesh": 0,
      "extensions": {
        "KHR_node_hoverability": { "hoverable": false }
      }
    },
    { "mesh": 1 }
  ]
}
```

Source README, "Extending Nodes" (verbatim): *"The `KHR_node_hoverability` extension object
is added to the objects within the `nodes` array. The extension object contains a single
boolean `hoverable` property."* Property table: `hoverable` — type `boolean` — *"No, default:
`true`"* (not required).

JSON Schema (verbatim, `node.KHR_node_hoverability.schema.json`):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "KHR_node_hoverability glTF Node Extension",
  "type": "object",
  "description": "glTF extension that defines node's hoverability.",
  "allOf": [ { "$ref": "glTFProperty.schema.json" } ],
  "properties": {
    "hoverable": {
      "type": "boolean",
      "description": "Specifies whether the node is hoverable.",
      "default": true,
      "gltf_detailedDescription": "Specifies whether the node is hoverable. A value of false means that the node and all its children do not respond to hover actions."
    }
  }
}
```

**Semantics (README, verbatim quotes).**
- *"A value of `false` causes all nodes below in the hierarchy to be omitted from 'hover'
  actions, even any nodes below that have a value of `true`."* (i.e. `false` is inherited
  downward and cannot be re-enabled by descendants).
- The value is *"mutable through JSON pointers as defined in the glTF 2.0 Asset Object
  Model"*: pointer template `/nodes/{}/extensions/KHR_node_hoverability/hoverable` (`bool`)
  — so it can be animated with `KHR_animation_pointer` and driven by `KHR_interactivity`.
- README: *"It is intended for use in conjunction with `KHR_animation_pointer` and/or
  `KHR_interactivity` extensions, although it may be used independently."*
- With `KHR_interactivity`, it defines operations `event/onHoverIn` and `event/onHoverOut`
  (configuration `nodeIndex`; outputs `hoveredNode`, `controllerIndex`, `event`; flow `out`).
- Without `KHR_interactivity`: *"the result of a 'hover' action on a given object is left up
  to the implementation."*

**Sources (accessed 2026-11-20)**
- Spec: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_hoverability/README.md
- Schema: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_hoverability/schema/node.KHR_node_hoverability.schema.json
- Registry entry: https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md

---

## 2. KHR_node_selectability

**Status: exists, ratified.** README states verbatim: *"Status — Complete, Ratified by the
Khronos Group"*, *"Written against the glTF 2.0 spec."* Same contributors as §1. Copyright
2026; ratification date not stated (**unknown**). Listed under "Ratified Khronos Extensions"
in the registry.

**Exact node-level JSON shape.** Identical pattern, property `selectable`:

```json
{
  "nodes": [
    {
      "children": [1],
      "mesh": 0,
      "extensions": {
        "KHR_node_selectability": { "selectable": false }
      }
    },
    { "mesh": 1 }
  ]
}
```

README, "Extending Nodes" (verbatim): *"The `KHR_node_selectability` extension object is
added to the objects within the `nodes` array. The extension object contains a single boolean
`selectable` property."* Property table: `selectable` — `boolean` — *"No, default: `true`"*.

JSON Schema (verbatim, `node.KHR_node_selectability.schema.json`):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "KHR_node_selectability glTF Node Extension",
  "type": "object",
  "description": "glTF extension that defines node's selectability.",
  "allOf": [ { "$ref": "glTFProperty.schema.json" } ],
  "properties": {
    "selectable": {
      "type": "boolean",
      "description": "Specifies whether the node is selectable.",
      "default": true,
      "gltf_detailedDescription": "Specifies whether the node is selectable. A value of false means that the node and all its children do not respond to select actions."
    }
  }
}
```

**Semantics.**
- `false` disables selection for the node and its whole subtree, even if a descendant says
  `true` (README, same wording as §1).
- Pointer template: `/nodes/{}/extensions/KHR_node_selectability/selectable` (`bool`) —
  animatable / controllable.
- With `KHR_interactivity` it defines operation `event/onSelect`: configuration
  `int nodeIndex`; output values `ref selectedNode`, `int controllerIndex`,
  `float3 selectionPoint` (ray/geometry intersection in global space),
  `float3 selectionRayOrigin`, `ref event`; output flow socket `out`. Events bubble up from
  the lowest intersected node until a node with an `event/onSelect` handler is found.
- *"Unless used in conjunction with `KHR_interactivity`, the result of a 'select' action on a
  given object is left up to the implementation."*
- Cross-extension rule (both READMEs): *"If an implementation supports both
  `KHR_node_selectability` and `KHR_node_hoverability` extensions, it **MUST** use the same
  object testing conditions for all events defined in these extensions."*

**Sources (accessed 2026-11-20)**
- Spec: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_selectability/README.md
- Schema: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_selectability/schema/node.KHR_node_selectability.schema.json
- Registry entry: https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md

---

## 3. KHR_interactivity

**Status: exists, ratified.** The specification states verbatim: *"Status — Complete,
Ratified by the Khronos Group"* (Specification.adoc, section "Status", line 69 ff.) and
*"Dependencies — Written against the glTF 2.0 spec."* The registry links it under "Ratified
Khronos Extensions" directly to this file. Copyright 2026; ratification date not stated
(**unknown**).

Spec: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_interactivity/Specification.adoc
Schemas: https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_interactivity/schema

### 3.1 Top-level JSON shape

Spec, section "General" (line ~4890, verbatim): *"A `KHR_interactivity` extension object is
added to the root-level `extensions` property. It contains an array of behavior graphs
(named `graphs`) each element of which is a JSON object containing five arrays corresponding
to five interactivity concepts: `types`, `variables`, `events`, `declarations`, and `nodes`,
and an optional `graph` property that selects the default graph to use."*

```json
{
  "asset": { "version": "2.0" },
  "extensionsUsed": [ "KHR_interactivity" ],
  "extensions": {
    "KHR_interactivity": {
      "graphs": [
        {
          "types":      [ { "signature": "float" }, { "signature": "int" } ],
          "variables":  [ ],
          "events":     [ ],
          "declarations": [ ],
          "nodes":      [ ]
        }
      ],
      "graph": 0
    }
  }
}
```

Schema (`glTF.KHR_interactivity.schema.json`, verbatim essentials): properties `graph`
(glTFid, default 0) and `graphs` (array of `graph.schema.json`, minItems 1);
`"required": [ "graphs" ]`. Empty arrays MUST be omitted from JSON (spec, "General").
If the selected graph or the extension object is invalid, *"implementations **MAY** treat
the asset as not having interactivity at all"* (spec, "General").

### 3.2 Declarations and nodes (the parts needed for select → play)

- `declarations[i] = { "op": <operation>, "extension": <name>?, "inputValueSockets"?,
  "outputValueSockets"? }`. Spec: if the operation is not defined by the interactivity spec
  itself, `extension` MUST name the defining extension and the socket objects MUST be listed.
- The spec's own example for `event/onSelect` (verbatim, section "Declarations"):

```json
"types": [
  { "signature": "ref" },
  { "signature": "int" },
  { "signature": "float3" }
],
"declarations": [
  {
    "op": "event/onSelect",
    "extension": "KHR_node_selectability",
    "outputValueSockets": {
      "selectedNode":       { "type": 0 },
      "controllerIndex":    { "type": 1 },
      "selectionPoint":     { "type": 2 },
      "selectionRayOrigin": { "type": 2 },
      "event":              { "type": 0 }
    }
  }
]
```

- `nodes[i] = { "declaration": <index>, "configuration"?, "values"?, "flows"? }`.
  - `values`: per-socket sources — inline constant `{ "type": T, "value": [ ... ] }`, or a
    socket reference `{ "node": N, "socket": "id" }` (socket defaults to `"value"`).
  - `flows`: output-flow connections `{ "node": N, "socket": "in" }` (socket defaults to
    `"in"`); *"If the specified input flow socket does not exist in the referenced
    interactivity node, the output flow socket of the current interactivity node is
    unconnected and activating it **MUST** have no effect."*

### 3.3 The `animation/start` operation (verbatim from spec, "Animation Control Operations")

| | |
|---|---|
| Operation | `animation/start` — Start playing an animation |
| Input flow sockets | `in` — The entry flow into this operation |
| Input value sockets | `ref animation` — Animation reference; `float startTime` — Start time in seconds; `float endTime` — End time in seconds; `float speed` — Speed multiplier |
| Output flow sockets | `out` — activated if the input values are valid; `err` — activated if any input value is invalid; `done` — activated after the animation ends |

Authoring tip from the spec: setting `endTime` to the animation's
`/animations/{}/extensions/KHR_interactivity/maxTime` plays it to completion; positive
infinity loops forward.

The spec's own verbatim example of wiring an event to `animation/start` (section "Nodes",
"Output Flow Socket Pointers"): `event/onStart` → `flow/setDelay` → `animation/start`, with
`"endTime": { "node": 2 }` read from a `math/Inf` node:

```json
"types": [
  { "signature": "float" },
  { "signature": "int" }
],
"declarations": [
  { "op": "event/onStart" },
  { "op": "flow/setDelay" },
  { "op": "math/Inf" },
  { "op": "animation/start" }
],
"nodes": [
  {
    "declaration": 0,
    "flows": { "out": { "node": 1, "socket": "in" } }
  },
  {
    "declaration": 1,
    "values": { "duration": { "type": 0, "value": [ 5 ] } },
    "flows": { "out": { "node": 3 } }
  },
  { "declaration": 2 },
  {
    "declaration": 3,
    "values": {
      "animation": { "type": 1 },
      "startTime": { "type": 0, "value": [ 0 ] },
      "endTime": { "node": 2 },
      "speed": { "type": 0, "value": [ 1 ] }
    }
  }
]
```

### 3.4 Official test asset: `eventOnSelect.glb` (verified by parsing the file)

Repository of official interactivity samples/tests:
https://github.com/KhronosGroup/glTF-Test-Assets-Interactivity
The GLB `Tests/Interactivity/UserInteractions/eventOnSelect/glTF-Binary/eventOnSelect.glb`
was downloaded and its JSON chunk parsed on 2026-11-20. Extracted verbatim:

- `extensionsUsed: ["KHR_materials_unlit", "KHR_texture_transform", "KHR_node_selectability",
  "KHR_interactivity"]`; `extensionsRequired: ["KHR_materials_unlit"]` — i.e. both node-tag
  and interactivity extensions are shipped as **optional** (see §7).
- Node-level tags on real nodes: `"extensions": { "KHR_node_selectability": { "selectable": false } }`.
- The `event/onSelect` declaration exactly as in §3.2 (with `extension:
  "KHR_node_selectability"` and the five output sockets), and a graph node using it:

```json
{
  "declaration": 1,
  "configuration": { "nodeIndex": { "value": [ 3 ] } },
  "flows": { "out": { "node": 78, "socket": "in" } }
}
```

- Test description (from the repo's `eventOnSelect.md`): *"KHR_node_selectability /
  event/onSelect. Select the LEFT cube (must fire event/onSelect). Do NOT select the MIDDLE
  cube (selectable=false) or the small cube on top of the RIGHT cube (inherited
  selectable=false)…"* — confirming the subtree-inheritance semantics of §2.
- Official tests for animation control exist under
  `Tests/Interactivity/animation/` (`start`, `start_playback_modes`, `state`, `stop`,
  `stopAt`, …). No single official sample combines `event/onSelect` **and**
  `animation/start` in one asset was found in that repository (checked by listing on
  2026-11-20) — **unknown / not present**; the combined example below is assembled.

### 3.5 Minimal "on select, play animation" (assembled — every fragment cited)

Assembled from §3.2 + §3.3 + §3.4; **not** an official sample. Plays `animations[0]`
(0 → 1 s, speed 1) when the user selects glTF node 0 (the door leaf):

```json
{
  "asset": { "version": "2.0" },
  "scene": 0,
  "extensionsUsed": [ "KHR_interactivity", "KHR_node_selectability" ],
  "animations": [
    {
      "channels": [
        { "sampler": 0, "target": { "node": 0, "path": "rotation" } }
      ],
      "samplers": [
        { "input": 0, "interpolation": "LINEAR", "output": 1 }
      ]
    }
  ],
  "extensions": {
    "KHR_interactivity": {
      "graph": 0,
      "graphs": [
        {
          "types": [
            { "signature": "ref" },
            { "signature": "int" },
            { "signature": "float3" },
            { "signature": "float" }
          ],
          "declarations": [
            {
              "op": "event/onSelect",
              "extension": "KHR_node_selectability",
              "outputValueSockets": {
                "selectedNode":       { "type": 0 },
                "controllerIndex":    { "type": 1 },
                "selectionPoint":     { "type": 2 },
                "selectionRayOrigin": { "type": 2 },
                "event":              { "type": 0 }
              }
            },
            { "op": "animation/start" }
          ],
          "nodes": [
            {
              "declaration": 0,
              "configuration": { "nodeIndex": { "value": [ 0 ] } },
              "flows": { "out": { "node": 1, "socket": "in" } }
            },
            {
              "declaration": 1,
              "values": {
                "animation": { "type": 1, "value": [ 0 ] },
                "startTime": { "type": 3, "value": [ 0 ] },
                "endTime":   { "type": 3, "value": [ 1 ] },
                "speed":     { "type": 3, "value": [ 1 ] }
              }
            }
          ]
        }
      ]
    }
  }
}
```

---

## 4. KHR_animation_pointer

**Status: exists, ratified.** README states verbatim: *"Status — Complete, Ratified by the
Khronos Group"*; *"Dependencies — Written against the glTF 2.0 spec."* Copyright 2024; listed
under "Ratified Khronos Extensions" in the registry. Ratification date not stated
(**unknown**).

Source: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_animation_pointer/README.md
Schema: https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_animation_pointer/schema/animation.channel.target.KHR_animation_pointer.schema.json

**Purpose (README, verbatim).** *"The base glTF 2.0 specification supports animating only
node transformation or morph target weights. With this extension, an animation can target
any mutable property in a glTF asset, such as material factors or camera field of view."*
Properties are addressed by JSON Pointer (RFC 6901) per the glTF 2.0 Asset Object Model:
https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/ObjectModel.adoc — which
lists e.g. `/nodes/{}/rotation` → `float4`.

**Exact usage.** Channel target: `path` MUST be `"pointer"`; the pointer string lives in the
extension object; `node` MUST NOT be set:

```json
"animations": [
  {
    "channels": [
      {
        "sampler": 0,
        "target": {
          "path": "pointer",
          "extensions": {
            "KHR_animation_pointer": { "pointer": "/nodes/0/rotation" }
          }
        }
      }
    ],
    "samplers": [ { "input": 0, "interpolation": "LINEAR", "output": 1 } ]
  }
]
```

Schema (verbatim essentials): property `pointer` — `type: string`, `format: json-pointer`,
*"JSON pointer to the animated property. The animation channel path value **MUST** be
`pointer`."* — `"required": [ "pointer" ]`.

**Relevance to animating node rotation.** Not required: core channels already animate node
rotation (§6). The README's own "Node Rotation" example shows the equivalence of
`{"node": 0, "path": "rotation"}` and the pointer form above. Where it matters for moving
parts: animating properties core 2.0 cannot (material factors, camera FoV) **and extension
properties**, e.g. `/nodes/{}/extensions/KHR_node_hoverability/hoverable` — exactly the
combo the hoverability/selectability specs are "intended for use in conjunction with" (§1/§2).

Other verified rules: the output accessor MUST match the Object-Model data type (`float4` →
VEC4, `float` → SCALAR, …); samplers used with `int`/`bool` targets MUST use `STEP`
interpolation; the same property MUST NOT be targeted twice in one animation; properties in
`extras` MAY be targeted with application-specific semantics; *"Implementations not
supporting this extension will ignore animation channels with undefined `node` properties
according to the base glTF 2.0 specification."*

**Official samples (verified via their READMEs).**
- https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/AnimationPointerUVs —
  "This model tests UV transform animations with KHR_animation_pointer";
  `KHR_animation_pointer` is in `Extensions Used`, not in `Extensions Required`.
- https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/PotOfCoalsAnimationPointer —
  "Burnt copper pot … animated heat refraction"; `KHR_animation_pointer` in
  `Extensions Used` only.

---

## 5. KHR_metadata

**Does not exist.** Verified negatively on 2026-11-20 against the official registry and
repository:
- The glTF 2.0 Extension Registry
  (https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md) has no `KHR_metadata`
  in the "Ratified Khronos Extensions" list, the "In-progress Khronos and Multi-Vendor
  Extensions and Projects" table, the "Multi-Vendor Extensions" list, or the "Vendor
  Extensions" list.
- A direct listing of `extensions/2.0/Khronos/` (GitHub contents API) returns 27 extension
  folders, none named metadata.
- The `extensions/2.0/Archived/` folder contains only `KHR_materials_pbrSpecularGlossiness`,
  `KHR_techniques_webgl`, `KHR_xmp`.
- Web search surfaced no Khronos-owned `KHR_metadata` specification.

Therefore: **KHR_metadata cannot attach key-value tags to nodes — there is no such Khronos
extension as of 2026-11-20.** Anything asserting a `KHR_metadata` node object is asserting
an unregistered extension.

**Verified alternatives for node-level tags in glTF 2.0:**
- Core `extras` — allowed on every glTF object (including nodes) via
  `glTFProperty.schema.json`; `extras.schema.json` (verbatim): *"Application-specific data
  usually stored as a JSON object."*
  https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/schema/extras.schema.json
- `KHR_xmp_json_ld` — exists and is ratified (README: *"Status — Complete, Ratified by the
  Khronos Group"*); asset-level XMP/JSON-LD metadata. Its per-object shape was not verified
  here (**unknown**).
  https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_xmp_json_ld/README.md
- `EXT_structural_metadata` — not present in the current glTF 2.0 registry checked above
  (it historically addressed vertices/texels/features rather than node tags). Its current
  canonical home is outside the primary sources verified here — **unknown**.

---

## 6. Core glTF 2.0 animation (channels, samplers, STEP, accessor min/max)

Spec source (all quotes verbatim from the section "Animations"):
https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc

**Structure.** An animation is `"channels"` + `"samplers"`:
- `animation.channel.target` (schema `animation.channel.target.schema.json`): properties
  `node` (optional — *"When undefined, the target is defined by other means."*) and `path`
  (REQUIRED; one of `rotation`, `scale`, `translation`, `weights`, or a custom string for
  extensions such as `"pointer"`).
- `animation.sampler` (schema `animation.sampler.schema.json`): `"required": ["input",
  "output"]`; `interpolation` optional with `"default": "LINEAR"` and enum
  `LINEAR`/`STEP`/`CUBICSPLINE`.
- Animatable node properties (spec, "Channel Target"): *"If the node does not define the
  `matrix` property, its animatable properties include `"translation"`, `"rotation"`, and
  `"scale"`"*; `"weights"` additionally if the node's mesh has morph targets. *"If the
  target's `node` property is not defined, the animation channel is ignored unless animation
  channel target information is provided by other means, such as extensions."* Within one
  animation, all targets MUST be unique.

**Output accessor compatibility (spec table, "Channel Sampler").**

| `path` | Output accessor type | Component types | Notes |
|---|---|---|---|
| `translation` | `VEC3` | float32 | XYZ translation |
| `rotation` | `VEC4` | float32, snorm8, unorm8, snorm16, unorm16 | XYZW quaternion; *"quaternions provided by the output accessor **MUST** be unit within the margin of floating point precision"* |
| `scale` | `VEC3` | float32 | XYZ scale |
| `weights` | `SCALAR` | float32, snorm8, unorm8, snorm16, unorm16 | morph weights |

**Input accessor requirements (spec, "Input Accessor", verbatim).**
- *"The input accessor **MUST** have the `"SCALAR"` type and the _float32_ component type;
  the accessor **MUST** define its `min` and `max` properties."*
- *"Timestamp values **MUST** be non-negative and they **MUST** strictly increase."*
- *"Timestamp data provided by the input accessor **MUST NOT** contain infinite or NaN
  values."* The input accessor's buffer view MUST NOT define `byteStride` or `target`.

**min/max for output accessors.** The spec's "Output Accessor" subsection imposes no min/max
requirement (it constrains type/component compatibility and forbids infinite/NaN values).
Accessor `min`/`max` are optional in general (`accessor.schema.json`: *"Minimum/Maximum value
of each component as provided by the accessor."*). So: **required for animation input
accessors; not required for animation output accessors.**

**Interpolation semantics.**
- Modes: `"STEP"`, `"LINEAR"`, `"CUBICSPLINE"`; unspecified ⇒ `LINEAR`; `CUBICSPLINE`
  requires at least two input elements.
- STEP (spec, "Step Interpolation"): for `t_k < t_c < t_{k+1}`, the interpolated value is
  `v_t = v_k` — i.e. the value of the preceding keyframe is held until the next keyframe.
  Schema description (verbatim): *"Values between the keyframes are equal to the output of
  the last played keyframe."*
- LINEAR: linear interpolation; for `rotation`, spherical linear interpolation (slerp) with
  shortest-path sign handling.
- Outside keyframe range (spec, "Applying Animation Data"): before the first / after the
  last keyframe the property is clamped to the first / last keyframe value. The animation
  timeline runs from 0 to the maximum of the used samplers' input accessor `max` values.

Schemas: https://github.com/KhronosGroup/glTF/tree/main/specification/2.0/schema
(`animation.schema.json`, `animation.channel.schema.json`,
`animation.channel.target.schema.json`, `animation.sampler.schema.json`,
`accessor.schema.json`).

---

## 7. Optional tags: `extensionsUsed` without `extensionsRequired`

**Confirmed correct.** Spec, section "Specifying Extensions"
(https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc),
verbatim:
- *"All extensions used in a glTF asset **MUST** be listed in the top-level `extensionsUsed`
  array."*
- *"All glTF extensions required to load and/or render an asset **MUST** be listed in the
  top-level `extensionsRequired` array."*
- *"The set of extension names listed in the `extensionsRequired` array **MUST** be a subset
  of the extensions listed in the `extensionsUsed` array."*

Supporting facts, all primary-source:
- `glTF.schema.json`: `extensionsRequired` — *"Names of glTF extensions required to properly
  load the asset."* An extension absent from this array is, by this definition, not required
  to load the asset.
- Any glTF object MAY have an optional `extensions` property (spec, "Specifying Extensions");
  the core `extensions.schema.json` allows any extension names
  (`additionalProperties: { "type": "object" }`), so unrecognized extension objects do not
  invalidate the core JSON schema.
- Animation channels whose `target.node` is undefined are ignored by implementations without
  the targeting extension (§6 quote; repeated in the KHR_animation_pointer README).
- KHR_interactivity spec: invalid/absent interactivity *"implementations **MAY** treat the
  asset as not having interactivity at all"*.
- Official practice: the Khronos `eventOnSelect.glb` test asset (§3.4) ships
  `KHR_node_selectability` and `KHR_interactivity` in `extensionsUsed` only, with
  `extensionsRequired: ["KHR_materials_unlit"]`; both official KHR_animation_pointer samples
  list it under "Extensions Used" only.

**Conclusion:** listing the node tags in `extensionsUsed` and omitting `extensionsRequired`
is the spec-correct way to make them optional, and viewers that ignore them still load the
asset.

---

## 8. What this means for this kit (grounded in the above)

- `tools/anim.py:20-21, 94-96` emits exactly `{"hoverable": true}` /
  `{"selectable": true}`, and `tools/verify_kit.py:16-17, 43-44` asserts those shapes. Both
  match the ratified schemas (§1, §2): one optional boolean, default `true`. Note the
  semantic fine print: since the default is `true`, the tag only *changes* behavior when
  `false` (disabling the node and its subtree); as shipped it acts as an explicit,
  ratified-name marker that a node is an interactive moving part.
- Door-leaf rotation needs **no extension**: core channel `path: "rotation"`, VEC4
  unit-quaternion output accessor, STEP for snap poses / LINEAR (slerp) for smooth swing
  (§6). Animation **input** accessors must carry `min`/`max` (§6).
- "Select to open the door" is expressible with ratified extensions only:
  KHR_node_selectability (tag) + KHR_interactivity (`event/onSelect` → `animation/start`)
  (§2, §3), with both listed in `extensionsUsed` only (§7).
- KHR_animation_pointer is not needed for rotation, but is the ratified path for animating
  the tag itself (e.g. disabling `hoverable` while a door is in motion) (§1, §4).
- Arbitrary key-value node metadata ("part id", "swing axis", …) has no ratified KHR
  metadata extension; core `node.extras` is the verified mechanism (§5).

---

## 9. Select-toggle: custom variables + flow/branch (fetched 2026-11-21)

Re-fetch of source [6] (same URL as below) on **2026-11-21** to pin the three operations the
select-toggle needs. Line numbers refer to that fetch; section names are the stable anchors.

**Bare declarations rule** (section "Declarations", ~line 5128, verbatim): *"If the `extension`
property is undefined, the operation with all its value sockets is assumed to be provided by
this Specification and therefore `inputValueSockets` and `outputValueSockets` objects **MUST
NOT** be defined."* — so `flow/branch`, `variable/get`, `variable/set` declarations are bare
`{"op": ...}` objects; only `event/onSelect` (extension-defined) carries its socket catalog.

**flow/branch** (section "Branch", ~line 3287, table verbatim):

| | |
|---|---|
| Operation | `flow/branch` — Branch the execution flow based on a condition |
| Input flow sockets | `in` — The entry flow into this operation |
| Input value sockets | `bool condition` — Value selecting the branch taken |
| Output flow sockets | `true` — The flow to be activated if the `condition` input value is true; `false` — …if false |

Plus: *"The `condition` input value is evaluated on every execution."* and *"This operation
has no internal state."*

**variable/get** (section "Variable Get", ~line 3686, table verbatim): Configuration
`int variable` — "The custom variable index"; Output value sockets `T value` — "The custom
variable value", where *"The type `T` is determined by the referenced variable. The variable
index **MUST** be a non-negative integer less than the total number of custom variables"*.
No default configuration ("the whole graph is invalid and **MUST** be rejected" without one).

**variable/set** (section "Variable Set", ~line 3713): Configuration `int[] variables`; input
flow `in`; output flow `out` — *"The flow to be activated after the values are set"*. Input
value sockets are **generated from the configuration**: for each variable index `V`, a socket
with *"id `S`"* where `S` is the base-10 decimal string of `V` (no leading zeros), typed to
that variable's type. Verbatim spec example (~line 5481, sets variable 0 to 1.5 on start):

```json
"types": [ { "signature": "float" } ],
"variables": [ { "type": 0 } ],
"declarations": [ { "op": "event/onStart" }, { "op": "variable/set" } ],
"nodes": [
  { "declaration": 0, "flows": { "out": { "node": 1 } } },
  { "declaration": 1,
    "configuration": { "variables": { "value": [ 0 ] } },
    "values": { "0": { "type": 0, "value": [ 1.5 ] } } }
]
```

**The `variables` array** (section "Graph", ~line 4975, verbatim example): entries are
`{ "type": <index into types>, "value": [ <initial> ] }`; `type` is REQUIRED, `value`
optional (defaults per type — `bool` defaults to Boolean false). Socket references without an
explicit `socket` property default to `"value"` (~line 5308, verbatim: *"If the `socket`
property is undefined, the default socket id `\"value\"` is used implicitly."*). Configuration
type table (~line 5470): `bool` configuration/values are an *"Array of one boolean"* — JSON
`true`/`false`, not 0/1.

**Assembled toggle** (not an official sample — no combined onSelect+branch sample was found in
[14]; fragments all cited above): per moving part, one bool variable; select →
`flow/branch(condition ← variable/get)` → `false` arm `animation/start`(open) →
`variable/set`(true); `true` arm `animation/start`(close) → `variable/set`(false).
`tools/anim.py:add_select_to_toggle` emits exactly this; `tools/verify_kit.py` checks 14–16
encode the MUSTs above.

---

## Sources (all accessed 2026-11-20; source 6 re-fetched 2026-11-21 for §9)

1. glTF 2.0 Extension Registry — https://github.com/KhronosGroup/glTF/blob/main/extensions/README.md
2. KHR_node_hoverability spec — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_hoverability/README.md
3. KHR_node_hoverability schema — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_hoverability/schema/node.KHR_node_hoverability.schema.json
4. KHR_node_selectability spec — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_selectability/README.md
5. KHR_node_selectability schema — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_node_selectability/schema/node.KHR_node_selectability.schema.json
6. KHR_interactivity spec — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_interactivity/Specification.adoc
7. KHR_interactivity schema — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_interactivity/schema/glTF.KHR_interactivity.schema.json
8. KHR_animation_pointer spec — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_animation_pointer/README.md
9. KHR_animation_pointer schema — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_animation_pointer/schema/animation.channel.target.KHR_animation_pointer.schema.json
10. glTF 2.0 spec (AsciiDoc source) — https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc
11. glTF 2.0 core schemas — https://github.com/KhronosGroup/glTF/tree/main/specification/2.0/schema
12. glTF 2.0 Asset Object Model — https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/ObjectModel.adoc
13. Khronos glTF Registry landing — https://registry.khronos.org/glTF/
14. glTF-Test-Assets-Interactivity — https://github.com/KhronosGroup/glTF-Test-Assets-Interactivity
    (eventOnSelect test: `Tests/Interactivity/UserInteractions/eventOnSelect/`, GLB parsed locally)
15. Sample: AnimationPointerUVs — https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/AnimationPointerUVs
16. Sample: PotOfCoalsAnimationPointer — https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/PotOfCoalsAnimationPointer
17. KHR_xmp_json_ld spec — https://github.com/KhronosGroup/glTF/blob/main/extensions/2.0/Khronos/KHR_xmp_json_ld/README.md

## Unknown / not verified

- Ratification **dates** for KHR_node_hoverability, KHR_node_selectability,
  KHR_interactivity (specs only say "Complete, Ratified by the Khronos Group"; copyright
  years are 2026 for those three, 2024 for KHR_animation_pointer).
- No official single sample combining `event/onSelect` with `animation/start` was found; the
  §3.5 example is assembled from cited fragments.
- `KHR_xmp_json_ld` per-object JSON shape (only its status was needed here).
- Current canonical location of `EXT_structural_metadata` (absent from the glTF 2.0 registry
  checked on 2026-11-20).
- Which concrete viewers/engines implement hoverability/selectability/interactivity —
  out of scope for this research; not verified.
