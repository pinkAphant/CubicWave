"""sd_watering_can_copper_heirloom_spout — 460x240x380 mm polished copper heirloom watering can."""
import sand3d as s3d

COPPER = ("copper", "#C86E3B")
BRASS = ("brass", "#D6A83A")


def build():
    parts = []
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("can_body", 220, 260), *COPPER), x=-60, z=0)
        parts.append(body)
        # open top rim
        rim = s3d.at(s3d.material(s3d.tube("can_rim", 220, 190, 24), *COPPER), x=-60, z=256)
        parts.append(rim)
        # sweeping tubular handle: two posts + arched grip
        for i, hx in enumerate((-150, 30)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"handle_post_{i}", 22, 120), *COPPER), x=hx, z=200))
        parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 180, 26, 26), *COPPER), x=-60, z=314))
        # slender gooseneck spout rising from the body shoulder
        with s3d.facets(8):
            spout = s3d.material(s3d.wire("gooseneck_spout", [
                (40, 0, 120), (120, 0, 150), (180, 0, 220), (200, 0, 300), (190, 0, 340),
            ], 30), *COPPER)
        parts.append(spout)
        # brass sprinkler head
        head = s3d.at(s3d.material(s3d.cone("sprinkler_head", 56, 44, d2=24), *BRASS), x=190, z=336)
        parts.append(head)
    return s3d.assembly("sd_watering_can_copper_heirloom_spout", *parts)
