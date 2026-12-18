"""Paladin Winged Greathelm 360x310x420 mm seated at z=0: gleaming chrome knight helm flanked by twin brass angel wings and visor cross."""
import sand3d as s3d

CHROME = ("chrome", "#DCE4EC")
BRASS = ("brass", "#E2B44C")


def build():
    parts = []
    with s3d.facets(10):
        # Collar base ring at z=0
        collar = s3d.at(s3d.material(s3d.cylinder("collar_ring", 240, 36), *CHROME), z=0)
        parts.append(collar)

        # Hollowed helm dome (outer minus inner cavity)
        dome_outer = s3d.at(s3d.material(s3d.cylinder("helm_dome", 220, 220), *CHROME), z=36)
        dome_cut = s3d.at(s3d.cylinder("dome_cavity", 184, 190), z=36)
        dome = s3d.cut(dome_outer, dome_cut)
        parts.append(dome)

        # Visor cross bars (protruding forward -Y)
        v_vert = s3d.at(s3d.material(s3d.box("visor_cross_v", 24, 28, 160), *BRASS), y=-114, z=110)
        v_horiz = s3d.at(s3d.material(s3d.box("visor_cross_h", 150, 28, 24), *BRASS), y=-114, z=175)
        parts.extend([v_vert, v_horiz])

        # Crown crest fin
        crest = s3d.at(s3d.material(s3d.box("crown_crest", 22, 180, 60), *BRASS), z=256)
        parts.append(crest)

    # Twin sculpted brass angel wings spanning x=-180..+180 (360 mm total width)
    for side, sx in [("left", -1), ("right", 1)]:
        w_in = s3d.at(s3d.material(s3d.box(f"wing_{side}_in", 60, 24, 180), *BRASS), x=sx * 120, y=20, z=120, ry=sx * 12)
        w_out = s3d.at(s3d.material(s3d.box(f"wing_{side}_out", 50, 20, 140), *BRASS), x=sx * 155, y=20, z=150, ry=sx * 24)
        w_tip = s3d.at(s3d.material(s3d.box(f"wing_{side}_tip", 30, 16, 90), *BRASS), x=sx * 165, y=20, z=230, ry=sx * 36)
        parts.extend([w_in, w_out, w_tip])

    return s3d.assembly("rpg_helm_paladin_winged", *parts)
