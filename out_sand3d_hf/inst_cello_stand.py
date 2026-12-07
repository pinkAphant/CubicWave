"""Full-size acoustic walnut orchestral cello standing upright in floor cradle stand."""
import sand3d as s3d

STAND = ("steel", "#24272B")
WALNUT = ("walnut", "#944D1E")
EBONY = ("walnut", "#231C18")
BIRCH = ("birch", "#D8BC8E")
STEEL = ("brushed_steel", "#C8CED4")


def build():
    parts = []
    # Black steel floor cradle stand at z=0 (480 x 420)
    stand_base_x = s3d.at(s3d.material(s3d.box("stand_base_x", 480, 40, 28), *STAND), y=-100, z=0)
    stand_base_y = s3d.at(s3d.material(s3d.box("stand_base_y", 40, 420, 28), *STAND), y=0, z=0)
    stand_post = s3d.at(s3d.material(s3d.box("stand_rear_post", 36, 36, 720), *STAND), y=180, z=28)
    cradle_l = s3d.at(s3d.material(s3d.box("cradle_arm_l", 30, 220, 24), *STAND), x=-110, y=80, z=260)
    cradle_r = s3d.at(s3d.material(s3d.box("cradle_arm_r", 30, 220, 24), *STAND), x=110, y=80, z=260)
    cradle_cross = s3d.at(s3d.material(s3d.box("cradle_crossbar", 260, 30, 32), *STAND), y=180, z=256)
    parts.extend([stand_base_x, stand_base_y, stand_post, cradle_l, cradle_r, cradle_cross])

    # Extended brushed_steel endpin touching base
    with s3d.facets(8):
        endpin = s3d.at(s3d.material(s3d.cylinder("cello_endpin", 16, 220), *STEEL), z=28)
        parts.append(endpin)

    # Acoustic walnut hourglass figure-8 cello body (z=240..840)
    body_pts = [
        (0, 0), (140, 20), (210, 140), (180, 260), (105, 320),
        (165, 430), (150, 540), (50, 600), (-50, 600),
        (-150, 540), (-165, 430), (-105, 320), (-180, 260),
        (-210, 140), (-140, 20),
    ]
    cello_body = s3d.at(
        s3d.material(s3d.extrude("cello_body", s3d.poly(body_pts), 110), *WALNUT),
        y=55,
        z=240,
        rx=90,
    )
    parts.append(cello_body)

    # Ebony tailpiece, birch bridge, fingerboard, neck, and scroll pegbox (top at z=1280)
    tailpiece = s3d.at(s3d.material(s3d.box("ebony_tailpiece", 50, 16, 180), *EBONY), y=-58, z=290)
    bridge = s3d.at(s3d.material(s3d.box("birch_bridge", 68, 16, 44), *BIRCH), y=-62, z=500)
    fingerboard = s3d.at(s3d.material(s3d.box("ebony_fingerboard", 46, 18, 520), *EBONY), y=-60, z=620)
    neck = s3d.at(s3d.material(s3d.box("walnut_neck", 36, 30, 320), *WALNUT), y=-38, z=840)
    scroll = s3d.at(s3d.material(s3d.box("scroll_pegbox", 54, 54, 120), *WALNUT), y=-38, z=1160)
    parts.extend([tailpiece, bridge, fingerboard, neck, scroll])

    # Companion bow hooked to side stand clip (clip spans x=0..240 into stand_rear_post)
    bow_clip = s3d.at(s3d.material(s3d.box("bow_stand_clip", 240, 24, 24), *STAND), x=120, y=180, z=680)
    bow_stick = s3d.at(s3d.material(s3d.box("cello_bow_stick", 14, 14, 720), *WALNUT), x=230, y=180, z=180)
    parts.extend([bow_clip, bow_stick])

    return s3d.assembly("inst_cello_stand", *parts)
