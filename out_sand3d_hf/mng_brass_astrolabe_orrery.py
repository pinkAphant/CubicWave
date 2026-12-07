"""Celestial brass astrolabe orrery on an octagonal walnut plinth with meridian rings, glowing mango-sun core, and orbiting planets."""
import sand3d as s3d

WALNUT = ("walnut", "#5E3A20")
BRASS = ("brass", "#D8A84E")
COPPER = ("copper", "#C87344")
SUN = ("light", "#FFB830")
CORAL = ("glossy_plastic", "#E5593F")
TEAL = ("glossy_plastic", "#2A9D8F")


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal walnut plinth seated at z = 0
        plinth = s3d.at(
            s3d.material(s3d.cylinder("orrery_walnut_plinth", 380, 70), *WALNUT),
            z=0,
        )
        collar = s3d.at(
            s3d.material(s3d.cylinder("brass_pedestal_collar", 150, 40), *BRASS),
            z=70,
        )
        stem = s3d.at(
            s3d.material(s3d.cylinder("orrery_center_stem", 48, 220), *BRASS),
            z=110,
        )
        parts.extend([plinth, collar, stem])

    with s3d.facets(12):
        # Outer meridian ring centered at z = 260 (spans z = 39..481), equator ring at z = 260 (r = 210)
        outer_ring = s3d.at(
            s3d.material(s3d.torus("meridian_outer_ring", 420, 22), *BRASS),
            z=260, rx=90,
        )
        inner_ring = s3d.at(
            s3d.material(s3d.torus("ecliptic_tilted_ring", 340, 18), *COPPER),
            z=260, rx=65, ry=25,
        )
        equator_ring = s3d.at(
            s3d.material(s3d.torus("horizon_equator_ring", 420, 20), *BRASS),
            z=250,
        )
        parts.extend([outer_ring, inner_ring, equator_ring])

        # Central glowing golden mango-sun sphere centered at z = 260..390
        sun_core = s3d.at(
            s3d.material(s3d.sphere("mango_sun_core", 130), *SUN),
            z=295,
        )
        parts.append(sun_core)

        # Orbiting planet arms + miniature spheres connected from sun_core center (0, 0)
        for i, (px, py, pz, pd, mat) in enumerate((
            (-130, 0, 330, 46, CORAL),
            (150, 0, 340, 56, TEAL),
            (0, -150, 325, 40, COPPER),
        )):
            arm_w = abs(px) + 20 if px != 0 else 14
            arm_d = abs(py) + 20 if py != 0 else 14
            arm = s3d.at(
                s3d.material(s3d.box(f"orbit_arm_{i}", arm_w, arm_d, 14), *BRASS),
                x=px // 2, y=py // 2, z=pz + 12,
            )
            planet = s3d.at(
                s3d.material(s3d.sphere(f"orbit_planet_{i}", pd), *mat),
                x=px, y=py, z=pz,
            )
            parts.extend([arm, planet])

    return s3d.assembly("mng_brass_astrolabe_orrery", *parts)
