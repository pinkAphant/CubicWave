"""trash_bin_concrete_plaza — brutalist octagonal concrete civic plaza waste bin with swinging push-flap hood (640x640x1080 mm).

Thick chamfered 8-facet `concrete` (#8E8E88) body (d=640, z=0..760, true hollow interior
cavity), crowned by a dark `painted_metal` (#33383E) steel hood: a sloped skirt (z=760..880)
rising into a vertical drum (z=880..1080) with a cut front disposal slot (340x190) fitted with
a REAL inward-swinging `brushed_steel` (#AEB4BA) push flap via s3d.joint('flap_hinge',
axis='X', range=(0, 85)).
"""
import sand3d as s3d

BODY_H = 760

CONCRETE = ("concrete", "#8E8E88")
DARK = ("painted_metal", "#33383E")
FLAP = ("brushed_steel", "#AEB4BA")


def build():
    with s3d.facets(8):
        body = s3d.cylinder("bin_body", 640, BODY_H)
        body = s3d.cut(body, s3d.at(s3d.cylinder("bin_body_well", 520, 720), z=60))
    body = s3d.material(body, *CONCRETE)

    # hood: sloped skirt (640 -> 560) then vertical slotted drum with a top cap
    with s3d.facets(8):
        skirt = s3d.cone("bin_hood_skirt", 640, 100, d2=560)
        skirt = s3d.cut(skirt, s3d.at(s3d.cone("bin_hood_skirt_well", 560, 110, d2=480), z=-5))
    skirt = s3d.material(s3d.at(skirt, z=BODY_H), *DARK)

    with s3d.facets(8):
        drum = s3d.cylinder("bin_hood_drum", 560, 220)
        drum = s3d.cut(drum, s3d.at(s3d.cylinder("bin_hood_drum_well", 480, 200), z=-10))
    slot = s3d.at(s3d.box("bin_hood_slot_cut", 340, 220, 170), y=-250, z=10)
    drum = s3d.cut(drum, slot)
    drum = s3d.material(s3d.at(drum, z=BODY_H + 100), *DARK)

    # inward-swinging push flap in the disposal slot, hinged on a lintel bar at the slot head
    lintel = s3d.material(
        s3d.at(s3d.box("flap_hinge_lintel", 360, 24, 24), y=-262, z=BODY_H + 276), *DARK)
    flap_panel = s3d.at(s3d.box("push_flap_panel", 330, 12, 170), y=-254, z=BODY_H + 116)
    flap = s3d.group("push_flap_leaf", s3d.material(flap_panel, *FLAP))
    s3d.joint("flap_hinge", flap, on=s3d.bbox(lintel, "-Y-Z"),
              kind="revolute", axis="X", range=(0, 85))

    return s3d.assembly("trash_bin_concrete_plaza", body, skirt, drum, lintel, flap)
