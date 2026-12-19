"""Ancient Zarosian Crook Staff with shepherd-crook hook and glowing purple crystal."""
import sand3d as s3d

SHAFT_MAT = ("steel", "#282430")
HOOK_MAT = ("brass", "#C89844")
GEM_MAT = ("light", "#A848FF")


def build():
    parts = []
    with s3d.facets(10):
        # Base socket collar seated at z=0
        base_collar = s3d.at(
            s3d.material(s3d.cone("staff_base_socket", 76, 110, d2=56), *SHAFT_MAT),
            z=0,
        )
        # Fluted dark shaft (z=110..1480)
        shaft = s3d.at(
            s3d.material(s3d.cylinder("staff_shaft", 44, 1370), *SHAFT_MAT),
            z=110,
        )
        parts.extend([base_collar, shaft])

        # Brass shepherd-crook hook curving outward and back (top at z=1820)
        hook_pts = [
            (0, 0, 1480),
            (0, 0, 1640),
            (30, 0, 1750),
            (95, 0, 1800),
            (160, 0, 1760),
            (185, 0, 1670),
            (165, 0, 1590),
        ]
        for i in range(len(hook_pts) - 1):
            seg = s3d.material(
                s3d.wire(f"crook_hook_{i}", hook_pts[i : i + 2], 26),
                *HOOK_MAT,
            )
            parts.append(seg)

        # Suspended glowing purple crystal
        chain = s3d.at(
            s3d.material(s3d.cylinder("gem_chain", 10, 110), *HOOK_MAT),
            x=165,
            z=1480,
        )
        gem = s3d.at(
            s3d.material(s3d.cone("zarosian_gem", 56, 110, d2=10), *GEM_MAT),
            x=165,
            z=1480,
            rx=180,
        )
        parts.extend([chain, gem])

    return s3d.assembly("wizard_staff_ancient_crook", *parts)
