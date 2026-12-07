"""Heavy dark steel cast skillet frying pan (280x460x64mm)."""
import sand3d as s3d

STEEL = ("steel", "#2C2F34")


def build():
    with s3d.facets(10):
        pan_outer = s3d.cone("skillet_outer", 232, 64, d2=280)
        pan_cut = s3d.at(s3d.cone("skillet_cavity_cut", 206, 54, d2=254), x=0, y=0, z=12)
        pan_body = s3d.at(s3d.material(s3d.cut(pan_outer, pan_cut), *STEEL), x=0, y=-75, z=0)

    # Twin wedge pour spouts on +/-X keeping total width <= 280mm
    spout_l = s3d.at(
        s3d.material(s3d.wedge("pour_spout_left", 24, 24, 18, top=10), *STEEL),
        x=-128,
        y=-75,
        z=46,
        rz=90,
    )
    spout_r = s3d.at(
        s3d.material(s3d.wedge("pour_spout_right", 24, 24, 18, top=10), *STEEL),
        x=128,
        y=-75,
        z=46,
        rz=-90,
    )

    # Small helper tab on -Y
    helper_tab = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("helper_tab", 68, 28, 16), 3), *STEEL),
        x=0,
        y=-216,
        z=44,
    )

    # Chunky 28x180x18mm steel handle with hanging hole on +Y
    handle_raw = s3d.at(s3d.box("skillet_handle", 28, 185, 18), x=0, y=138, z=44)
    handle = s3d.material(s3d.hole(handle_raw, 12, on=(0, 208), depth=24), *STEEL)

    return s3d.assembly(
        "kit_frying_pan_skillet",
        pan_body,
        spout_l,
        spout_r,
        helper_tab,
        handle,
    )
