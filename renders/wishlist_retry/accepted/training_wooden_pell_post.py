"""Knight's Wooden Pell Sparring Post 460x460x1680 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E4C30")
ROPE = ("fabric", "#B89C70")
BARK = ("bark", "#5A4028")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.cylinder("pell_base", 460, 120), z=0)
        parts.append(s3d.material(base, *OAK))
        post = s3d.at(s3d.cylinder("pell_post", 220, 1560), z=120)
        parts.append(s3d.material(post, *OAK))
        for i, z in enumerate((420, 780, 1140)):
            wrap = s3d.at(s3d.cylinder(f"rope_wrap_{i}", 260, 140), z=z)
            parts.append(s3d.material(wrap, *ROPE))
            scar = s3d.at(s3d.box(f"strike_scar_{i}", 240, 24, 48), y=-118, z=z + 46)
            parts.append(s3d.material(scar, *BARK))
        cap = s3d.at(s3d.cone("pell_cap", 260, 120, d2=40), z=1680)
        parts.append(s3d.material(cap, *BARK))
    return s3d.assembly("training_wooden_pell_post", *parts)
