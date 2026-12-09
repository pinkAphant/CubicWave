"""Victorian street lantern post with stained-glass head seated at z=0 (440x440x2250 mm)."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
AMBER = ("glass", "#FFAA33")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("plinth", 440, 120), *STEEL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fluted_pole", 110, 1880), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_base", 320, 40), *STEEL), z=2000))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lantern_glass", 260, 140), *AMBER), z=2040))
        parts.append(s3d.at(s3d.material(s3d.cone("lantern_cap", 340, 70, d2=40), *STEEL), z=2180))
    return s3d.assembly("wf_euro_stained_glass_post", *parts)
