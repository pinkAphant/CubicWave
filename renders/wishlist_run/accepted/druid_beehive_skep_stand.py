"""Woven Straw Beehive Skep Stand 620x580x1080 mm seated at z=0: pine four-leg stool supporting a domed coiled sand straw beehive skep with entry notch."""
import sand3d as s3d

PINE = ("pine", "#9A7044")
STRAW = ("sand", "#D4B468")
STRAW_DK = ("sand", "#B8944C")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-190, -190), (190, -190), (-190, 190), (190, 190))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("stool_leg_%d" % i, 44, 420), *PINE), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stool_seat", 480, 40), *PINE), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skep_base", 560, 120), *STRAW), z=460))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skep_mid", 620, 220), *STRAW_DK), z=580))
        parts.append(s3d.at(s3d.material(s3d.cylinder("skep_upper", 520, 200), *STRAW), z=800))
        parts.append(s3d.at(s3d.material(s3d.dome("skep_crown", 420, 80), *STRAW_DK), z=1000))
    entry = s3d.at(s3d.box("entry_notch", 120, 120, 120), y=-280, z=480)
    parts = [s3d.cut(parts[1], entry)] + parts[2:]
    return s3d.assembly("druid_beehive_skep_stand", *parts)
