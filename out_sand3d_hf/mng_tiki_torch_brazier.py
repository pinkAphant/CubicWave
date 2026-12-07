"""Outdoor resort pathway tiki torch brazier with stepped basalt plinth, fluted teak shaft, copper collar, and glowing fire bowl."""
import sand3d as s3d

ROCK = ("rock", "#5A5F66")
TEAK = ("walnut", "#6E4222")
COPPER = ("copper", "#C87344")
BRASS = ("brass", "#D8A84E")
EMBER = ("light", "#FF7B29")
FLAME = ("light", "#FFD15C")


def build():
    parts = []
    # Stepped basalt plinth seated at z = 0
    plinth_low = s3d.at(
        s3d.material(s3d.box("brazier_plinth_lower", 420, 420, 100), *ROCK),
        z=0,
    )
    plinth_high = s3d.at(
        s3d.material(s3d.box("brazier_plinth_upper", 320, 320, 80), *ROCK),
        z=100,
    )
    parts.extend([plinth_low, plinth_high])

    with s3d.facets(12):
        # Carved teak shaft
        shaft = s3d.at(
            s3d.material(s3d.cylinder("totem_teak_shaft", 150, 880), *TEAK),
            z=180,
        )
        # Decorative brass bands along shaft
        for i, bz in enumerate((340, 600, 880)):
            band = s3d.at(
                s3d.material(s3d.cylinder(f"shaft_brass_band_{i}", 174, 32), *BRASS),
                z=bz,
            )
            parts.append(band)

        # Copper neck collar
        collar = s3d.at(
            s3d.material(s3d.cone("copper_bowl_collar", 190, 90, d2=260), *COPPER),
            z=1060,
        )

        # Flared hollow copper fire bowl
        bowl = s3d.cone("copper_fire_bowl", 260, 160, d2=460)
        bowl_cav = s3d.at(s3d.cone("fire_bowl_cavity", 200, 130, d2=410), z=30)
        bowl = s3d.cut(bowl, bowl_cav)
        s3d.material(bowl, *COPPER)
        s3d.at(bowl, z=1150)

        # Glowing ember bed + stylized flame core
        embers = s3d.at(
            s3d.material(s3d.cylinder("glowing_ember_bed", 240, 46), *EMBER),
            z=1180,
        )
        flame = s3d.at(
            s3d.material(s3d.cone("brazier_flame_core", 150, 190), *FLAME),
            z=1226,
        )
        parts.extend([shaft, collar, bowl, embers, flame])

    return s3d.assembly("mng_tiki_torch_brazier", *parts)
