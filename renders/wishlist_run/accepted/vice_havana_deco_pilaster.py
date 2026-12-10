"""Sunflower and turquoise stepped Art Deco corner pilaster column."""
import sand3d as s3d

SUNFLOWER = ("painted_metal", "#E8B838")
TURQUOISE = ("painted_metal", "#2AB7CA")
CREAM = ("painted_metal", "#F4EAD5")


def build():
    parts = []
    # Stepped Art Deco base (550 x 550 x 240)
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_base_1", 550, 550, 120), *SUNFLOWER), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_base_2", 470, 470, 120), *TURQUOISE), z=120))

    # Fluted vertical shaft (z=240..2160)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pilaster_shaft", 340, 1920), *SUNFLOWER), z=240))
        for i in range(8):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"pilaster_flute_{i}", 44, 44, 1840), *TURQUOISE),
                    x=160,
                    z=280,
                    rz=i * 45,
                )
            )

    # Stepped turquoise and cream Art Deco capital (z=2160..2400)
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_cap_1", 470, 470, 120), *TURQUOISE), z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("pilaster_cap_2", 550, 550, 120), *CREAM), z=2280))

    return s3d.assembly("vice_havana_deco_pilaster", *parts)
