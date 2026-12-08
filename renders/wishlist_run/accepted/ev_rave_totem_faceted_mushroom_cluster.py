"""Stylized low-poly rave totem: trio of oversized faceted glowing toadstools."""
import sand3d as s3d

STEEL = ("steel", "#23272E")
PINK = ("plastic", "#E83888")
ORANGE = ("light", "#FFAA40")


def build():
    parts = []
    with s3d.facets(10):
        # Shared faceted base plinth
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_base", 1450, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_trim", 1320, 40), *ORANGE), z=120))

        # Center tall toadstool
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem_center", 220, 1280), *STEEL), z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("cap_center", 920, 520, d2=180), *PINK), z=1440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gill_center", 860, 40), *ORANGE), z=1420))

        # Left shorter toadstool
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem_left", 180, 860), *STEEL), x=-420, y=120, z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("cap_left", 680, 400, d2=140), *PINK), x=-420, y=120, z=1020))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gill_left", 620, 36), *ORANGE), x=-420, y=120, z=1000))

        # Right shorter toadstool
        parts.append(s3d.at(s3d.material(s3d.cylinder("stem_right", 180, 960), *STEEL), x=420, y=-120, z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("cap_right", 720, 420, d2=150), *PINK), x=420, y=-120, z=1120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gill_right", 660, 36), *ORANGE), x=420, y=-120, z=1100))

    return s3d.assembly("ev_rave_totem_faceted_mushroom_cluster", *parts)
