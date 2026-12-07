"""Classic handheld personal wand massager on charging cradle with silicone head (90x90x310 mm)."""
import sand3d as s3d

CRADLE = ("plastic", "#2A2D34")
HANDLE = ("glossy_plastic", "#F4F2EE")
COLLAR = ("rubber", "#D8D4CE")
HEAD = ("rubber", "#F7F5F2")
BTN = ("brass", "#D9A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cone("wand_cradle", 86, 36, 56), *CRADLE))
        parts.append(s3d.at(s3d.material(s3d.cone("wand_handle", 40, 185, 48), *HANDLE), z=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flex_neck", 36, 34), *COLLAR), z=205))
        parts.append(s3d.at(s3d.material(s3d.sphere("massage_head", 66), *HEAD), z=238))
    parts.append(s3d.at(s3d.material(s3d.box("power_btn", 14, 8, 18), *BTN), y=-22, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("speed_btn", 12, 8, 12), *BTN), y=-23, z=146))
    return s3d.assembly("nightstand_wand_massager_classic", *parts)
