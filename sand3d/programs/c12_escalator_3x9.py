"""Exact C12 escalator: 3 m wide × 9 m long × 3 m floor rise.

The central walking incline is exactly 6000 mm long at 30 degrees, with a
3000√3 mm horizontal projection. The remaining horizontal length is split into
identical lower/upper landings. Static trimesh decks provide support; named
step nodes are visuals for the bounded runtime conveyor, not rigid-body steps.

Authoring uses +Y up after export via Sand3D's (x,y,z)->(x,z,-y) mapping. The
local path distance below runs from the lower comb at authored Y=+4500 to the
upper comb at authored Y=-4500, which is glTF +Z from lower to upper.
"""
import math
from pathlib import Path
import sys

import sand3d as s3d

WIDTH = 3000
LENGTH = 9000
RISE = 3000
SLOPE_LENGTH = 6000
ANGLE_DEG = 30
ANGLE = math.radians(ANGLE_DEG)
RUN = 3000 * math.sqrt(3)
LANDING = (LENGTH - RUN) / 2
PATH_LENGTH = 2 * LANDING + SLOPE_LENGTH
LOWER_DECK = 200
UPPER_DECK = LOWER_DECK + RISE
STEP_COUNT = 24
STEP_WIDTH = 2400
STEP_DEPTH = 300
STEP_THICKNESS = 20

STEEL = ("brushed_steel", "#34465b")
DARK = ("steel", "#182438")
GLASS = ("glass", "#76d9e8")
RUBBER = ("rubber", "#17202b")
STEP_METAL = ("brushed_steel", "#7b8b99")
SAFETY = ("light", "#ffc857")

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def _box(name, w, d, h, x=0, y=0, z=0, material=STEEL, **kwargs):
    ob = s3d.at(s3d.box(name, w, d, h), x=x, y=y, z=z)
    return s3d.material(ob, *material, **kwargs)


def _profile(name, points_yz, width, material, x=0):
    """Extrude a Y/Z profile across X without approximating its dimensions."""
    profile = s3d.poly([(z, y) for y, z in points_yz])
    ob = s3d.at(s3d.extrude(name, profile, width), ry=-90, x=x + width / 2)
    return s3d.material(ob, *material)


def author_y(horizontal_distance):
    return LENGTH / 2 - horizontal_distance


def deck_height(horizontal_distance):
    """Continuous walking surface, including the 20 mm tread/comb thickness."""
    d = min(LENGTH, max(0.0, horizontal_distance))
    if d <= LANDING:
        return LOWER_DECK + STEP_THICKNESS
    if d >= LANDING + RUN:
        return UPPER_DECK + STEP_THICKNESS
    return LOWER_DECK + STEP_THICKNESS + (d - LANDING) * RISE / RUN


def sample_path(distance):
    """Return (horizontal distance, walking-surface height, segment)."""
    s = min(PATH_LENGTH, max(0.0, distance))
    if s <= LANDING:
        return s, LOWER_DECK + STEP_THICKNESS, "lower"
    if s <= LANDING + SLOPE_LENGTH:
        slope_s = s - LANDING
        return (
            LANDING + slope_s * math.cos(ANGLE),
            LOWER_DECK + STEP_THICKNESS + slope_s * math.sin(ANGLE),
            "incline",
        )
    return LANDING + RUN + (s - LANDING - SLOPE_LENGTH), UPPER_DECK + STEP_THICKNESS, "upper"


def tread_bottom(horizontal_distance):
    """Keep the full horizontal tread above both the ramp and flat landings."""
    half = STEP_DEPTH / 2
    return max(
        deck_height(horizontal_distance - half),
        deck_height(horizontal_distance),
        deck_height(horizontal_distance + half),
    )


def _landing_parts(prefix, center_d, upper=False):
    deck_z = UPPER_DECK - 200 if upper else 0
    walking_z = UPPER_DECK if upper else LOWER_DECK
    y = author_y(center_d)
    parts = [_box(f"{prefix}_deck", WIDTH, LANDING, 200, y=y, z=deck_z, material=DARK)]
    surface_len = LANDING - 200
    surface_d = LENGTH - 200 - surface_len / 2 if upper else 200 + surface_len / 2
    parts.append(_box(f"{prefix}_walking_surface", STEP_WIDTH, surface_len, STEP_THICKNESS,
                      y=author_y(surface_d), z=walking_z, material=STEP_METAL))
    comb_d = LENGTH - 100 if upper else 100
    parts.append(_box(f"{prefix}_comb_plate", WIDTH - 400, 200, STEP_THICKNESS,
                      y=author_y(comb_d), z=walking_z, material=STEP_METAL))
    for side, sx in (("left", -1), ("right", 1)):
        parts.append(_box(f"{prefix}_{side}_glass", 60, LANDING, 900,
                          x=sx * 1460, y=y, z=walking_z + 100,
                          material=GLASS, opacity=0.42))
        parts.append(_box(f"{prefix}_{side}_handrail", 80, LANDING, 80,
                          x=sx * 1460, y=y, z=walking_z + 1060, material=RUBBER))
    return parts


