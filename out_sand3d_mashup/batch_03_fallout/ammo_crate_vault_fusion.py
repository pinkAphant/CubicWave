"""Yellow-striped Vault-Tec fusion-cell transport case (680x440x380mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B5282")
TRIM = ("painted_metal", "#E0B432")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#C89E42")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 90, 440, 48), *STEEL), x=-220, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 90, 440, 48), *STEEL), x=220, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_box", 680, 440, 252), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 698, 458, 80), *TRIM), z=300))
    parts.append(s3d.at(s3d.material(s3d.box("band_l", 48, 464, 320), *STEEL), x=-227, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("band_r", 48, 464, 320), *STEEL), x=226, z=48))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_l", 46, 26, 90), *BRASS), x=-170, y=-230, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("clasp_r", 46, 26, 90), *BRASS), x=170, y=-230, z=250))
    return s3d.assembly("ammo_crate_vault_fusion", *parts)
