"""Pineapple-grenade ceramic novelty mug with waffle-grid body and pull-ring spoon handle."""
import sand3d as s3d

CERAMIC = ("ceramic", "#4A5E3B")
STEEL = ("steel", "#9AA2AC")
DARK = ("ceramic", "#22252A")


def build():
    parts = []
    with s3d.facets(16):
        # Hollowed ceramic mug body seated at z=0
        body = s3d.at(s3d.material(s3d.cylinder("grenade_mug_body", 88, 96), *CERAMIC), x=-14, z=0)
        cavity = s3d.at(s3d.cylinder("mug_cavity", 72, 84), x=-14, z=16)
        body = s3d.cut(body, cavity)
        parts.append(body)

        # Waffle-grid ceramic relief blocks around the body
        for i in range(8):
            import math
            ang = i * (2 * math.pi / 8)
            bx = -14 + round(42 * math.cos(ang))
            by = round(42 * math.sin(ang))
            parts.append(s3d.at(s3d.material(s3d.box(f"waffle_block_{i}", 12, 12, 76), *CERAMIC), x=bx, y=by, z=10))

        # Dark ceramic rim ring at z=92..104
        rim = s3d.at(s3d.material(s3d.tube("mug_dark_rim", 88, 70, 12), *DARK), x=-14, z=92)
        parts.append(rim)

        # Steel pull-ring spoon handle on +X side (reaches x=+58)
        parts.append(s3d.at(s3d.material(s3d.box("spoon_handle_stem", 14, 12, 12), *STEEL), x=34, z=54))
        parts.append(s3d.at(s3d.material(s3d.box("spoon_handle_up", 12, 12, 48), *STEEL), x=42, z=54))
        parts.append(s3d.at(s3d.material(s3d.box("spoon_pull_ring", 16, 12, 26), *STEEL), x=50, z=96))

    return s3d.assembly("mug_grenade_ceramic", *parts)