def _incline_deck():
    return _profile(
        "escalator_incline_deck",
        [
            (RUN / 2, LOWER_DECK + STEP_THICKNESS),
            (-RUN / 2, UPPER_DECK + STEP_THICKNESS),
            (-RUN / 2, UPPER_DECK - 200),
            (RUN / 2, 0),
        ],
        WIDTH,
        DARK,
    )


def _balustrade_parts(prefix="escalator"):
    parts = []
    for side, sx in (("left", -1), ("right", 1)):
        panel = _profile(
            f"{prefix}_{side}_glass",
            [
                (RUN / 2, LOWER_DECK + 100),
                (-RUN / 2, UPPER_DECK + 100),
                (-RUN / 2, UPPER_DECK + 1000),
                (RUN / 2, LOWER_DECK + 1000),
            ],
            60,
            GLASS,
            x=sx * 1460,
        )
        # Material opacity is set after the profile helper retains a simple preset.
        s3d.material(panel, *GLASS, opacity=0.42)
        parts.append(panel)
        handrail = _profile(
            f"{prefix}_{side}_handrail",
            [
                (RUN / 2, LOWER_DECK + 1060),
                (-RUN / 2, UPPER_DECK + 1060),
                (-RUN / 2, UPPER_DECK + 1140),
                (RUN / 2, LOWER_DECK + 1140),
            ],
            80,
            RUBBER,
            x=sx * 1460,
        )
        parts.append(handrail)
    return parts


def build():
    parts = [_incline_deck()]
    parts += _landing_parts("escalator_lower", LANDING / 2, upper=False)
    parts += _landing_parts("escalator_upper", LENGTH - LANDING / 2, upper=True)
    parts += _balustrade_parts()

    for i in range(STEP_COUNT):
        s = (i + 0.5) * PATH_LENGTH / STEP_COUNT
        d, _deck_z, _segment = sample_path(s)
        parts.append(_box(
            f"escalator_step_{i:02d}",
            STEP_WIDTH,
            STEP_DEPTH,
            STEP_THICKNESS,
            y=author_y(d),
            z=tread_bottom(d),
            material=STEP_METAL,
        ))

    parts.append(_box("escalator_direction_up", 100, 60, 140,
                      x=1320, y=author_y(300), z=1050, material=SAFETY, emission=0.8))
    parts.append(_box("escalator_direction_down", 100, 60, 140,
                      x=-1320, y=author_y(LENGTH - 300), z=4050,
                      material=SAFETY, emission=0.8))
    return s3d.assembly("c12_escalator_3x9", *parts)


def build_landing(name="c12_escalator_3x9_landing", upper=False):
    # Standalone landing variant, seated on its own structural underside.
    parts = [_box("landing_deck", WIDTH, LANDING, 200, material=DARK)]
    parts.append(_box("landing_walking_surface", STEP_WIDTH, LANDING - 200, STEP_THICKNESS,
                      y=100, z=LOWER_DECK, material=STEP_METAL))
    parts.append(_box("landing_comb_plate", WIDTH - 400, 200, STEP_THICKNESS,
                      y=-LANDING / 2 + 100, z=LOWER_DECK, material=STEP_METAL))
    for side, sx in (("left", -1), ("right", 1)):
        parts.append(_box(f"landing_{side}_glass", 60, LANDING, 900,
                          x=sx * 1460, z=LOWER_DECK + 100, material=GLASS, opacity=0.42))
        parts.append(_box(f"landing_{side}_handrail", 80, LANDING, 80,
                          x=sx * 1460, z=LOWER_DECK + 1060, material=RUBBER))
    return s3d.assembly(name, *parts)


def build_balustrade():
    return s3d.assembly(
        "c12_escalator_3x9_balustrade",
        _incline_deck(),
        *_balustrade_parts("balustrade"),
    )


STEP_NODES = [f"escalator_step_{i:02d}" for i in range(STEP_COUNT)]
PIECE_META = {
    "colliderMode": "trimesh",
    "no_collider": STEP_NODES,
    "roles": {
        "escalator_incline_deck": "escalator_conveyor_surface",
        "escalator_lower_comb_plate": "escalator_comb_plate",
        "escalator_upper_comb_plate": "escalator_comb_plate",
        "escalator_direction_up": "escalator_direction_control",
        "escalator_direction_down": "escalator_direction_control",
    },
    "scene_extras": {
        "c12Escalator": {
            "schema": 1,
            "widthM": 3,
            "horizontalLengthM": 9,
            "riseM": 3,
            "angleDegrees": 30,
            "inclineSlopeLengthM": 6,
            "inclineHorizontalRunExact": "3000*sqrt(3) mm",
            "landingLengthExact": "(9000-3000*sqrt(3))/2 mm",
            "landingLengthM": LANDING / 1000,
            "conveyorPathLengthM": PATH_LENGTH / 1000,
            "lowerDeckY": LOWER_DECK / 1000,
            "upperDeckY": UPPER_DECK / 1000,
            "stepVisuals": STEP_NODES,
            "stepColliderPolicy": "static-deck-trimesh; visual-steps-no-collider",
        }
    },
}

VARIANT_PIECE_META = {"colliderMode": "trimesh"}


if __name__ == "__main__":
    from export_khr import export_piece

    s3d.empty_scene()
    obj = build()
    s3d.at(obj, z=0)
    export_piece(obj, "delivery/escalator/c12_escalator_3x9.glb", meta=PIECE_META)
