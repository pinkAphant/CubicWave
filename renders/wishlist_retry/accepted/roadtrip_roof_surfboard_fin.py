"""540x2240x140 mm retro twin-stripe longboard surfboard seated at z=0."""
import sand3d as s3d

CREAM = ("glossy_plastic", "#eae8e0")
BLUE = ("painted_metal", "#2e84b8")


def build():
    parts = []
    with s3d.facets(12):
        # tapered hull: nose cone + mid + tail cone, all overlapping
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 0, 320, 220), *CREAM), y=1120, z=20, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hull_mid", 220, 1600), *CREAM), y=800, z=20, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cone("tail_cone", 220, 320, 0), *CREAM), y=-800, z=20, rx=90))
        # racing stripe riding the deck crown
        parts.append(s3d.at(s3d.material(s3d.box("racing_stripe", 44, 1900, 12), *BLUE), y=0, z=128))
        # single curved skeg fin under the tail
        parts.append(s3d.at(s3d.material(s3d.box("skeg_fin", 18, 260, 90), *BLUE), y=-760, z=0))
    return s3d.assembly("roadtrip_roof_surfboard_fin", *parts)
