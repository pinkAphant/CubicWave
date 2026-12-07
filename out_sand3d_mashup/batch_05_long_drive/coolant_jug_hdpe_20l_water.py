"""Heavy-duty 20L translucent white HDPE radiator-water jerry-jug with ribbed walls (290x235x390 mm)."""
import sand3d as s3d

HDPE = ("plastic", "#DEDCD2")
CAP_BLUE = ("plastic", "#2A68A8")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("hdpe_body", 290, 235, 330), *HDPE), 18)
    parts.append(body)
    # Side stiffness ribs
    for bz in (95, 195):
        parts.append(s3d.at(s3d.material(s3d.box(f"rib_{bz}", 298, 242, 14), *HDPE), z=bz))
    # Integrated top handle
    parts.append(s3d.at(s3d.material(s3d.box("h_bar", 155, 38, 24), *HDPE), x=-42, z=362))
    parts.append(s3d.at(s3d.material(s3d.box("h_p1", 28, 38, 44), *HDPE), x=-108, z=325))
    parts.append(s3d.at(s3d.material(s3d.box("h_p2", 28, 38, 44), *HDPE), x=24, z=325))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck", 56, 30), *HDPE), x=92, z=326))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap", 64, 28), *CAP_BLUE), x=92, z=354))
    asm = s3d.assembly("coolant_jug_hdpe_20l_water", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
