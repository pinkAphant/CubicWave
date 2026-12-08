"""Stylized low-poly rave totem (festival signpost) with 5 directional arrows."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
ARROW_BLUE = ("painted_metal", "#3898C8")
ARROW_PINK = ("painted_metal", "#E84393")
ARROW_YELLOW = ("painted_metal", "#F1C40F")
ARROW_GREEN = ("painted_metal", "#2ECC71")
ARROW_ORANGE = ("painted_metal", "#E67E22")
STEEL = ("brushed_steel", "#95A5A6")


def build():
    parts = []
    with s3d.facets(12):
        # Planter barrel at z=0
        planter = s3d.at(
            s3d.material(s3d.cylinder("planter_barrel", 420, 480), *PINE),
            x=0,
            y=0,
            z=0,
        )
        parts.append(planter)

        # Central wooden post (z=480..2550)
        post = s3d.at(
            s3d.material(s3d.box("totem_post", 110, 110, 2070), *PINE),
            x=0,
            y=0,
            z=480,
        )
        parts.append(post)

        # 5 painted directional arrows at varying heights & angles
        arrows = [
            (680, 0, 0, ARROW_BLUE),
            (980, 180, 180, ARROW_PINK),
            (1280, -180, 0, ARROW_YELLOW),
            (1580, 180, 180, ARROW_GREEN),
            (1880, -180, 0, ARROW_ORANGE),
        ]
        for idx, (az, ax, rz, mat) in enumerate(arrows, 1):
            shaft = s3d.at(
                s3d.material(s3d.box(f"arrow_shaft_{idx}", 340, 24, 90), *mat),
                x=ax,
                y=0,
                z=az - 45,
                rz=rz,
            )
            head = s3d.at(
                s3d.material(s3d.wedge(f"arrow_head_{idx}", 120, 24, 140), *mat),
                x=ax + (230 if rz == 0 else -230),
                y=0,
                z=az - 70,
                rz=rz + (90 if rz == 0 else -90),
            )
            parts.extend([shaft, head])

    return s3d.assembly("ev_rave_totem_festival_signpost", *parts)
