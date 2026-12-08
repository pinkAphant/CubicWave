"""Waitress Ale Mug Serving Tray 480x480x260 mm seated at z=0: round rimmed oak tray carrying four glass beer steins topped with foam heads."""
import sand3d as s3d

OAK = ("oak", "#7A5230")
GLASS = ("glass", "#D8F0C8")
FOAM = ("foam", "#F4F0E4")

TRAY_D = 480
TRAY_H = 260


def build():
    parts = []
    with s3d.facets(10):
        tray = s3d.at(s3d.cylinder("oak_tray", TRAY_D, 24), z=0)
        rim = s3d.at(s3d.tube("tray_rim", TRAY_D, TRAY_D - 36, 40), z=24)
        parts += [s3d.material(tray, *OAK), s3d.material(rim, *OAK)]

        for i in range(4):
            sx = -110 if i % 2 == 0 else 110
            sy = -110 if i < 2 else 110
            with s3d.facets(8):
                mug = s3d.at(s3d.cylinder(f"stein_{i}", 110, 190), x=sx, y=sy, z=24)
                head = s3d.at(s3d.dome(f"foam_{i}", 110, 46), x=sx, y=sy, z=214)
            parts += [s3d.material(mug, *GLASS), s3d.material(head, *FOAM)]

    return s3d.assembly("tavern_ale_serving_tray", *parts)
