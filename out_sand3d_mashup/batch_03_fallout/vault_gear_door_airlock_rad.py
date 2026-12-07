"""Radiation-lock pressurized decontamination gear door (2600x820x2600mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#384E5A")
YELLOW = ("painted_metal", "#E0B838")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 2600, 820, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 820, 2420), *CONCRETE), x=-1120, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 820, 2420), *CONCRETE), x=1120, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 2600, 820, 320), *CONCRETE), z=2280))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 2080), *YELLOW), x=-1120, y=-416, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 2080), *YELLOW), x=1120, y=-416, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 12, 92, 340, bore=0), *STEEL), y=170, z=1300, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 463, 420), *YELLOW), y=210, z=1300, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 264, 480), *DARK), y=240, z=1300, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-430, z=2420))
    return s3d.assembly("vault_gear_door_airlock_rad", *parts)
