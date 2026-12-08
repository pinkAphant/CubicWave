"""Salon hairdryer with oversized pronged curl-diffuser bowl seated at z=0."""
import sand3d as s3d

DARK = ("plastic", "#2E323A")
WHITE = ("glossy_plastic", "#E8ECEF")
CHROME = ("chrome", "#D4DCE2")


def build():
    parts = []
    with s3d.facets(20):
        # Oversized pronged curl-diffuser bowl (axis along X, z=118)
        bowl = s3d.at(s3d.material(s3d.cone("diffuser_bowl", 136, 108, d2=255), *DARK), x=100, z=118, ry=90)
        parts.append(bowl)
        # 8 diffuser prongs radiating from the bowl rim
        for i in range(8):
            prong = s3d.at(s3d.material(s3d.box(f"diffuser_prong_{i}", 12, 12, 48), *DARK), x=207, y=0, z=118)
            parts.append(s3d.at(prong, ry=i * 45, anchor="+Z"))
        # Glossy white handle (z=0..118)
        handle = s3d.at(s3d.material(s3d.box("dryer_handle", 38, 34, 118), *WHITE), x=-108, z=0)
        parts.append(handle)
        # Tactile cool-shot trigger
        trigger = s3d.at(s3d.material(s3d.box("cool_shot_trigger", 12, 20, 26), *DARK), x=-83, z=76)
        parts.append(trigger)
        # Chrome barrel neck connecting handle to diffuser bowl
        neck = s3d.at(s3d.material(s3d.cylinder("chrome_neck", 68, 100), *CHROME), x=-89, z=118, ry=90)
        parts.append(neck)
    return s3d.assembly("hairdryer_diffuser_bowl", *parts)
