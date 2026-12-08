"""Jolly snowman cookie jar with a lifting head and top hat, 190 x 190 x 310 mm."""
import sand3d as s3d

WHITE = ("ceramic", "#FAF7F2")
RED = ("velvet", "#C92A2A")
ORANGE = ("plastic", "#E87A24")
BLACK = ("ceramic", "#1E2226")


def build():
    with s3d.facets(8):
        belly = s3d.revolve("hollow_plump_belly_jar", s3d.poly([
            (0, 0), (68, 0), (88, 18), (95, 65), (91, 120), (70, 172),
            (58, 172), (79, 116), (83, 65), (76, 24), (0, 12),
        ]))
        scarf = s3d.at(s3d.tube("red_velvet_scarf_rim", 142, 116, 16), z=168)
        head = s3d.at(s3d.sphere("smiling_snowman_head_lid", 112), z=176)
        brim = s3d.at(s3d.cylinder("top_hat_broad_brim", 150, 12), z=284)
        crown = s3d.at(s3d.cylinder("top_hat_crown", 96, 14), z=296)
        carrot = s3d.at(s3d.cone("carrot_nose", 18, 36, d2=2), y=-54, z=220, rx=90)
        parts = [s3d.material(belly, *WHITE), s3d.material(scarf, *RED)]
        face = [s3d.material(head, *WHITE), s3d.material(brim, *BLACK),
                s3d.material(crown, *BLACK), s3d.material(carrot, *ORANGE)]
        for side in (-1, 1):
            eye = s3d.at(s3d.box(f"coal_eye_{side}", 12, 20, 12), x=side * 22, y=-50, z=238)
            face.append(s3d.material(eye, *BLACK))
        for i, (x, y, z) in enumerate(((-24, -56, 207), (-12, -52, 201), (0, -50, 199), (12, -52, 201), (24, -56, 207))):
            smile = s3d.at(s3d.box(f"coal_smile_{i}", 8, 20, 8), x=x, y=y + 8, z=z - 4)
            face.append(s3d.material(smile, *BLACK))
    lid = s3d.group("snowman_head_lid_group", *face)
    s3d.joint("lid_lift", lid, on=s3d.bbox(belly, "+Z"), kind="prismatic", axis="Z", range=(0, 110))
    parts.append(lid)
    return s3d.assembly("xmas_cookie_jar_snowman", *parts)
