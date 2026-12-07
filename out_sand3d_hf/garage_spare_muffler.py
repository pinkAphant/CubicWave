"""Aluminized steel car exhaust muffler assembly with inlet stub, hangers, and dual chrome tips."""
import sand3d as s3d

STEEL = ("brushed_steel", "#A8B0B8")
DARK_STEEL = ("steel", "#687078")
CHROME = ("chrome", "#DCE2E8")


def build():
    parts = []
    # ellipse(152, 240) extruded 420 with ry=90 -> X=420, Y=240, Z=152 (z=14..166)
    with s3d.facets(12):
        chamber = s3d.at(
            s3d.material(s3d.extrude("muffler_chamber", s3d.ellipse(152, 240), 420), *STEEL),
            x=-210, z=90, ry=90,
        )
        parts.append(chamber)

    for side, sx in [("inlet_seam", -206), ("outlet_seam", 206)]:
        parts.append(
            s3d.at(s3d.material(s3d.box(side, 14, 240, 160), *DARK_STEEL), x=sx, z=10)
        )

    with s3d.facets(10):
        inlet_main = s3d.at(
            s3d.material(s3d.cylinder("inlet_pipe_main", 54, 150), *STEEL),
            x=-350, z=90, ry=90,
        )
        inlet_bend = s3d.at(
            s3d.material(s3d.cylinder("inlet_pipe_stub", 54, 94), *STEEL),
            x=-424, y=-14, z=90, ry=90, rz=14,
        )
        tip_l = s3d.at(
            s3d.material(s3d.tube("chrome_tip_l", 62, 42, 224), *CHROME),
            x=206, y=-44, z=90, ry=90,
        )
        tip_r = s3d.at(
            s3d.material(s3d.tube("chrome_tip_r", 62, 42, 224), *CHROME),
            x=206, y=44, z=90, ry=90,
        )
        parts.extend([inlet_main, inlet_bend, tip_l, tip_r])

    for side, hx in [("hanger_l", -140), ("hanger_r", 140)]:
        parts.append(
            s3d.at(s3d.material(s3d.box(side, 14, 14, 28), *DARK_STEEL), x=hx, z=152)
        )
        parts.append(
            s3d.at(s3d.material(s3d.box(f"{side}_arm", 18, 48, 12), *DARK_STEEL), x=hx, y=-16, z=160)
        )

    cradle_l = s3d.at(s3d.material(s3d.box("bottom_seam_pad_l", 18, 120, 18), *DARK_STEEL), x=-180, z=0)
    cradle_r = s3d.at(s3d.material(s3d.box("bottom_seam_pad_r", 18, 120, 18), *DARK_STEEL), x=180, z=0)
    parts.extend([cradle_l, cradle_r])

    return s3d.assembly("garage_spare_muffler", *parts)
