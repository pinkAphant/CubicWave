"""Ancient Zarosian Crook Staff with shepherd-crook hook and purple crystal."""
import sand3d as s3d

SHAFT_MAT = ("steel", "#282430")
HOOK_MAT = ("brass", "#C89844")
GEM_MAT = ("light", "#A848FF")


def build():
    parts = []
    with s3d.facets(10):
        # Fluted dark shaft seated at z=0
        base_collar = s3d.at(s3d.material(s3d.cylinder("staff_base_collar", 64, 48), *SHAFT_MAT), z=0)
        shaft = s3d.at(s3d.material(s3d.cylinder("staff_shaft", 42, 1520), *SHAFT_MAT), z=48)
        parts.extend([base_collar, shaft])

        # Wide brass shepherd-crook hook curving at top (z=1568..1820)
        hook_neck = s3d.at(s3d.material(s3d.cylinder("crook_neck", 44, 110), *HOOK_MAT), z=1568)
        hook_arc = s3d.at(s3d.material(s3d.torus("crook_hook_arc", 176, 36), *HOOK_MAT), z=1632)
        hook_tip = s3d.at(s3d.material(s3d.cone("crook_hook_tip", 36, 64, d2=12), *HOOK_MAT), x=88, z=1756)
        parts.extend([hook_neck, hook_arc, hook_tip])

        # Suspended glowing purple crystal inside the crook hook
        gem = s3d.at(s3d.material(s3d.cone("zarosian_crystal", 48, 110, d2=0), *GEM_MAT), z=1640)
        parts.append(gem)

    return s3d.assembly("wizard_staff_ancient_crook", *parts)
