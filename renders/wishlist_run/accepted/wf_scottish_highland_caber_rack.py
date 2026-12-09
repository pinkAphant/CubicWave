"""Highland Games timber rack holding two tapered larch caber logs seated at z=0:
pine A-frame trestle cradling 2200 mm debarked oak throwing logs."""
import sand3d as s3d

PINE = ("pine", "#b88f58")
OAK = ("oak", "#8a5a36")


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_leg_{sx}", 70, 70, 1000), *PINE), x=sx * 620, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_foot_{sx}", 70, 560, 60), *PINE), x=sx * 620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trestle_bar", 1320, 60, 60), *PINE), z=940))
    with s3d.facets(12):
        for i, sx in enumerate((-1, 1)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"caber_log_{i}", 150, 2200, d2=110), *OAK),
                                x=-1100, y=sx * 120, z=100, ry=90))
    return s3d.assembly("wf_scottish_highland_caber_rack", *parts)
