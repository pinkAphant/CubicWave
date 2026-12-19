"""Hollowed ceramic calavera skull planter filled with soil and marigolds."""
import sand3d as s3d

CERAMIC = ("ceramic", "#F2EBE0")
SOIL = ("soil", "#3D2B1F")
MARIGOLD = ("plastic", "#F58A14")
LEAF = ("leaf", "#2E7D32")
EYE = ("painted_metal", "#22262C")

W, D, H = 260, 280, 240


def build():
    parts = []

    # Hollowed ceramic skull bowl (260 x 260 x 170 at z=0)
    skull_outer = s3d.at(
        s3d.material(s3d.box("calavera_skull_outer", 260, 260, 170), *CERAMIC),
        y=0,
        z=0,
    )
    skull_cav = s3d.at(
        s3d.box("calavera_skull_cav", 210, 210, 140),
        y=0,
        z=36,
    )
    skull_bowl = s3d.cut(skull_outer, skull_cav)
    parts.append(skull_bowl)

    # Eye sockets & nasal cavity carved into front (-Y)
    for sx in (-58, 58):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"eye_socket_{sx}", 54, 24, 54), *EYE),
                x=sx,
                y=-126,
                z=76,
            )
        )
    parts.append(
        s3d.at(
            s3d.material(s3d.wedge("nasal_cavity", 32, 24, 40), *EYE),
            x=0,
            y=-126,
            z=44,
        )
    )

    # Soil bed inside skull bowl
    soil_bed = s3d.at(
        s3d.material(s3d.box("marigold_soil_bed", 206, 206, 110), *SOIL),
        y=0,
        z=36,
    )
    parts.append(soil_bed)

    # Blooming marigold tufts (top at z=240)
    with s3d.facets(6):
        for idx, (fx, fy, fh) in enumerate(((-56, -40, 150), (0, 20, 180), (56, -30, 140), (-24, 60, 130), (44, 56, 120))):
            stem = s3d.at(
                s3d.material(s3d.cylinder(f"marigold_stem_{idx}", 16, fh), *LEAF),
                x=fx,
                y=fy,
                z=140,
            )
            bloom = s3d.at(
                s3d.material(s3d.sphere(f"marigold_bloom_{idx}", 68), *MARIGOLD),
                x=fx,
                y=fy,
                z=140 + fh - 8,
            )
            parts.extend([stem, bloom])

    return s3d.assembly("wf_ddlm_skull_planter_pot", *parts)
