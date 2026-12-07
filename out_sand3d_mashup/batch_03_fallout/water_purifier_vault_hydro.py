"""Vault-Tec blue-steel subterranean hydro-processor unit (1740x1120x2080mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#2B5282")
TRIM = ("painted_metal", "#E0B432")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#42EEFF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_base", 1740, 1120, 140), *STEEL), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_l", 680, 1660), *MAIN), x=-435, z=140))
        parts.append(s3d.at(s3d.material(s3d.dome("tank_l_cap", 680, 260), *TRIM), x=-435, z=1800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_r", 680, 1660), *MAIN), x=435, z=140))
        parts.append(s3d.at(s3d.material(s3d.dome("tank_r_cap", 680, 260), *TRIM), x=435, z=1800))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bridge_pipe", 110, 870), *COPPER), x=-435, z=1620, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("sight_glass", 120, 48, 520), *WATER), x=-435, y=-340, z=720))
    return s3d.assembly("water_purifier_vault_hydro", *parts)
