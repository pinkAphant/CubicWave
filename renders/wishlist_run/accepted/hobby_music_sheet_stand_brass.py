"""Adjustable orchestral sheet music stand with open score book (480x380x1180 mm)."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
FABRIC = ("fabric", "#F6F4EC")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((0, -160), (-140, 120), (140, 120))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("tripod_leg_%d" % i, 24, 300), *BRASS), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stand_hub", 60, 60), *BRASS), z=240))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lower_shaft", 30, 560), *BRASS), z=280))
        parts.append(s3d.at(s3d.material(s3d.cylinder("upper_shaft", 20, 520), *BRASS), z=800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("clamp_knob", 34, 30), *BRASS), x=20, z=820, ry=90))
    # tilted perforated desk tray + open score book
    tray = s3d.box("desk_tray", 480, 20, 340)
    for hx in (-120, 0, 120):
        tray = s3d.cut(tray, s3d.at(s3d.box("perf", 60, 40, 120), x=hx, z=110))
    parts.append(s3d.at(s3d.material(tray, *BRASS), y=-20, z=840, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("tray_lip", 480, 26, 16), *BRASS), y=-40, z=830, rx=-20))
    parts.append(s3d.at(s3d.material(s3d.box("score_book", 420, 12, 300), *FABRIC), y=-34, z=860, rx=-20))
    return s3d.assembly("hobby_music_sheet_stand_brass", *parts)
