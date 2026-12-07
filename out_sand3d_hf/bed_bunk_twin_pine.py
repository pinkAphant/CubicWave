"""Twin-over-twin pine bunk bed with ladder, guardrails, bare mattresses 1120x2040x1780mm."""
import sand3d as s3d

PINE = ("pine", "#C69B65")
FOAM = ("foam", "#ECE8DF")

PX, PY, H = 527, 987, 1780


def mattress(name, z0):
    return s3d.material(s3d.chamfer(s3d.at(s3d.box(
        name, 990, 1900, 190), z=z0), 20), *FOAM)


def build():
    parts = []
    for sx in (-PX, PX):
        for sy in (-PY, PY):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"corner_post_{sx}_{sy}", 65, 65, 1782), *PINE),
                x=sx, y=sy, z=0))
    # deck side rails pass through the posts; mattresses rest between them
    for z0 in (280, 1240):
        for sx in (-503, 503):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"deck_side_{z0}_{sx}", 40, 1955, 60), *PINE),
                x=sx, y=0, z=z0))
        for sy in (-PY, PY):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"deck_end_{z0}_{sy}", 1030, 60, 54), *PINE),
                y=sy, z=z0 + 3))
    parts.append(mattress("lower_mattress", 280))
    parts.append(mattress("upper_mattress", 1240))
    # upper guardrails z=1450..1680, 420mm entry gap near (-X, -Y)
    for zz in (1450, 1680):
        parts.append(s3d.at(s3d.material(s3d.box(
            f"rail_long_px_{zz}", 30, 1955, 30), *PINE), x=PX, z=zz))
        parts.append(s3d.at(s3d.material(s3d.box(
            f"rail_long_nx_{zz}", 30, 1535, 30), *PINE), x=-PX, y=207, z=zz))
        parts.append(s3d.at(s3d.material(s3d.box(
            f"rail_head_{zz}", 1030, 30, 30), *PINE), y=PY, z=zz))
        parts.append(s3d.at(s3d.material(s3d.box(
            f"rail_foot_gap_{zz}", 602, 30, 30), *PINE), x=226, y=-PY, z=zz))
    # angled 5-rung ladder on -X near -Y
    a0, a1 = (-1000, 6), (-580, 1496)
    b0, b1 = (-580, 6), (-160, 1496)
    parts.append(s3d.material(s3d.wire(
        "ladder_stile_a", [(-490, a0[0], a0[1]), (-490, a1[0], a1[1])], 30), *PINE))
    parts.append(s3d.material(s3d.wire(
        "ladder_stile_b", [(-490, b0[0], b0[1]), (-490, b1[0], b1[1])], 30), *PINE))
    for i in range(5):
        t = (i + 1) / 6
        ya, za = a0[0] + (a1[0] - a0[0]) * t, a0[1] + (a1[1] - a0[1]) * t
        yb, zb = b0[0] + (b1[0] - b0[0]) * t, b0[1] + (b1[1] - b0[1]) * t
        parts.append(s3d.material(s3d.wire(
            f"ladder_rung_{i}", [(-490, ya, za), (-490, yb, zb)], 24), *PINE))
    return s3d.assembly("bed_bunk_twin_pine", *parts)
