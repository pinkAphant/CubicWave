"""Crooked Victorian haunted streetlamp with bent post and hanging amber lantern."""
import sand3d as s3d

STEEL = ("steel", "#22252A")
AMBER = ("light", "#FF9824")

HEIGHT = 2350


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal fluted plinth seated at z=0
        plinth = s3d.at(s3d.material(s3d.cylinder("plinth_base", 420, 120), *STEEL), z=0)
        flutes = []
        for i in range(8):
            flutes.append(s3d.at(s3d.material(s3d.cylinder(f"flute_{i}", 48, 120), *STEEL), x=186, z=0, rz=i * 45))
        collar = s3d.at(s3d.material(s3d.cylinder("plinth_collar", 240, 60), *STEEL), z=120)
        parts.extend([plinth, *flutes, collar])

        # Slightly bent cast-iron post (lower straight, upper offset)
        post_low = s3d.at(s3d.material(s3d.cylinder("post_lower", 96, 1100), *STEEL), z=180)
        post_mid = s3d.at(s3d.material(s3d.cylinder("post_bend", 96, 220), *STEEL), x=45, z=1260, ry=12)
        post_up = s3d.at(s3d.material(s3d.cylinder("post_upper", 84, 620), *STEEL), x=110, z=1440)
        parts.extend([post_low, post_mid, post_up])

        # Scrolled crossarm reaching out to -X
        crossarm = s3d.at(s3d.material(s3d.box("crossarm", 340, 44, 44), *STEEL), x=-40, z=2020)
        scroll = s3d.at(s3d.material(s3d.box("crossarm_scroll", 44, 44, 140), *STEEL), x=-186, z=1920)
        parts.extend([crossarm, scroll])

        # Hanging hexagonal amber lantern at x=-186
        chain = s3d.at(s3d.material(s3d.cylinder("lantern_chain", 20, 120), *STEEL), x=-186, z=1920)
        cap = s3d.at(s3d.material(s3d.cone("lantern_cap", 160, 90, d2=40), *STEEL), x=-186, z=1830)
        glow = s3d.at(s3d.material(s3d.cylinder("lantern_glow", 120, 160), *AMBER), x=-186, z=1670)
        base = s3d.at(s3d.material(s3d.cone("lantern_base", 40, 60, d2=140), *STEEL), x=-186, z=1610)
        finial = s3d.at(s3d.material(s3d.cone("lantern_finial", 60, 80, d2=10), *STEEL), x=-186, z=1530)
        parts.extend([chain, cap, glow, base, finial])

    return s3d.assembly("sd_spooky_streetlamp_crooked_victorian_lamp", *parts)
