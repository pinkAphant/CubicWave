"""Hammered brass tray with six gulal color powder bowls."""
import sand3d as s3d

BRASS = ("brass", "#d6a84a")
CERAMIC = ("ceramic", "#e8e0d0")
POWDER_COLORS = [
    ("magenta", "#d81b60"),
    ("cyan", "#00bcd4"),
    ("yellow", "#fdd835"),
    ("green", "#43a047"),
    ("orange", "#fb8c00"),
    ("violet", "#8e24aa"),
]


def build():
    parts = []
    with s3d.facets(12):
        tray = s3d.at(
            s3d.material(s3d.cylinder("brass_oval_tray", 520, 24), *BRASS),
            z=0,
        )
        parts.append(s3d.at(tray, x=0, y=0, z=0))

        for i, (cname, hexcol) in enumerate(POWDER_COLORS):
            bx = -180 + i * 72
            by = 0 if i % 2 == 0 else -20
            bowl = s3d.at(
                s3d.material(s3d.cylinder(f"ceramic_bowl_{i}", 64, 44), *CERAMIC),
                x=bx,
                y=by,
                z=24,
            )
            mound = s3d.at(
                s3d.material(s3d.cone(f"gulal_mound_{cname}", 56, 72, d2=10), "plastic", hexcol),
                x=bx,
                y=by,
                z=68,
            )
            parts.extend([bowl, mound])

    return s3d.assembly("wf_holi_gulal_six_bowl_tray", *parts)
