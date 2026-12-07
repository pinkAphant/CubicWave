"""Desktop ergonomic mouse and rounded-corner mousepad pair."""
import sand3d as s3d

PAD_FABRIC = ("fabric", "#2D323A")
MOUSE_WHITE = ("glossy_plastic", "#EAECEF")
RUBBER = ("rubber", "#222428")


def build():
    with s3d.facets(8):
        mousepad = s3d.at(
            s3d.material(
                s3d.extrude("desk_mousepad", s3d.rect(260, 220, r=18), 10),
                *PAD_FABRIC,
            ),
            z=0,
        )

        s_bot = s3d.at(s3d.rect(66, 118, r=22), z=10)
        s_mid = s3d.at(s3d.rect(64, 112, r=20), z=32)
        s_top = s3d.at(s3d.rect(48, 84, r=16), z=48)
        mouse_body = s3d.material(
            s3d.loft("ergonomic_mouse_body", s_bot, s_mid, s_top),
            *MOUSE_WHITE,
        )

        scroll_wheel = s3d.at(
            s3d.material(s3d.cylinder("mouse_scroll_wheel", 16, 10), *RUBBER),
            x=-5,
            y=24,
            z=44,
            ry=90,
        )

    seam_groove = s3d.at(
        s3d.material(s3d.box("button_seam_groove", 10, 26, 10), *RUBBER),
        x=0,
        y=46,
        z=34,
    )

    return s3d.assembly("tech_mouse_and_pad", mousepad, mouse_body, scroll_wheel, seam_groove)
