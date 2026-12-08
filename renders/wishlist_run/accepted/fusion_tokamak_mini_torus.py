"""Tabletop/lab miniature tokamak fusion torus rig seated at z=0."""
import math
import sand3d as s3d

STEEL = ("steel", "#484C52")
BRUSHED = ("brushed_steel", "#969CA2")
COPPER = ("copper", "#C67B48")
PLASMA = ("light", "#AA66FF")


def build():
    parts = []
    with s3d.facets(20):
        # Circular plinth at z=0..120
        plinth = s3d.at(s3d.material(s3d.cylinder("tokamak_plinth", 1250, 120), *STEEL), z=0)
        parts.append(plinth)

        # Central brushed_steel vacuum column at z=120..1180
        column = s3d.at(s3d.material(s3d.cylinder("vacuum_column", 340, 1060), *BRUSHED), z=120)
        parts.append(column)

        # Toroidal vacuum vessel ring (major dia 760, minor dia 220 -> outer dia 980)
        torus = s3d.at(s3d.material(s3d.torus("vacuum_torus", 760, 220), *BRUSHED), z=540)
        parts.append(torus)

        # 8 copper D-shaped toroidal field coils around the torus
        for i in range(8):
            ang = i * 45
            rad = math.radians(ang)
            cx = int(round(490 * math.cos(rad)))
            cy = int(round(490 * math.sin(rad)))
            coil = s3d.at(
                s3d.material(s3d.box(f"tf_coil_{i}", 120, 120, 420), *COPPER),
                x=cx,
                y=cy,
                z=440,
                rz=ang,
            )
            parts.append(coil)

        # 4 violet plasma ports on the torus outer equator
        for i in range(4):
            ang = i * 90 + 45
            rad = math.radians(ang)
            px = int(round(495 * math.cos(rad)))
            py = int(round(495 * math.sin(rad)))
            port = s3d.at(
                s3d.material(s3d.box(f"plasma_port_{i}", 60, 60, 60), *PLASMA),
                x=px,
                y=py,
                z=620,
                rz=ang,
            )
            parts.append(port)

    return s3d.assembly("fusion_tokamak_mini_torus", *parts)
