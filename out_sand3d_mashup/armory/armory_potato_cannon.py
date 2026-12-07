"""Stylized backyard wasteland PVC potato cannon game prop with piezo igniter."""
import sand3d as s3d

PVC_WHITE = ("plastic", "#ECEFF2")
PVC_GRAY = ("plastic", "#9AA3AD")
DUCT_TAPE = ("fabric", "#6C747E")
RED_BUTTON = ("plastic", "#E0382B")
YELLOW_STRIPE = ("painted_metal", "#F2C424")
SPUD = ("oak", "#B8844A")
RUBBER = ("rubber", "#22262B")


def build():
    parts = []

    # Rear igniter pistol grip + forward duct-taped grip seated squarely at z=0
    grip_base = s3d.at(
        s3d.material(s3d.box("spud_grip_base", 34, 46, 12), *RUBBER),
        y=160,
        z=0,
    )
    grip = s3d.at(
        s3d.material(s3d.box("spud_igniter_grip", 32, 40, 88), *RUBBER),
        y=156,
        z=10,
        rx=-10,
    )
    fore_grip_base = s3d.at(
        s3d.material(s3d.box("spud_foregrip_base", 32, 40, 12), *DUCT_TAPE),
        y=-120,
        z=0,
    )
    fore_grip = s3d.at(
        s3d.material(s3d.box("spud_foregrip", 30, 36, 98), *DUCT_TAPE),
        y=-120,
        z=10,
    )
    parts.extend([grip_base, grip, fore_grip_base, fore_grip])

    # Oversized white PVC combustion chamber + threaded rear cleanout cap + reducer collar
    with s3d.facets(12):
        chamber = s3d.at(
            s3d.material(s3d.cylinder("spud_pvc_chamber", 112, 310), *PVC_WHITE),
            y=300,
            z=146,
            rx=90,
        )
        cleanout_ring = s3d.at(
            s3d.material(s3d.cylinder("spud_cleanout_collar", 122, 34), *PVC_GRAY),
            y=306,
            z=146,
            rx=-90,
        )
        reducer = s3d.at(
            s3d.material(s3d.cone("spud_reducer_coupler", 116, 68, d2=64), *PVC_GRAY),
            y=-6,
            z=146,
            rx=90,
        )
        # Long schedule-40 PVC launch barrel + warning stripe + foam spud peeking at muzzle
        barrel = s3d.at(
            s3d.material(s3d.tube("spud_pvc_barrel", 62, 50, 440), *PVC_WHITE),
            y=-70,
            z=146,
            rx=90,
        )
        tape_band_1 = s3d.at(
            s3d.material(s3d.cylinder("spud_duct_tape_rear", 116, 48), *DUCT_TAPE),
            y=184,
            z=146,
            rx=90,
        )
        tape_band_2 = s3d.at(
            s3d.material(s3d.cylinder("spud_duct_tape_front", 68, 44), *DUCT_TAPE),
            y=-98,
            z=146,
            rx=90,
        )
        warn_band = s3d.at(
            s3d.material(s3d.cylinder("spud_warning_band", 65, 28), *YELLOW_STRIPE),
            y=-450,
            z=146,
            rx=90,
        )
        spud_nose = s3d.at(
            s3d.material(s3d.sphere("spud_projectile_nose", 46), *SPUD),
            y=-508,
            z=146,
        )
    cleanout_lug = s3d.at(
        s3d.material(s3d.box("spud_cleanout_lug", 38, 22, 38), *PVC_WHITE),
        y=346,
        z=127,
    )
    parts.extend([
        chamber,
        cleanout_ring,
        cleanout_lug,
        reducer,
        barrel,
        tape_band_1,
        tape_band_2,
        warn_band,
        spud_nose,
    ])

    # Side-mounted piezo spark igniter box + pressable red button on prismatic joint
    igniter_box = s3d.at(
        s3d.material(s3d.box("spud_igniter_box", 24, 58, 42), *RUBBER),
        x=-58,
        y=160,
        z=126,
    )
    with s3d.facets(8):
        igniter_btn = s3d.at(
            s3d.material(s3d.cylinder("spud_igniter_button", 22, 18), *RED_BUTTON),
            x=-84,
            y=160,
            z=147,
            ry=90,
        )
    parts.append(igniter_box)
    parts.append(
        s3d.joint(
            "igniter_press",
            igniter_btn,
            on=s3d.bbox(igniter_box, "-X"),
            kind="prismatic",
            axis="+X",
            range=(0, 10),
        )
    )

    return s3d.assembly("armory_potato_cannon", *parts)
