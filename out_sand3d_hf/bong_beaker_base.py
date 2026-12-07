"""Wide conical beaker-base glass water pipe 168x168x340 mm."""
import sand3d as s3d

WIDTH = 168
DEPTH = 168
HEIGHT = 340

GLASS = ("glass", "#D8F0F6")
ACCENT = ("painted_metal", "#C92A7A")
BOWL = ("ceramic", "#38A8B8")


def build():
    parts = []
    with s3d.facets(8):
        # Thick bottom rim + conical beaker base
        foot_rim = s3d.at(s3d.material(s3d.cylinder("beaker_foot_rim", 168, 16), *GLASS), z=0)
        beaker_cone = s3d.at(s3d.material(s3d.cone("beaker_cone", 160, 124, d2=58), *GLASS), z=16)
        # Neck tube + accent band + flared mouthpiece
        neck_tube = s3d.at(s3d.material(s3d.tube("neck_tube", 56, 38, 184), *GLASS), z=140)
        accent_band = s3d.at(s3d.material(s3d.tube("neck_accent_band", 62, 54, 24), *ACCENT), z=210)
        mouthpiece = s3d.at(s3d.material(s3d.tube("flared_mouthpiece", 68, 40, 16), *GLASS), z=324)
        # Angled downstem + ceramic bowl (kept within 168 mm footprint)
        downstem = s3d.at(s3d.material(s3d.cylinder("angled_downstem", 20, 96), *GLASS), y=-18, z=86, rx=38)
        bowl_cup = s3d.at(s3d.material(s3d.cone("ceramic_bowl", 22, 34, d2=38), *BOWL), y=-56, z=152, rx=16)
    parts.extend([foot_rim, beaker_cone, neck_tube, accent_band, mouthpiece, downstem, bowl_cup])
    return s3d.assembly("bong_beaker_base", *parts)
