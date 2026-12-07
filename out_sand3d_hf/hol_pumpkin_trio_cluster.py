"""Autumn porch and hearth trio of 3 nestled ribbed pumpkins all resting at z=0."""
import math
import sand3d as s3d

ORANGE = ("plastic", "#E47124")
CREAM = ("plastic", "#EBE3D2")
SAGE = ("plastic", "#6F8A5B")
BARK = ("bark", "#5E4328")


def make_pumpkin(prefix, cx, cy, dia, body_h, stem_h, color_mat, n_lobes=6):
    parts = []
    core_d = int(dia * 0.84)
    lobe_w = int(dia * 0.44)
    lobe_d = int(dia * 0.36)
    offset_r = dia // 2 - lobe_w // 2
    with s3d.facets(6):
        # Central gourd core seated at z=0
        c0 = s3d.at(s3d.circle(int(core_d * 0.60)), z=0)
        c1 = s3d.at(s3d.circle(core_d), z=body_h // 2)
        c2 = s3d.at(s3d.circle(int(core_d * 0.56)), z=body_h)
        parts.append(s3d.at(s3d.material(s3d.loft(f"{prefix}_core", c0, c1, c2), *color_mat), x=cx, y=cy, z=0))

        # Radial ribs with staggered Z so no two ribs share coplanar top/bottom faces
        for i in range(n_lobes):
            z_off = 4 if (i % 2 == 0) else 8
            rib_h = body_h - 2 * z_off
            s_bot = s3d.at(s3d.ellipse(int(lobe_w * 0.55), int(lobe_d * 0.55)), z=0)
            s_mid = s3d.at(s3d.ellipse(lobe_w, lobe_d), z=rib_h // 2)
            s_top = s3d.at(s3d.ellipse(int(lobe_w * 0.55), int(lobe_d * 0.55)), z=rib_h)
            ang = 360 * i // n_lobes
            rad = math.radians(ang)
            lx = cx + int(round(offset_r * math.cos(rad)))
            ly = cy + int(round(offset_r * math.sin(rad)))
            lobe = s3d.material(s3d.loft(f"{prefix}_lobe_{i+1}", s_bot, s_mid, s_top), *color_mat)
            parts.append(s3d.at(lobe, x=lx, y=ly, z=z_off, rz=ang))

        # Curved/tapered bark stem
        stem_base_d = max(20, dia // 7)
        stem = s3d.material(s3d.cone(f"{prefix}_stem", stem_base_d, stem_h, d2=12), *BARK)
        parts.append(s3d.at(stem, x=cx, y=cy, z=body_h - 6, rx=10, ry=-8))
    return parts


def build():
    parts = []
    # Large bright orange gourd (260 mm dia, 260 mm total height)
    parts.extend(make_pumpkin("orange", -110, 66, 260, 212, 54, ORANGE, n_lobes=6))
    # Medium ghostly cream heirloom gourd (200 mm dia)
    parts.extend(make_pumpkin("cream", 140, -96, 200, 155, 44, CREAM, n_lobes=6))
    # Squat sage-green gourd bridging orange and cream
    parts.extend(make_pumpkin("sage", 20, -45, 170, 114, 40, SAGE, n_lobes=6))
    return s3d.assembly("hol_pumpkin_trio_cluster", *parts)
