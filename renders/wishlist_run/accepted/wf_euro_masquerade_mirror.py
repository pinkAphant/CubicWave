"""Ornate Baroque gilded masquerade wall mirror with scrolled brass frame."""
import math
import sand3d as s3d

BRASS = ("brass", "#D6A84A")
GLASS = ("glass", "#E2F2F6")


def build():
    parts = []
    # Lower bracket base seated at z=0
    bracket = s3d.at(s3d.material(s3d.box("mirror_wall_bracket", 120, 140, 48), *BRASS), z=0)
    parts.append(bracket)

    # Ornate oval brass frame (580 x 140 x 880)
    with s3d.facets(12):
        frame_outer = s3d.at(
            s3d.material(s3d.extrude("baroque_oval_frame", s3d.ellipse(580, 832), 140), *BRASS),
            y=70,
            z=48,
            rx=90,
        )
        frame_cut = s3d.at(
            s3d.extrude("frame_opening", s3d.ellipse(480, 732), 160),
            y=80,
            z=98,
            rx=90,
        )
        frame = s3d.cut(frame_outer, frame_cut)
        parts.append(frame)

        # Beveled glass mirror pane
        pane = s3d.at(
            s3d.material(s3d.extrude("mirror_glass_pane", s3d.ellipse(484, 736), 16), *GLASS),
            y=8,
            z=96,
            rx=90,
        )
        parts.append(pane)

    # Top crown crest & side scroll ornaments
    with s3d.facets(8):
        crown = s3d.at(
            s3d.material(s3d.sphere("crown_crest", 96), *BRASS),
            y=0,
            z=784,
        )
        parts.append(crown)
        for sx in (-260, 260):
            scroll = s3d.at(
                s3d.material(s3d.sphere(f"side_scroll_{sx}", 64), *BRASS),
                x=sx,
                y=0,
                z=420,
            )
            parts.append(scroll)

    return s3d.assembly("wf_euro_masquerade_mirror", *parts)
