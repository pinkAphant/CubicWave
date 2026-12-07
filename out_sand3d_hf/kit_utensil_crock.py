"""Chunky countertop ceramic utensil crock holding 4 angled utensils."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E2DDD2")
TEAL = ("ceramic", "#3A6B6C")
BIRCH = ("birch", "#D5B17E")
OAK = ("oak", "#9A6A3A")
STEEL = ("brushed_steel", "#CBD0D6")
RED = ("plastic", "#C93B32")


def build():
    parts = []

    with s3d.facets(12):
        # Teal base band & cream ceramic crock hollowed with >=12 mm wall
        base_band = s3d.at(
            s3d.material(s3d.cylinder("crock_base_band", 146, 44), *TEAL),
            x=0,
            y=0,
            z=0,
        )
        outer_crock = s3d.at(
            s3d.material(s3d.cylinder("crock_body", 140, 130), *CERAMIC),
            x=0,
            y=0,
            z=40,
        )
        inner_cut = s3d.at(
            s3d.cylinder("crock_cavity", 112, 150),
            x=0,
            y=0,
            z=28,
        )
        crock = s3d.cut(outer_crock, inner_cut)
        parts.extend([base_band, crock])

    # 4 angled utensils resting on crock floor and leaning against rim (150x150x320)
    with s3d.facets(6):
        # 1. Birch mixing spoon
        spoon_handle = s3d.at(
            s3d.material(s3d.cylinder("birch_spoon_handle", 16, 240), *BIRCH),
            x=-16,
            y=-14,
            z=26,
            rx=6,
            ry=-8,
        )
        spoon_bowl = s3d.at(
            s3d.material(s3d.box("birch_spoon_bowl", 42, 8, 62), *BIRCH),
            x=-46,
            y=-38,
            z=256,
            rx=6,
            ry=-8,
        )
        parts.extend([spoon_handle, spoon_bowl])

        # 2. Oak slotted spatula
        spat_handle = s3d.at(
            s3d.material(s3d.box("oak_spatula_handle", 16, 16, 210), *OAK),
            x=16,
            y=-14,
            z=26,
            rx=6,
            ry=8,
        )
        spat_blade = s3d.at(
            s3d.material(s3d.box("oak_spatula_blade", 48, 8, 74), *OAK),
            x=44,
            y=-36,
            z=226,
            rx=6,
            ry=8,
        )
        parts.extend([spat_handle, spat_blade])

        # 3. Brushed steel ladle
        ladle_handle = s3d.at(
            s3d.material(s3d.cylinder("steel_ladle_handle", 12, 260), *STEEL),
            x=-12,
            y=16,
            z=26,
            rx=-6,
            ry=-6,
        )
        ladle_cup = s3d.at(
            s3d.material(s3d.cylinder("steel_ladle_cup", 46, 28), *STEEL),
            x=-36,
            y=38,
            z=268,
            rx=-6,
        )
        parts.extend([ladle_handle, ladle_cup])

        # 4. Red plastic whisk handle & wire loops
        whisk_handle = s3d.at(
            s3d.material(s3d.cylinder("whisk_handle", 20, 175), *RED),
            x=14,
            y=16,
            z=26,
            rx=-6,
            ry=6,
        )
        whisk_head = s3d.at(
            s3d.material(s3d.cone("whisk_head", 18, 120, d2=52), *STEEL),
            x=30,
            y=34,
            z=188,
            rx=-6,
            ry=6,
        )
        parts.extend([whisk_handle, whisk_head])

    return s3d.assembly("kit_utensil_crock", *parts)
