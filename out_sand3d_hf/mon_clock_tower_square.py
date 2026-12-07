"""Hero town-square civic clock tower on a 6000x6000 mm C12 plinth (h=14800 mm)."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9A9B96")
MARBLE = ("marble", "#D4D2CC")
OAK = ("oak", "#8C5A32")
BRASS = ("brass", "#D8A84E")
COPPER = ("copper", "#4E8A78")
METAL = ("painted_metal", "#2A2E34")
DIAL = ("light", "#FFF6DC")


def build():
    parts = []
    # Base plinth (6000 x 6000 x 120 at z=0)
    plinth = s3d.at(s3d.material(s3d.box("tower_plinth", 6000, 6000, 120), *CONCRETE), z=0)
    parts.append(plinth)

    # Base storey (z=120..3600): 4 corner concrete piers framing archways
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"base_pier_{sx}_{sy}", 1200, 1200, 3480), *CONCRETE),
                    x=sx * 2000,
                    y=sy * 2000,
                    z=120,
                )
            )
    # Archway lintels on +X/-X/+Y and -Y
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_lintel_y_{sy}", 2800, 800, 800), *CONCRETE), y=sy * 2000, z=2800))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_lintel_x_{sx}", 800, 2800, 800), *CONCRETE), x=sx * 2000, z=2800))

    # Recessed stair-core closet on -Y with open doorway (1000 x 2200) & hinged oak door
    core_outer = s3d.at(s3d.material(s3d.box("stair_core_closet", 2800, 1400, 3480), *CONCRETE), y=-900, z=120)
    core_cut = s3d.at(s3d.box("stair_core_doorway", 1000, 600, 2200), y=-1500, z=120)
    stair_core = s3d.cut(core_outer, core_cut)
    parts.append(stair_core)

    maint_door = s3d.at(s3d.material(s3d.box("maintenance_door", 980, 60, 2172), *OAK), y=-1580, z=124)
    hinge_door = s3d.joint(
        "maintenance_door_hinge",
        maint_door,
        on=s3d.bbox(stair_core, "-Y-Z"),
        kind="revolute",
        axis="Z",
        range=(0, 105),
    )

    # Mid shaft (z=3600..9600): 4200x4200 hollow masonry shaft + pilasters + louver vents
    parts.append(s3d.at(s3d.material(s3d.box("mid_shaft_f", 4200, 400, 6000), *CONCRETE), y=-1900, z=3600))
    parts.append(s3d.at(s3d.material(s3d.box("mid_shaft_b", 4200, 400, 6000), *CONCRETE), y=1900, z=3600))
    parts.append(s3d.at(s3d.material(s3d.box("mid_shaft_l", 400, 3400, 6000), *CONCRETE), x=-1900, z=3600))
    parts.append(s3d.at(s3d.material(s3d.box("mid_shaft_r", 400, 3400, 6000), *CONCRETE), x=1900, z=3600))
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"pilaster_{sx}_{sy}", 420, 420, 5800), *MARBLE),
                    x=sx * 2000,
                    y=sy * 2000,
                    z=3700,
                )
            )
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_y_{sy}", 900, 80, 1400), *METAL), y=sy * 2120, z=6000))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_x_{sx}", 80, 900, 1400), *METAL), x=sx * 2120, z=6000))

    # Clock drum (z=9600..12000, built as 4 hollow perimeter walls)
    parts.append(s3d.at(s3d.material(s3d.box("clock_drum_f", 4400, 400, 2400), *CONCRETE), y=-2000, z=9600))
    parts.append(s3d.at(s3d.material(s3d.box("clock_drum_b", 4400, 400, 2400), *CONCRETE), y=2000, z=9600))
    parts.append(s3d.at(s3d.material(s3d.box("clock_drum_l", 400, 3600, 2400), *CONCRETE), x=-2000, z=9600))
    parts.append(s3d.at(s3d.material(s3d.box("clock_drum_r", 400, 3600, 2400), *CONCRETE), x=2000, z=9600))

    with s3d.facets(16):
        # -Y and +Y faces (drum spans y=-2200..+2200)
        for sy in (-1, 1):
            y_dial = -2180 if sy < 0 else 2260
            y_bez = -2184 if sy < 0 else 2284
            dial = s3d.at(s3d.material(s3d.cylinder(f"clock_dial_y_{sy}", 1600, 80), *DIAL), y=y_dial, z=10800, rx=90)
            bezel = s3d.at(s3d.material(s3d.tube(f"clock_bezel_y_{sy}", 1740, 1560, 100), *BRASS), y=y_bez, z=10800, rx=90)
            h_hand = s3d.at(s3d.material(s3d.box(f"hour_hand_y_{sy}", 80, 40, 520), *METAL), y=sy * 2245, z=10800, ry=-35)
            m_hand = s3d.at(s3d.material(s3d.box(f"min_hand_y_{sy}", 60, 40, 700), *METAL), y=sy * 2255, z=10800, ry=45)
            parts.extend([dial, bezel, h_hand, m_hand])
        # -X and +X faces (drum spans x=-2200..+2200)
        for sx in (-1, 1):
            x_dial = -2260 if sx < 0 else 2180
            x_bez = -2284 if sx < 0 else 2184
            dial = s3d.at(s3d.material(s3d.cylinder(f"clock_dial_x_{sx}", 1600, 80), *DIAL), x=x_dial, z=10800, ry=90)
            bezel = s3d.at(s3d.material(s3d.tube(f"clock_bezel_x_{sx}", 1740, 1560, 100), *BRASS), x=x_bez, z=10800, ry=90)
            h_hand = s3d.at(s3d.material(s3d.box(f"hour_hand_x_{sx}", 40, 80, 520), *METAL), x=sx * 2245, z=10800, rx=35)
            m_hand = s3d.at(s3d.material(s3d.box(f"min_hand_x_{sx}", 40, 60, 700), *METAL), x=sx * 2255, z=10800, rx=-45)
            parts.extend([dial, bezel, h_hand, m_hand])

    # Open belfry (z=12000..13400) + swinging brass bell
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"belfry_pillar_{sx}_{sy}", 500, 500, 1240), *MARBLE),
                    x=sx * 1600,
                    y=sy * 1600,
                    z=12000,
                )
            )
    cornice = s3d.at(s3d.material(s3d.box("belfry_cornice", 4200, 4200, 180), *CONCRETE), z=13220)
    parts.append(cornice)

    with s3d.facets(12):
        bell = s3d.at(s3d.material(s3d.cone("belfry_bell", 760, 780, d2=360), *BRASS), z=12460)
    hinge_bell = s3d.joint(
        "bell_swing",
        bell,
        on=s3d.bbox(cornice, "-Z"),
        kind="revolute",
        axis="X",
        range=(-35, 35),
    )

    # Copper-patina pyramid spire capped at z=14800
    with s3d.facets(4):
        spire = s3d.at(
            s3d.material(s3d.cone("copper_spire", 4600, 1400, d2=80), *COPPER),
            z=13400,
            rz=45,
        )
    parts.append(spire)

    return s3d.assembly("mon_clock_tower_square", *parts, hinge_door, hinge_bell)
