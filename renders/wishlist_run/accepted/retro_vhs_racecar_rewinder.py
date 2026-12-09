"""Novelty red sports-car VHS tape rewinder with pop-up rear cassette bay."""
import sand3d as s3d

RED = ("glossy_plastic", "#C42A24")
RUBBER = ("rubber", "#222426")
CASSETTE = ("plastic", "#202224")
CHROME = ("chrome", "#D8DEE6")

W, D, H = 135, 245, 78


def build():
    parts = []
    # Four rubber wheels (d=44, z=0..44)
    with s3d.facets(8):
        for wx in (-52, 52):
            for wy in (-72, 72):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"wheel_{wx}_{wy}", 44, 18), *RUBBER),
                        x=wx,
                        y=wy,
                        z=22,
                        ry=90,
                    )
                )

    # Chamfered coupe body (116 x 245 x 44 at z=24..68)
    body = s3d.chamfer(s3d.box("coupe_body", 116, 245, 44), 8)
    parts.append(s3d.at(s3d.material(body, *RED), x=0, y=0, z=24))

    # Front hood scoop & rear spoiler
    parts.append(s3d.at(s3d.material(s3d.box("hood_scoop", 48, 64, 10), *RED), x=0, y=-68, z=68))
    parts.append(s3d.at(s3d.material(s3d.box("rear_spoiler", 108, 18, 10), *RED), x=0, y=112, z=68))

    # Pop-up rear windshield bay sized for a VHS cassette (104 x 148 x 24)
    parts.append(s3d.at(s3d.material(s3d.box("vhs_cassette", 104, 148, 24), *CASSETTE), x=0, y=32, z=68))
    parts.append(s3d.at(s3d.material(s3d.box("cassette_label", 84, 48, 4), *CHROME), x=0, y=12, z=92))

    return s3d.assembly("retro_vhs_racecar_rewinder", *parts)
