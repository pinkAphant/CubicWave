import sand3d as s3d

DIAMETER = 20
HEIGHT = 86


def build():
    with s3d.facets(12):
        bottle = s3d.cylinder("amber_glass_vial", 20, 54)
        
        bottle = s3d.material(bottle, "glass", color="#A65E24")
        neck = s3d.at(s3d.material(s3d.cylinder("chrome_roller_neck", 16, 8), "chrome", color="#D6DCE2"), z=54)
        ball = s3d.at(s3d.material(s3d.cylinder("roller_ball", 10, 10), "chrome", color="#D6DCE2"), z=57)
        cap = s3d.at(s3d.material(s3d.cylinder("cylindrical_oak_cap", 20, 20), "oak", color="#8A6238"), z=66)
    return s3d.assembly("lip_balm_roller_vial", bottle, neck, ball, cap)
