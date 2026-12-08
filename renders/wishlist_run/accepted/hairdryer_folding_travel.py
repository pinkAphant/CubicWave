"""Compact folding travel hairdryer with articulated grip."""
import sand3d as s3d

TEAL = ("plastic", "#4EB8C4")
CHROME = ("chrome", "#D6DCE2")
DARK = ("plastic", "#23282D")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("chrome_intake_ring", 124, 18), *CHROME), x=-76, z=116, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dryer_barrel", 112, 126), *TEAL), x=-58, z=116, ry=90))
        parts.append(s3d.at(s3d.material(s3d.tube("short_nozzle", 82, 62, 48), *DARK), x=68, z=116, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("folded_grip_handle", 34, 34, 108), *TEAL), x=12, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("fold_hinge_block", 42, 42, 24), *DARK), x=12, z=96))
    grip = s3d.group("folding_grip_leaf", s3d.at(s3d.material(s3d.box("grip_leaf", 34, 34, 108), *TEAL), x=12, z=0))
    s3d.joint("dryer_fold_hinge", grip, on=s3d.bbox(parts[4], "+X-Z"), kind="revolute", axis="X", range=(0, 90))
    parts.append(grip)
    return s3d.assembly("hairdryer_folding_travel", *parts)
