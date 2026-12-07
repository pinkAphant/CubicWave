"""Whimsical tropical rambutan mailbox on a walnut post with hinged front mail flap and brass signal flag."""
import sand3d as s3d

WALNUT = ("walnut", "#5B3820")
CRIMSON = ("painted_metal", "#B81D3A")
BRASS = ("brass", "#D6AA44")
LEAF = ("leaf", "#5AB846")


def build():
    parts = []
    # Base plinth & vertical post seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("post_plinth", 220, 220, 48), *WALNUT), z=0)
    post = s3d.at(s3d.material(s3d.box("mailbox_post", 96, 96, 980), *WALNUT), z=48)
    crossbar = s3d.at(s3d.material(s3d.box("support_bracket", 240, 360, 32), *WALNUT), z=1028)
    parts.extend([plinth, post, crossbar])

    # Hollowed mailbox body open on -Y front
    box_raw = s3d.at(s3d.box("mailbox_body", 240, 420, 220), z=1060)
    box_body = s3d.material(s3d.shell(box_raw, 18, open="-Y"), *CRIMSON)
    parts.append(box_body)

    # Spiky rambutan crest on roof of mailbox
    with s3d.facets(8):
        for i, sy in enumerate([-140, -50, 40, 130]):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cone(f"roof_spike_{i}", 32, 56, d2=12), *LEAF),
                    x=0,
                    y=sy,
                    z=1280,
                )
            )

    # Brass signal flag on +X side
    flag_arm = s3d.at(
        s3d.material(s3d.box("signal_flag_arm", 16, 20, 140), *BRASS),
        x=128,
        y=-80,
        z=1160,
    )
    flag_pennant = s3d.at(
        s3d.material(s3d.box("signal_flag_pennant", 16, 68, 44), *BRASS),
        x=140,
        y=-114,
        z=1256,
    )
    parts.extend([flag_arm, flag_pennant])

    # Hinged front mail flap (proud on -Y front face)
    flap_panel = s3d.at(
        s3d.material(s3d.box("mail_flap_panel", 204, 20, 184), *CRIMSON),
        x=0,
        y=-220,
        z=1078,
    )
    flap_handle = s3d.at(
        s3d.material(s3d.box("mail_flap_handle", 64, 22, 24), *BRASS),
        x=0,
        y=-241,
        z=1210,
    )
    flap_grp = s3d.group("mail_flap_group", flap_panel, flap_handle)
    s3d.joint(
        "mail_flap_hinge",
        flap_grp,
        on=s3d.bbox(box_body, "-Y-Z"),
        kind="revolute",
        axis="-X",
        range=(0, 95),
    )
    parts.append(flap_grp)

    return s3d.assembly("rmb_tropical_mailbox", *parts)
