"""bed_twin_pine_slat — 1080x2000x960 mm twin pine bed, 5-slat vertical
headboard at +Y, foot posts 560 mm, 180 mm under-bed clearance."""
import sand3d as s3d

W, D, H = 1080, 2000, 960
PINE = ("pine", "#C59B65")
FOAM = ("foam", "#EBE7DF")

POST = 55
FOOT_H = 560


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"foot_post_{sx}", POST, POST, FOOT_H),
            x=sx * (W / 2 - POST / 2), y=-(D / 2 - POST / 2), z=0), *PINE))
        parts.append(s3d.material(s3d.at(
            s3d.box(f"head_post_{sx}", POST, POST, H),
            x=sx * (W / 2 - POST / 2), y=(D / 2 - POST / 2), z=0), *PINE))
        parts.append(s3d.material(s3d.at(
            s3d.box(f"side_rail_{sx}", 40, D - 2 * POST, 140),
            x=sx * 465, z=200), *PINE))

    # 5-slat vertical headboard z=500..940
    for i in range(5):
        x = -400 + i * 200
        parts.append(s3d.material(s3d.at(
            s3d.box(f"headboard_slat_{i}", 150, 26, 420), x=x, y=D / 2 - 40, z=500), *PINE))
    parts.append(s3d.material(s3d.at(
        s3d.box("headboard_top_rail", W - 2 * POST, 30, 60), y=D / 2 - 32, z=900), *PINE))

    # mattress support slats + bare chamfered twin mattress z=300..520
    for y in range(-800, 801, 200):
        parts.append(s3d.material(s3d.at(
            s3d.box(f"support_slat_{y}", W - 2 * POST - 40, 60, 20), y=y, z=280), *PINE))
    parts.append(s3d.material(s3d.chamfer(s3d.at(
        s3d.box("twin_mattress", 990, 1900, 220), z=300), 20), *FOAM))
    return s3d.assembly("bed_twin_pine_slat", *parts)
