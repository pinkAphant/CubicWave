"""Open-frame rustic oak X-brace floor lantern with vented cap and LED candle."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
METAL = ("painted_metal", "#27272A")
CANDLE = ("light", "#FFB84D")

W, D, H = 220, 220, 460


def build():
    parts = []
    # Oak base plinth (220 x 220 x 24 at z=0)
    base = s3d.at(s3d.material(s3d.box("oak_base_plinth", 220, 220, 24), *OAK), z=0)
    parts.append(base)

    # 4 corner oak posts (24 x 24 x 316 at z=24..340)
    for name, px, py in [
        ("post_fl", -98, -98),
        ("post_fr", 98, -98),
        ("post_bl", -98, 98),
        ("post_br", 98, 98),
    ]:
        post = s3d.at(s3d.material(s3d.box(f"oak_{name}", 24, 24, 316), *OAK), x=px, y=py, z=24)
        parts.append(post)

    # X-braced sides on all 4 faces (front/back at y=+-98, left/right at x=+-98)
    for face, axis, sign in [("front", "y", -1), ("back", "y", 1), ("left", "x", -1), ("right", "x", 1)]:
        if axis == "y":
            b1 = s3d.at(s3d.material(s3d.box(f"oak_x_brace_{face}_1", 12, 12, 280), *OAK), y=sign * 98, z=170, ry=32)
            b2 = s3d.at(s3d.material(s3d.box(f"oak_x_brace_{face}_2", 12, 12, 280), *OAK), y=sign * 98, z=170, ry=-32)
        else:
            b1 = s3d.at(s3d.material(s3d.box(f"oak_x_brace_{face}_1", 12, 12, 280), *OAK), x=sign * 98, z=170, rx=32)
            b2 = s3d.at(s3d.material(s3d.box(f"oak_x_brace_{face}_2", 12, 12, 280), *OAK), x=sign * 98, z=170, rx=-32)
        parts.extend([b1, b2])

    # Top oak crown rail (220 x 220 x 24 at z=340..364)
    crown = s3d.at(s3d.material(s3d.box("oak_crown_rail", 220, 220, 24), *OAK), z=340)
    parts.append(crown)

    # Vented painted_metal chimney cap (220 x 220 x 96 at z=364..460)
    cap_base = s3d.at(s3d.material(s3d.box("metal_chimney_base", 220, 220, 16), *METAL), z=364)
    cap_roof = s3d.at(s3d.material(s3d.wedge("metal_chimney_roof", 220, 220, 56, top=40), *METAL), z=404)
    parts.extend([cap_base, cap_roof])

    # Inner LED pillar candle (d=64, h=180 at z=24..204)
    with s3d.facets(8):
        candle = s3d.at(s3d.material(s3d.cylinder("led_pillar_candle", 64, 180), *CANDLE), z=24)
        parts.append(candle)

    return s3d.assembly("thx_lantern_wooden_xframe", *parts)
