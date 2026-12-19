"""Classic metal desktop stapler with hinged top arm, 168x42x64 mm."""
import sand3d as s3d

RED = ("painted_metal", "#C92A34")
CHROME = ("chrome", "#D4DAE0")
RUBBER = ("rubber", "#26282C")


def build():
    pad = s3d.at(s3d.material(s3d.box("rubber_bottom_pad", 168, 42, 8), *RUBBER), z=0)
    anvil = s3d.at(s3d.material(s3d.box("chrome_anvil_base", 160, 38, 14), *CHROME), z=8)
    with s3d.facets(8):
        hinge = s3d.at(s3d.material(s3d.cylinder("chrome_hinge_barrel", 14, 150), *CHROME),
                       x=-75, y=0, z=49, ry=90)
    arm = s3d.at(s3d.material(s3d.box("stapler_top_arm", 168, 42, 22), *RED), z=22)
    s3d.chamfer(arm, 4, edges="all")
    s3d.joint("stapler_arm_hinge", arm, on=s3d.bbox(anvil, "+X+Z"),
              kind="revolute", axis="X", range=(0, 30))
    return s3d.assembly("stapler_metal_swing", pad, anvil, hinge, arm)
