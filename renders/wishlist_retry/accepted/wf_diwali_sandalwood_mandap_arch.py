"""Carved teakwood festival mandap arch with twin fluted pillars and marigold garlands."""
import sand3d as s3d

TEAK = ("walnut", "#5C3822")
MARIGOLD = ("light", "#F5A623")
LEAF = ("leaf", "#2E7D32")
BRASS = ("brass", "#D4A446")


def build():
    parts = []
    # Twin fluted walnut pillars seated at z=0
    for side, px in [("left", -920), ("right", 920)]:
        base = s3d.at(s3d.material(s3d.box(f"pillar_base_{side}", 220, 220, 80), *TEAK), x=px, z=0)
        shaft = s3d.at(s3d.material(s3d.box(f"pillar_shaft_{side}", 150, 150, 1720), *TEAK), x=px, z=80)
        cap = s3d.at(s3d.material(s3d.box(f"pillar_cap_{side}", 220, 220, 80), *TEAK), x=px, z=1800)
        parts.extend([base, shaft, cap])

    # Top arch beam + cusped Mughal-style arch crown
    lintel = s3d.at(s3d.material(s3d.box("mandap_lintel", 2060, 180, 120), *TEAK), z=1880)
    crown = s3d.at(s3d.material(s3d.wedge("mughal_arch_crown", 1200, 160, 400, top=240), *TEAK), z=2000)
    finial = s3d.at(s3d.material(s3d.cone("brass_finial", 140, 180, d2=20), *BRASS), z=2220)
    parts.extend([lintel, crown, finial])

    # Draped marigold garlands along the arch
    with s3d.facets(8):
        for i in range(7):
            gx = -720 + i * 240
            gz = 1960 + int(80 * (1 - (gx / 720) ** 2))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"marigold_{i}", 90), *MARIGOLD), x=gx, y=-95, z=gz))

    return s3d.assembly("wf_diwali_sandalwood_mandap_arch", *parts)
