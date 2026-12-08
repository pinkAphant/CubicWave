"""Curved wooden alphorn on a notched oak display trestle."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
OAK = ("oak", "#6B4226")


def build():
    parts = []
    # Oak display trestle seated at z=0
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"trestle_leg_{sx}", 60, 420, 420), *OAK), x=sx * 620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("trestle_beam", 1420, 80, 60), *OAK), z=420))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_notch_{sx}", 50, 120, 120), *OAK), x=sx * 420, z=480))

    # Swept 2400 mm conical alphorn with flared bell
    with s3d.facets(8):
        horn_pts = [
            (-1150, 0, 540),
            (-400, 0, 540),
            (400, 0, 540),
            (1150, 0, 540),
        ]
        horn = s3d.loft(
            "alphorn_body",
            s3d.at(s3d.circle(48), x=-1150, z=540, ry=90),
            s3d.at(s3d.circle(96), x=-400, z=540, ry=90),
            s3d.at(s3d.circle(160), x=400, z=540, ry=90),
            s3d.at(s3d.circle(260), x=1150, z=540, ry=90),
        )
        parts.append(s3d.material(horn, *PINE))

    return s3d.assembly("wf_euro_alpine_horn_stand", *parts)
