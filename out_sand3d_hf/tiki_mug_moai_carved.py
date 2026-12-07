"""Carved ceramic Moai tiki cocktail mug 88x88x178 mm with brow ridge and rimmed top."""
import sand3d as s3d

DIAM = 78
HEIGHT = 178

CERAMIC = ("ceramic", "#784C34")
TRIM = ("ceramic", "#5A3622")


def build():
    parts = []
    with s3d.facets(10):
        # Main hollowed ceramic mug body
        outer = s3d.at(s3d.material(s3d.cylinder("moai_mug_body", DIAM, HEIGHT), *CERAMIC), z=0)
        cavity = s3d.at(s3d.cylinder("mug_cavity", DIAM - 20, HEIGHT - 16), z=16)
        mug = s3d.cut(outer, cavity)
        rim = s3d.at(s3d.material(s3d.torus("mug_top_rim", DIAM, 10), *TRIM), z=HEIGHT - 12)
        parts.extend([mug, rim])

    # Carved Moai facial features: brow ridge, nose, chin/mouth
    brow = s3d.at(s3d.material(s3d.box("moai_brow_ridge", 62, 14, 18), *TRIM), y=-35, z=126)
    nose = s3d.at(s3d.material(s3d.wedge("moai_nose", 20, 18, 46), *CERAMIC), y=-38, z=78)
    mouth = s3d.at(s3d.material(s3d.box("moai_mouth_lip", 42, 12, 12), *TRIM), y=-35, z=42)
    parts.extend([brow, nose, mouth])
    return s3d.assembly("tiki_mug_moai_carved", *parts)
