"""Braided ficus with nine leafy crowns and a loop-handled basket."""
import math
import sand3d as s3d

W, D, H = 720, 720, 1620
BASKET_D, BASKET_H = 360, 340
PINE = ("pine", "#B98E59")
SOIL = ("soil", "#3E2B1E")
BARK = ("bark", "#6E4E35")
LEAF_A = ("leaf", "#2F6E38")
LEAF_B = ("leaf", "#3E8245")


def build():
    parts = []
    with s3d.facets(12):
        basket = s3d.revolve("woven_ficus_basket", s3d.poly([
            (0, 0), (132, 0), (180, 280), (174, 340), (156, 340),
            (162, 278), (118, 16), (0, 16)
        ]))
        parts.append(s3d.material(basket, *PINE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("ficus_soil", 330, 28), z=298), *SOIL))
        for i in range(12):
            a = math.radians(i * 30)
            parts.append(s3d.material(s3d.at(s3d.box("basket_rib_%02d" % i, 14, 14, 272),
                x=int(169 * math.cos(a)), y=int(169 * math.sin(a)), z=44), *PINE))
    for side in (-1, 1):
        with s3d.facets(6):
            handle = s3d.wire("carry_loop_%d" % side,
                [(side * 164, -48, 278), (side * 226, -48, 340),
                 (side * 226, 48, 340), (side * 164, 48, 278)], 16)
        parts.append(s3d.material(handle, *PINE))

    with s3d.facets(8):
        for i, phase in enumerate((0, 180)):
            pts = []
            for j, z in enumerate((300, 440, 580, 720, 860, 960)):
                a = math.radians(phase + j * 105)
                pts.append((int(28 * math.cos(a)), int(28 * math.sin(a)), z))
            parts.append(s3d.material(s3d.wire("braided_trunk_%d" % i, pts, 34), *BARK))
    bough_ends = [(-245, 0, 1160), (0, -245, 1220), (245, 0, 1300), (0, 245, 1380)]
    for i, (x, y, z) in enumerate(bough_ends):
        with s3d.facets(8):
            bough = s3d.wire("ficus_bough_%d" % i, [(0, 0, 850 + i * 25), (x // 2, y // 2, z - 130), (x, y, z)], 24)
        parts.append(s3d.material(bough, *BARK))

    crowns = [(-245, 0, 1080, 230), (0, -245, 1160, 230), (245, 0, 1140, 230),
              (0, 245, 1210, 230), (75, 110, 1240, 260), (-10, 10, 1310, 270),
              (-145, -15, 1370, 220), (135, 35, 1390, 220), (0, 0, 1400, 220)]
    for i, (x, y, z, d) in enumerate(crowns):
        with s3d.facets(8):
            crown = s3d.at(s3d.sphere("leafy_canopy_%02d" % i, d), x=x, y=y, z=z)
        parts.append(s3d.material(crown, *(LEAF_A if i % 2 else LEAF_B)))

    return s3d.assembly("plant_ficus_tree_woven", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_ficus_tree_woven.glb")
