"""520x440x1080 mm Highland great bagpipe on display stand seated at z=0: tartan-clad airbag with three walnut ivory-ferruled drone pipes."""
import sand3d as s3d

TARTAN = ("fabric", "#B82020")
WALNUT = ("walnut", "#2A1A14")
IVORY = ("ceramic", "#F2ECE0")
BRASS = ("brass", "#D6A84C")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bagpipe_stand", 240, 32), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_stem", 48, 220), *WALNUT), z=32))
        parts.append(s3d.at(s3d.material(s3d.sphere("tartan_bag", 320), *TARTAN), x=0, y=0, z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("chanter", 36, 460), *WALNUT), x=110, y=-110, z=260, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drone_1", 34, 740), *WALNUT), x=-90, y=40, z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drone_2", 34, 740), *WALNUT), x=-30, y=70, z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drone_3", 34, 740), *WALNUT), x=30, y=100, z=340))
        for i, fx in enumerate((-90, -30, 30)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"ferrule_{i}", 42, 24), *IVORY), x=fx, y=40 + i * 30, z=1040))
    return s3d.assembly("wf_euro_tartan_bagpipe_stand", *parts)
