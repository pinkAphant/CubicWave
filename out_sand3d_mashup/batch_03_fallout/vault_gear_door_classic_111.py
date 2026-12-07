"""Classic Vault-Tec 12-tooth round blast gear door in concrete frame (3200x900x3200mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#4B5662")
YELLOW = ("painted_metal", "#D6AE32")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 3200, 900, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 900, 3020), *CONCRETE), x=-1420, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 900, 3020), *CONCRETE), x=1420, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 3200, 900, 320), *CONCRETE), z=2880))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 2680), *YELLOW), x=-1420, y=-456, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 2680), *YELLOW), x=1420, y=-456, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 12, 110, 340, bore=0), *STEEL), y=170, z=1600, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 554, 420), *YELLOW), y=210, z=1600, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 316, 480), *DARK), y=240, z=1600, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-470, z=3020))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_l", 140, 1536), *DARK), x=-1160, y=-330, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_r", 140, 1536), *DARK), x=1160, y=-330, z=180))
    return s3d.assembly("vault_gear_door_classic_111", *parts)
