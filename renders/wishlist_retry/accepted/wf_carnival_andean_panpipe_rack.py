"""520x240x480 mm wooden display stand holding three bamboo panpipes seated at z=0:
`walnut` (#4e2f1d) rack holding graduated `pine` (#c49b63) zampona reed-pipe rows."""
import sand3d as s3d

WALNUT = ("walnut", "#4E2F1D")
PINE = ("pine", "#C49B63")


def build():
    parts = []
    for sx in (-240, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{sx}", 40, 240, 200), *WALNUT), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_shelf", 520, 240, 24), *WALNUT), z=200))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back", 520, 24, 256), *WALNUT), y=108, z=224))
    with s3d.facets(8):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"panpipe_{i}", 24, 240), *PINE), x=-160 + i * 160, y=-60, z=224, rx=-90))
    return s3d.assembly("wf_carnival_andean_panpipe_rack", *parts)
