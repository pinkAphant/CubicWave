"""Chunky standalone VR headset resting at z=0."""
import sand3d as s3d

VISOR = ("glossy_plastic", "#ECEEF2")
GLASS = ("glass", "#1A2029")
FOAM = ("foam", "#24262A")
FABRIC = ("fabric", "#383C42")


def build():
    # Front visor block (210 x 84 x 96)
    visor = s3d.at(
        s3d.material(s3d.box("visor_front", 210, 84, 96), *VISOR),
        y=-72,
        z=10,
    )

    # Dark glass tracking camera bezel on front
    bezel = s3d.at(
        s3d.material(s3d.box("camera_bezel", 186, 12, 68), *GLASS),
        y=-114,
        z=24,
    )

    # Thick black foam facial interface cushion
    cushion = s3d.at(
        s3d.material(s3d.box("facial_cushion", 184, 30, 86), *FOAM),
        y=-18,
        z=14,
    )

    # Rigid white halo headstrap arms + rear cradle touching z=0
    strap_l = s3d.at(
        s3d.material(s3d.box("strap_arm_l", 16, 180, 26), *VISOR),
        x=-94,
        y=22,
        z=42,
        rx=-14,
    )
    strap_r = s3d.at(
        s3d.material(s3d.box("strap_arm_r", 16, 180, 26), *VISOR),
        x=94,
        y=22,
        z=42,
        rx=-14,
    )
    strap_rear = s3d.at(
        s3d.material(s3d.box("strap_rear", 210, 24, 38), *VISOR),
        y=108,
        z=0,
    )

    # Top fabric band (top at z=114)
    top_band = s3d.at(
        s3d.material(s3d.box("top_fabric_band", 36, 168, 12), *FABRIC),
        y=10,
        z=102,
    )

    return s3d.assembly(
        "tech_vr_headset",
        visor,
        bezel,
        cushion,
        strap_l,
        strap_r,
        strap_rear,
        top_band,
    )
