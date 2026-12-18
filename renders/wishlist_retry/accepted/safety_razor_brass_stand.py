"""Double-edge brass safety razor suspended in a weighted slotted pedestal stand."""
import sand3d as s3d

BRASS = ("brass", "#D6AF4A")
STEEL = ("brushed_steel", "#8C949E")


def build():
    parts = []
    with s3d.facets(18):
        # Weighted brushed-steel slotted pedestal stand (72 x 72 x 24 at z=0)
        base = s3d.at(s3d.material(s3d.box("stand_pedestal_base", 72, 72, 24), *STEEL), z=0)
        parts.append(base)

        # Upright razor handle suspended vertically inside the stand
        handle = s3d.at(s3d.material(s3d.cylinder("razor_handle", 18, 76), *BRASS), z=24)
        head = s3d.at(s3d.material(s3d.box("razor_head", 42, 22, 14), *BRASS), z=100)
        blade = s3d.at(s3d.material(s3d.box("razor_blade", 44, 24, 20), *BRASS), z=114)
        parts.extend([handle, head, blade])

    return s3d.assembly("safety_razor_brass_stand", *parts)
