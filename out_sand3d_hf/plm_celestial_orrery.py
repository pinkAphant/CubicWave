"""Marble and brass celestial orrery with an articulated revolute armillary ring, sun core, and plum planets."""
import sand3d as s3d

MARBLE = ("marble", "#2E2633")
BRASS = ("brass", "#D8AC52")
SUN_LIGHT = ("light", "#FFCC66")
PLUM_PLANET = ("glossy_plastic", "#6A2558")
MOONSTONE = ("ceramic", "#D7D2E2")

BASE_D = 320
PED_H = 180


def build():
    parts = []
    with s3d.facets(12):
        # Stepped marble plinth & brass column
        plinth = s3d.at(s3d.material(s3d.cylinder("orrery_plinth", BASE_D, 48), *MARBLE), z=0)
        step = s3d.at(s3d.material(s3d.cylinder("orrery_step", BASE_D - 70, 36), *BRASS), z=48)
        column = s3d.at(s3d.material(s3d.cylinder("orrery_column", 72, PED_H - 84), *MARBLE), z=84)
        collar = s3d.at(s3d.material(s3d.cylinder("orrery_collar", 110, 28), *BRASS), z=PED_H)
        parts.extend([plinth, step, column, collar])

        # Central sun core & stationary outer meridian ring
        center_z = PED_H + 28 + 200  # 408
        stem = s3d.at(s3d.material(s3d.cylinder("sun_stem", 22, 200), *BRASS), z=PED_H + 28)
        sun = s3d.at(s3d.material(s3d.sphere("sun_core", 92), *SUN_LIGHT), z=center_z - 46)
        outer_meridian = s3d.at(s3d.material(s3d.torus("outer_meridian_ring", 400, 18), *BRASS), z=center_z - 200, rx=90)
        parts.extend([stem, sun, outer_meridian])

        # Articulated rotating armillary ring & orbiting plum planets (revolute around Z on collar)
        inner_ring = s3d.at(s3d.material(s3d.torus("inner_armillary_ring", 300, 16), *BRASS), z=center_z - 150, rx=65)
        arm_1 = s3d.at(s3d.material(s3d.box("planet_arm_0", 140, 14, 14), *BRASS), x=70, y=0, z=center_z - 7)
        planet_1 = s3d.at(s3d.material(s3d.sphere("plum_planet_0", 48), *PLUM_PLANET), x=140, y=0, z=center_z - 24)
        arm_2 = s3d.at(s3d.material(s3d.box("planet_arm_1", 190, 14, 14), *BRASS), x=-95, y=0, z=center_z - 7)
        planet_2 = s3d.at(s3d.material(s3d.sphere("moonstone_planet_1", 36), *MOONSTONE), x=-190, y=0, z=center_z - 18)

        orrery_rotor = s3d.group("orrery_rotor", inner_ring, arm_1, planet_1, arm_2, planet_2)
        parts.append(s3d.joint("armillary_spin", orrery_rotor, on=s3d.bbox(collar, "+Z"), kind="revolute", axis="Z", range=(-180, 180)))

    return s3d.assembly("plm_celestial_orrery", *parts)
