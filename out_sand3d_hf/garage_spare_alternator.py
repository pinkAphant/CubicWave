"""Lootable cast-aluminium car alternator with copper stator and drive pulley."""
import sand3d as s3d

ALUM = ("aluminium", "#C2C8CE")
COPPER = ("copper", "#B86836")
STEEL = ("steel", "#383E46")
BLACK = ("plastic", "#22252A")


def build():
    parts = []
    # Cast aluminium octagonal housing (d=145, l=130, facets(12)) seated on base cradle at z=0
    cradle = s3d.at(
        s3d.material(s3d.box("alternator_base_ear", 110, 120, 24), *ALUM),
        z=0,
    )
    parts.append(cradle)

    with s3d.facets(12):
        housing = s3d.at(
            s3d.material(s3d.cylinder("alternator_housing", 145, 130), *ALUM),
            y=50,
            z=90,
            rx=90,
        )
        # Internal copper stator band visible at center
        stator = s3d.at(
            s3d.material(s3d.cylinder("alternator_copper_stator", 150, 26), *COPPER),
            y=13,
            z=90,
            rx=90,
        )
        parts.extend([housing, stator])

    # Twin bolt-mounting ears reaching width 190 mm and top z=180 mm
    ear_left = s3d.at(
        s3d.material(s3d.box("alternator_mount_ear_l", 36, 36, 36), *ALUM),
        x=-77,
        y=-10,
        z=72,
    )
    ear_right = s3d.at(
        s3d.material(s3d.box("alternator_mount_ear_r", 36, 36, 36), *ALUM),
        x=77,
        y=-10,
        z=72,
    )
    ear_top = s3d.at(
        s3d.material(s3d.box("alternator_mount_ear_top", 34, 34, 24), *ALUM),
        y=-10,
        z=156,
    )
    parts.extend([ear_left, ear_right, ear_top])

    # Front ribbed dark-steel serpentine drive pulley (d=68) at -Y & black rear regulator cap at +Y (total Y=180)
    with s3d.facets(10):
        pulley = s3d.at(
            s3d.material(s3d.cylinder("alternator_drive_pulley", 68, 30), *STEEL),
            y=-80,
            z=90,
            rx=90,
        )
        reg_cap = s3d.at(
            s3d.material(s3d.cylinder("alternator_regulator_cap", 118, 22), *BLACK),
            y=70,
            z=90,
            rx=90,
        )
        parts.extend([pulley, reg_cap])

    return s3d.assembly("garage_spare_alternator", *parts)
