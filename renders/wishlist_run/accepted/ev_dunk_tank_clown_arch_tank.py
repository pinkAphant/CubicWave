"""Stylized low-poly carnival clown-arch dunk tank seated at z=0 (2050x1650x2750 mm)."""
import sand3d as s3d

PINE = ("pine", "#F0C832")
RED = ("painted_metal", "#E03828")
BLUE = ("painted_metal", "#2A68B8")
STEEL = ("steel", "#343A42")
WATER = ("water", "#2E96D4")


def build():
    parts = []
    # Painted carnival pine arch backdrop (open archway)
    parts.append(s3d.at(s3d.material(s3d.box("arch_pillar_l", 220, 220, 2500), *PINE), x=-815, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arch_pillar_r", 220, 220, 2500), *PINE), x=815, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("arch_lintel", 1850, 220, 250), *PINE), z=2500))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown", 620, 240, 200), *RED), z=2750 - 200))

    # Cylindrical dunk tank with water surface
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_body", 1180, 1120), *BLUE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_water", 1120, 40), *WATER), z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_rim", 1240, 60), *STEEL), z=1120))

    # Oversized red target bell on standpipe + splash guard
    parts.append(s3d.at(s3d.material(s3d.box("bell_standpipe", 80, 80, 1320), *STEEL), x=680, z=0))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("target_bell", 340), *RED), x=680, z=1320))
    parts.append(s3d.at(s3d.material(s3d.box("splash_guard", 120, 120, 1400), *RED), x=-680, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("splash_guard_arm", 220, 60, 60), *RED), x=-620, z=1340))

    return s3d.assembly("ev_dunk_tank_clown_arch_tank", *parts)
