"""Elven Leaf Buckler 520x120x840 mm seated at z=0: organic leaf-shaped brass-rimmed shield with emerald inlay and silver spine."""
import sand3d as s3d

BRASS = ("brass", "#C8A458")
EMERALD = ("painted_metal", "#2E6E44")
SILVER = ("brushed_steel", "#C6CDD4")


def build():
    with s3d.facets(10):
        # organic leaf-shaped shield body (520 wide x 840 tall, 40 thick)
        pts = [(0, 420), (150, 260), (260, 60), (260, -120), (170, -300),
               (0, -420), (-170, -300), (-260, -120), (-260, 60), (-150, 260)]
        body = s3d.at(s3d.extrude("leaf_shield_body", s3d.poly(pts), 40), rx=90, y=20, z=420)
        body = s3d.material(body, *EMERALD)

        # brass rim: outline band around the leaf edge
        rim_pts = [(int(x * 1.0), int(y * 1.0)) for x, y in pts]
        rim = s3d.at(s3d.extrude("brass_rim", s3d.poly(rim_pts), 56), rx=90, y=28, z=420)
        rim = s3d.material(rim, *BRASS)

        # central silver spine rib
        spine = s3d.at(s3d.box("silver_spine", 44, 24, 700), y=-12, z=70)
        spine = s3d.material(spine, *SILVER)

        # leaf-vein brass ribs radiating from the spine
        ribs = []
        for i, (vx, vz, ln) in enumerate([(120, 620, 220), (-120, 620, 220), (170, 420, 260),
                                          (-170, 420, 260), (150, 200, 240), (-150, 200, 240)]):
            rib = s3d.at(s3d.box(f"vein_rib_{i}", 20, 16, ln), x=vx, y=-26, z=vz - ln // 2)
            ribs.append(s3d.material(rib, *BRASS))

    return s3d.assembly("rpg_shield_elven_leaf", body, rim, spine, *ribs)
