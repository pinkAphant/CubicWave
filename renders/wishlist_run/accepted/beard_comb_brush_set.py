"""beard_comb_brush_set — 135x78x38 mm oval walnut boar-bristle brush beside a toothed sandalwood pocket comb."""
import sand3d as s3d

WALNUT = ("walnut", "#6B4628")
OAK = ("oak", "#38281E")
SANDALWOOD = ("walnut", "#7A4E2D")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("brush_body", 72, 22), *WALNUT), x=-30, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bristle_pad", 62, 16), *OAK), x=-30, y=0, z=22))
    # sandalwood pocket comb: spine + teeth
    parts.append(s3d.at(s3d.material(s3d.box("comb_spine", 12, 78, 12), *SANDALWOOD), x=52, y=0, z=0))
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"comb_tooth_{i}", 10, 8, 12), *SANDALWOOD),
                            x=41, y=-32 + i * 13, z=0))
    return s3d.assembly("beard_comb_brush_set", *parts)
