"""1-gallon blue windshield washer fluid jug seated at z=0."""
import sand3d as s3d

BLUE = ("plastic", "#38A8E8")
CAP = ("plastic", "#242628")


def build():
    parts = []
    with s3d.facets(10):
        body = s3d.at(s3d.material(s3d.cylinder("washer_jug_body", 160, 220), *BLUE), z=0)
        shoulder = s3d.at(s3d.material(s3d.cone("washer_jug_shoulder", 160, 50, d2=48), *BLUE), z=220)
        neck = s3d.at(s3d.material(s3d.cylinder("washer_jug_neck", 48, 24), *BLUE), z=270)
        cap = s3d.at(s3d.material(s3d.cylinder("washer_jug_cap", 56, 16), *CAP), z=294)
        parts.extend([body, shoulder, neck, cap])
    # Integral side handle loop
    handle = s3d.at(s3d.material(s3d.box("washer_jug_handle", 24, 44, 120), *BLUE), x=68, z=110)
    parts.append(handle)
    return s3d.assembly("longdrive_windshield_washer_gal", *parts)
