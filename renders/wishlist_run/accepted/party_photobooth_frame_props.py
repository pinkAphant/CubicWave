"""Gold selfie photo-booth frame and stick-prop jar."""
import sand3d as s3d

BRASS = ("brass", "#d4a843")
GLASS = ("glass", "#e6f4f8")
DARK = ("painted_metal", "#24262c")
RED = ("painted_metal", "#d9435f")

FRAME_W = 560
FRAME_H = 680
FRAME_D = 160


def build():
    parts = []
    # Ornate open picture frame leaning slightly back (rx=8)
    base_foot = s3d.at(s3d.material(s3d.box("frame_base_foot", 220, 120, 24), *BRASS), x=-120, y=20, z=0)
    parts.append(base_foot)

    with s3d.facets(8):
        left_stile = s3d.at(s3d.material(s3d.box("frame_left_stile", 44, 44, FRAME_H), *BRASS), x=-120 - 158, y=20, z=0, rx=8)
        right_stile = s3d.at(s3d.material(s3d.box("frame_right_stile", 44, 44, FRAME_H), *BRASS), x=-120 + 158, y=20, z=0, rx=8)
        top_rail = s3d.at(s3d.material(s3d.box("frame_top_rail", 360, 44, 44), *BRASS), x=-120, y=20, z=FRAME_H - 44, rx=8)
        bottom_rail = s3d.at(s3d.material(s3d.box("frame_bottom_rail", 360, 44, 44), *BRASS), x=-120, y=20, z=24, rx=8)
        parts.extend([left_stile, right_stile, top_rail, bottom_rail])

        # Glass prop jar seated at z=0 on the right
        jar = s3d.at(s3d.material(s3d.cylinder("prop_jar", 140, 220), *GLASS), x=180, y=0, z=0)
        parts.append(jar)

        # Mustache, crown, and oversized glasses props on dowels inside jar
        for idx, (px, ph, mat) in enumerate([
            (150, 420, DARK),
            (180, 460, BRASS),
            (210, 400, RED),
        ]):
            dowel = s3d.at(s3d.material(s3d.cylinder(f"prop_dowel_{idx}", 14, ph), *BRASS), x=px, y=0, z=40)
            parts.append(dowel)

        mustache = s3d.at(s3d.material(s3d.box("mustache_prop", 110, 16, 36), *DARK), x=150, y=0, z=420)
        crown = s3d.at(s3d.material(s3d.cone("crown_prop", 90, 70, d2=40), *BRASS), x=180, y=0, z=460)
        glasses = s3d.at(s3d.material(s3d.box("glasses_prop", 120, 16, 44), *RED), x=210, y=0, z=400)
        parts.extend([mustache, crown, glasses])

    return s3d.assembly("party_photobooth_frame_props", *parts)
