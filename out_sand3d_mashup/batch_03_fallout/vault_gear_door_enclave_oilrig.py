"""Enclave obsidian-steel tactical blast gear door (3200x920x3200mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7B76")
STEEL = ("painted_metal", "#24272C")
YELLOW = ("painted_metal", "#B8442A")
DARK = ("steel", "#26292E")
WARN = ("light", "#FF9A28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("threshold_slab", 3200, 920, 180), *CONCRETE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_l", 360, 920, 3020), *CONCRETE), x=-1420, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_pillar_r", 360, 920, 3020), *CONCRETE), x=1420, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("frame_lintel", 3200, 920, 320), *CONCRETE), z=2880))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_l", 140, 24, 2680), *YELLOW), x=-1420, y=-466, z=200))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe_r", 140, 24, 2680), *YELLOW), x=1420, y=-466, z=200))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.gear("vault_cog_disc", 14, 100, 340, bore=0), *STEEL), y=170, z=1600, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_hub_ring", 588, 420), *YELLOW), y=210, z=1600, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_lock_cap", 336, 480), *DARK), y=240, z=1600, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("status_beacon", 140, 80, 90), *WARN), y=-480, z=3020))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_l", 140, 1536), *DARK), x=-1160, y=-340, z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piston_r", 140, 1536), *DARK), x=1160, y=-340, z=180))
    return s3d.assembly("vault_gear_door_enclave_oilrig", *parts)
