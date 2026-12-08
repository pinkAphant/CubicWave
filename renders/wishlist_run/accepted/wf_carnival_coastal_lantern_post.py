"""Weathered timber coastal harbor festival post with brass storm lantern and pennants."""
import sand3d as s3d

OAK = ("oak", "#7A5C42")
BRASS = ("brass", "#C9983E")
ROPE = ("fabric", "#C8B89A")
TEAL = ("painted_metal", "#2A7B88")
CORAL = ("painted_metal", "#D85A4E")


def build():
    parts = []
    with s3d.facets(12):
        # Octagonal weathered oak piling base seated at z=0
        piling = s3d.at(s3d.material(s3d.cylinder("harbor_piling", 220, 1880), *OAK), z=0)
        parts.append(piling)

        # Rope wraps around piling
        for rz in (320, 420, 520, 1380, 1480):
            wrap = s3d.at(s3d.material(s3d.cylinder(f"rope_wrap_{rz}", 244, 36), *ROPE), z=rz)
            parts.append(wrap)

        # Crossbeam arm at top
        crossbeam = s3d.at(s3d.material(s3d.box("pennant_crossbeam", 440, 48, 48), *OAK), z=1820)
        parts.append(crossbeam)

        # Hanging brass storm lantern on crossbeam
        lantern_chain = s3d.at(s3d.material(s3d.box("lantern_chain", 16, 16, 120), *BRASS), x=160, z=1700)
        lantern_cap = s3d.at(s3d.material(s3d.cone("lantern_cap", 120, 56, d2=36), *BRASS), x=160, z=1644)
        lantern_glass = s3d.at(s3d.material(s3d.cylinder("lantern_glass", 84, 110), *BRASS), x=160, z=1534)
        lantern_base = s3d.at(s3d.material(s3d.cylinder("lantern_base", 104, 24), *BRASS), x=160, z=1510)
        parts.extend([lantern_chain, lantern_cap, lantern_glass, lantern_base])

        # Nautical pennant flags on crossbeam
        for i, (px, mat) in enumerate(((-160, TEAL), (-80, CORAL), (80, TEAL))):
            pennant = s3d.at(s3d.material(s3d.box(f"pennant_{i}", 56, 12, 110), *mat), x=px, z=1710)
            parts.append(pennant)

    return s3d.assembly("wf_carnival_coastal_lantern_post", *parts)
