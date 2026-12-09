"""Armored supply-drop chute hopper with codelock seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
FLAP = ("painted_metal", "#8C4228")
LED = ("light", "#FF3B30")
KEYPAD = ("plastic", "#23262A")


def build():
    parts = []
    # Four bolted legs at z=0
    with s3d.facets(8):
        for lx in (-340, 340):
            for ly in (-340, 340):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"chute_leg_{lx}_{ly}", 48, 420), *STEEL), x=lx, y=ly, z=0))

    # Angled steel hopper chute (open-top box)
    hopper_outer = s3d.at(s3d.material(s3d.box("hopper_chute", 760, 760, 480), *STEEL), z=420)
    hopper_cut = s3d.at(s3d.box("hopper_cut", 680, 680, 420), z=480)
    parts.append(s3d.cut(hopper_outer, hopper_cut))

    # Top counterweighted drop flap on revolute hinge
    flap_plate = s3d.at(s3d.material(s3d.box("drop_flap_plate", 780, 780, 36), *FLAP), z=900)
    flap_weight = s3d.at(s3d.material(s3d.box("drop_flap_weight", 220, 120, 120), *STEEL), y=320, z=936)
    flap_grp = s3d.group("chute_flap_group", flap_plate, flap_weight)
    s3d.joint("chute_flap_hinge", flap_grp, on=s3d.bbox(hopper_outer, "+Y+Z"), kind="revolute", axis="X", range=(0, 75))
    parts.append(flap_grp)

    # Keypad lock on front face
    parts.append(s3d.at(s3d.material(s3d.box("chute_codelock", 140, 48, 180), *KEYPAD), y=-400, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("chute_led", 48, 16, 24), *LED), y=-422, z=750))

    return s3d.assembly("codelock_hatch_chute_drop", *parts)
