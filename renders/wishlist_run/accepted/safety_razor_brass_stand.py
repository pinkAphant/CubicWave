"""Double-edge brass safety razor suspended upright in a weighted brushed-steel slotted pedestal stand."""
import sand3d as s3d

BRASS = ("brass", "#D6AF4A")
STEEL = ("brushed_steel", "#8C949E")
CHROME = ("chrome", "#D8DEE6")


def build():
    parts = []
    with s3d.facets(18):
        # Weighted brushed-steel slotted pedestal stand seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("stand_base", 72, 14), *STEEL), z=0)
        post = s3d.at(s3d.material(s3d.cylinder("stand_post", 16, 104), *STEEL), z=14)
        cradle = s3d.at(s3d.material(s3d.box("stand_cradle", 48, 24, 16), *STEEL), z=118)
        parts.extend([base, post, cradle])

        # Suspended double-edge brass safety razor (72 mm wide, top at z=134)
        head = s3d.at(s3d.material(s3d.box("razor_head", 72, 22, 12), *BRASS), z=122)
        neck = s3d.at(s3d.material(s3d.box("razor_neck", 14, 14, 14), *BRASS), z=110)
        handle = s3d.at(s3d.material(s3d.cylinder("razor_handle", 18, 104), *BRASS), z=8)
        parts.extend([head, neck, handle])

    return s3d.assembly("safety_razor_brass_stand", *parts)
