"""Padded leather hinged restaurant check presenter seated flat at z=0."""
import sand3d as s3d

LEATHER = ("leather", "#24282E")
BRASS = ("brass", "#C49C42")
PAPER = ("plastic", "#F4F2EC")


def build():
    parts = []
    # Lower leather check folder (140 x 220 x 12 at z=0)
    parts.append(s3d.at(s3d.material(s3d.box("check_folder_bottom", 140, 220, 12), *LEATHER), z=0))
    # Upper leather cover (140 x 220 x 12 at z=12)
    parts.append(s3d.at(s3d.material(s3d.box("check_folder_top", 140, 220, 12), *LEATHER), z=12))
    # Gold brass corner tabs (4 tabs, 12 x 12 x 18)
    for i, (cx, cy) in enumerate(((-64, -104), (64, -104), (-64, 104), (64, 104))):
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_tab_{i}", 12, 12, 18), *BRASS), x=cx, y=cy, z=0))
    # White receipt slip peeking out (120 x 200 x 4 at z=10)
    parts.append(s3d.at(s3d.material(s3d.box("receipt_slip", 120, 200, 4), *PAPER), z=10))
    return s3d.assembly("bar_check_presenter", *parts)
