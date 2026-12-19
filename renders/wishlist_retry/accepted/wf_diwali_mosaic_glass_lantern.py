"""Moroccan/Indian stained-glass mosaic hanging lantern with amber, ruby, turquoise facets."""
import sand3d as s3d

BRASS = ("brass", "#3d3228")
AMBER = ("glass", "#ff9d3b")
RUBY = ("glass", "#d42438")
TURQ = ("glass", "#28a89e")
FLAME = ("light", "#ffe27a")


def build():
    parts = []
    with s3d.facets(8):
        # Base finial foot seated at z=0
        foot = s3d.material(s3d.cone("lantern_foot", 120, 44, d2=64), *BRASS)
        parts.append(s3d.at(foot, z=0))

        # Lower brass collar
        collar = s3d.material(s3d.cylinder("lower_collar", 160, 24), *BRASS)
        parts.append(s3d.at(collar, z=44))

        # 8-facet stained glass mosaic drum (z=68..268)
        glass_core = s3d.material(s3d.cylinder("glass_drum", 156, 200), *AMBER)
        parts.append(s3d.at(glass_core, z=68))

        # 4 vertical brass corner ribs + 4 colored mosaic facet panels
        for i, (rx, ry) in enumerate([(74, 0), (-74, 0), (0, 74), (0, -74)]):
            rib = s3d.material(s3d.box(f"corner_rib_{i}", 16, 16, 204), *BRASS)
            parts.append(s3d.at(rib, x=rx, y=ry, z=66))

        for i, (px, py, mat, nm) in enumerate([
            (82, 0, RUBY, "ruby_l"), (-82, 0, RUBY, "ruby_r"),
            (0, 82, TURQ, "turq_f"), (0, -82, TURQ, "turq_b"),
        ]):
            facet = s3d.material(s3d.box(f"mosaic_facet_{i}", 12, 64, 140), *mat)
            parts.append(s3d.at(facet, x=px, y=py, z=98))

        # Upper brass crown cone + finial spire reaching z=520
        crown = s3d.material(s3d.cone("crown_cone", 180, 110, d2=48), *BRASS)
        parts.append(s3d.at(crown, z=268))
        spire = s3d.material(s3d.cone("top_spire", 48, 90, d2=12), *BRASS)
        parts.append(s3d.at(spire, z=378))
        flame = s3d.material(s3d.sphere("lantern_flame", 44), *FLAME)
        parts.append(s3d.at(flame, z=466))

    return s3d.assembly("wf_diwali_mosaic_glass_lantern", *parts)
