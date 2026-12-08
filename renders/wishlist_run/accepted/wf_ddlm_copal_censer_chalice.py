"""Black-clay copal incense chalice with pierced diamond vents and glowing ember bed."""
import sand3d as s3d

CLAY = ("ceramic", "#2A2B2E")
EMBER = ("light", "#FF6A22")

WIDTH = 200
DEPTH = 200
HEIGHT = 320


def build():
    parts = []
    with s3d.facets(10):
        # Flared pedestal goblet base (z=0..140)
        pedestal = s3d.at(
            s3d.material(s3d.cone("chalice_pedestal", 140, 140, d2=100), *CLAY),
            z=0,
        )
        # Hollowed cup bowl (z=140..260)
        bowl_outer = s3d.at(
            s3d.material(s3d.cone("chalice_bowl", 100, 120, d2=200), *CLAY),
            z=140,
        )
        bowl_cut = s3d.at(
            s3d.cone("chalice_bowl_cut", 70, 100, d2=170),
            z=170,
        )
        bowl = s3d.cut(bowl_outer, bowl_cut)

        # Glowing ember bed inside cup
        embers = s3d.at(
            s3d.material(s3d.cylinder("copal_ember_bed", 110, 36), *EMBER),
            z=168,
        )

        # Pierced diamond vents around cup rim (z=260..320)
        for i in range(4):
            vent = s3d.at(
                s3d.material(s3d.box(f"diamond_vent_{i}", 24, 24, 60), *CLAY),
                x=0,
                y=86,
                z=260,
                rz=i * 90,
            )
            parts.append(vent)

        # Crown rim ring
        rim = s3d.at(
            s3d.material(s3d.torus("chalice_crown_rim", 180, 20), *CLAY),
            z=300,
        )

    parts.extend([pedestal, bowl, embers, rim])
    return s3d.assembly("wf_ddlm_copal_censer_chalice", *parts)
