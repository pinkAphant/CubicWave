"""Bolted widebody fender-flare set with four arched wheel extensions."""
import sand3d as s3d

FLARE = ("plastic", "#26282c")
BOLT = ("chrome", "#c8cdd2")


def build():
    parts = []
    with s3d.facets(12):
        for side, sx in (("left", -1), ("right", 1)):
            for end, sy in (("front", -1), ("rear", 1)):
                tag = f"{side}_{end}"
                arch = s3d.at(s3d.tube(f"arched_fender_flare_{tag}", 460, 380, 120), x=sx * 180, y=sy * 360, z=230, ry=90)
                parts.append(s3d.material(arch, *FLARE))
                for i, (bx, by) in enumerate(((sx * 170, sy * 180), (sx * 170, sy * 540))):
                    bolt = s3d.at(s3d.cylinder(f"pocket_bolt_{tag}_{i}", 24, 10), x=bx, y=by, z=450)
                    parts.append(s3d.material(bolt, *BOLT))
    return s3d.assembly("mod_widebody_fender_flares", *parts)
