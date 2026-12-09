"""85x130x230 mm 1-quart synthetic motor oil bottle seated at z=0:
plastic offset-neck quart bottle with painted_metal cap and front label recess."""
import sand3d as s3d

BLACK = ("plastic", "#242628")
GOLD = ("painted_metal", "#d89a24")


def build():
    with s3d.facets(10):
        body = s3d.at(s3d.material(s3d.cylinder("quart_body", 85, 175), *BLACK), z=0)
        shoulder = s3d.at(s3d.material(s3d.cone("bottle_shoulder", 85, 30, d2=34), *BLACK), z=175)
        neck = s3d.at(s3d.material(s3d.cylinder("bottle_neck", 34, 15), *BLACK), z=205)
        cap = s3d.at(s3d.material(s3d.cylinder("oil_cap", 40, 10), *GOLD), z=220)
    label = s3d.at(s3d.material(s3d.box("front_label", 56, 10, 110), *GOLD), y=-38, z=45)
    return s3d.assembly("longdrive_motor_oil_bottle_1l", body, shoulder, neck, cap, label)
