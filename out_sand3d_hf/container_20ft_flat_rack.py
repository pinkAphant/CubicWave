"""20ft open-side flat-rack heavy-cargo shipping container at z=0 (6058x2438x2591mm) — completely open cargo deck with no doors. Deep steel I-beam flatbed chassis (z=0..440) inlaid with heavy oak deck planks and side lashing D-rings, plus twin heavy braced steel end-bulkhead corner walls rising to z=2591 with ISO twistlock corner castings. Materials: steel, painted_metal, oak."""
import math

import sand3d as s3d

L, W, H = 6058, 2438, 2591
DECK_H = 440
STEEL = ("steel", "#4a5058")
PAINT = ("painted_metal", "#8a4d1e")
OAK = ("oak", "#8f6a3c")

PIECE_META = {"colliderMode": "trimesh"}


def _cbox(name, w, d, h, x, y, z, mat, rx=0.0):
    """Box with its rotated solid centered on (x, y, z) (rx pivot sits at the
    base of the local Z span)."""
    v = (0.0, -math.sin(math.radians(rx)), math.cos(math.radians(rx)))
    ob = s3d.box(name, w, d, h)
    ob = s3d.at(ob, rx=rx)
    ob = s3d.at(ob, x=x, y=y - v[1] * h / 2, z=z - v[2] * h / 2)
    return s3d.material(ob, *mat)


def build():
    # Deep I-beam side girders (z=0..440) with top and bottom flange plates.
    parts = []
    for tag, sy in (("l", -1), ("r", 1)):
        web = s3d.at(s3d.box(f"girder_web_{tag}", L, 60, DECK_H - 80), y=sy * 1139, z=40)
        parts.append(s3d.material(web, *STEEL))
        for ftag, z0 in (("bot", 0), ("top", DECK_H - 40)):
            flange = s3d.at(s3d.box(f"girder_flange_{ftag}_{tag}", L, 160, 40), y=sy * 1139, z=z0)
            parts.append(s3d.material(flange, *STEEL))

    # Cross members under the deck, socketed into both girder webs and touching
    # the plank undersides.
    for k in range(5):
        xm = s3d.at(s3d.box(f"cross_member_{k}", 200, 2258, 80), x=-2400 + k * 1200, z=310)
        parts.append(s3d.material(xm, *STEEL))

    # Heavy oak deck planks (proud of the girder tops by 5mm, 30mm gaps).
    for k in range(9):
        plank = s3d.at(s3d.box(f"deck_plank_{k}", L - 356, 225, 60), y=-1020 + k * 255, z=385)
        parts.append(s3d.material(plank, *OAK))

    # Lashing D-rings socketed into the outer girder webs (tube axis along Y).
    with s3d.facets(8):
        for k in range(4):
            for tag, sy in (("l", -1), ("r", 1)):
                ring = s3d.at(s3d.tube(f"lashing_ring_{tag}_{k}", 90, 46, 52), rx=90)
                ring = s3d.at(ring, x=-2250 + k * 1500, y=1219 if sy > 0 else -1167, z=330)
                parts.append(s3d.material(ring, *STEEL))

    # Twin braced end-bulkhead walls with ISO twistlock corner castings.
    for etag, sx in (("f", -1), ("b", 1)):
        xw = sx * 2924
        for tag, sy in (("l", -1), ("r", 1)):
            post = s3d.at(s3d.box(f"bulkhead_post_{etag}{tag}", 178, 178, 1977), x=xw, y=sy * 1114, z=436)
            parts.append(s3d.material(post, *PAINT))
            for cz, z0 in (("b", 36), ("t", 2413)):
                cast = s3d.at(s3d.box(f"casting_{etag}{tag}{cz}", 200, 200, 178), x=xw, y=sy * 1114, z=z0)
                parts.append(s3d.material(cast, *PAINT))
        # Top rail, mid rail, and diagonal braces between the bulkhead posts.
        rail = s3d.at(s3d.box(f"bulkhead_top_rail_{etag}", 160, 2100, 170), x=xw, z=2235)
        parts.append(s3d.material(rail, *PAINT))
        mid = s3d.at(s3d.box(f"bulkhead_mid_rail_{etag}", 120, 2100, 120), x=xw, z=1300)
        parts.append(s3d.material(mid, *PAINT))
        for btag, sy in (("l", -1), ("r", 1)):
            brace = _cbox(f"bulkhead_brace_{etag}{btag}", 100, 1400, 120,
                          xw, sy * 600, 900, PAINT, rx=sy * -42.6)
            parts.append(brace)

    return s3d.assembly("container_20ft_flat_rack", *parts)
