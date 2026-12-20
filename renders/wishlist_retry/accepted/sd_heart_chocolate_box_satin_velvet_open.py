"""Open heart-shaped Valentine chocolate box with hinged lid."""
import sand3d as s3d

CRIMSON = ("velvet", "#9E1628")
GOLD = ("brass", "#D4A23E")
DARK_CHOC = ("plastic", "#4A281A")
WHITE_CHOC = ("plastic", "#E6C8A0")


def _heart_pts(w, d):
    return [
        (0, -d // 2),
        (w // 2, -d // 8),
        (w // 2, d // 4),
        (w // 4, d // 2),
        (0, d // 4),
        (-w // 4, d // 2),
        (-w // 2, d // 4),
        (-w // 2, -d // 8),
    ]


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(
            s3d.material(s3d.extrude("heart_box_base", s3d.poly(_heart_pts(320, 300)), 48), *CRIMSON),
            z=0,
        )
        parts.append(base)

        tray = s3d.at(
            s3d.material(s3d.extrude("gold_foil_tray", s3d.poly(_heart_pts(280, 260)), 12), *GOLD),
            z=48,
        )
        parts.append(tray)

        truffle_pts = [
            (0, -75),
            (-65, -20),
            (65, -20),
            (-45, 40),
            (45, 40),
            (0, 75),
            (-85, 15),
            (85, 15),
            (0, 10),
        ]
        for i, (tx, ty) in enumerate(truffle_pts):
            mat = DARK_CHOC if i % 2 == 0 else WHITE_CHOC
            truffle = s3d.at(
                s3d.material(s3d.sphere(f"truffle_{i}", 34), *mat),
                x=tx,
                y=ty,
                z=58,
            )
            parts.append(truffle)

        lid = s3d.at(
            s3d.material(s3d.extrude("heart_box_lid", s3d.poly(_heart_pts(320, 300)), 24), *CRIMSON),
            z=64,
        )
        lid_trim = s3d.at(
            s3d.material(s3d.extrude("lid_gold_trim", s3d.poly(_heart_pts(290, 270)), 10), *GOLD),
            z=88,
        )
        lid_grp = s3d.group("box_lid_group", lid, lid_trim)
        parts.append(s3d.joint("box_lid_hinge", lid_grp, on=s3d.bbox(base, "+Y+Z"), axis="X", range=(0, 110)))

    return s3d.assembly("sd_heart_chocolate_box_satin_velvet_open", *parts)
