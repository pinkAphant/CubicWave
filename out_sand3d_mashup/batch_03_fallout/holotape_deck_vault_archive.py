"""Vault-Tec blue-steel overseer archival holotape deck (740x560x1460mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2B4F7E")
TRIM = ("painted_metal", "#E0B432")
STEEL = ("steel", "#262A2E")
CHROME = ("chrome", "#CFD6DC")
GLOW = ("light", "#4EFF8A")
GLASS = ("glass", "#DCEEF2")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_base", 740, 560, 80), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_bay", 710, 530, 759), *BODY), z=80))
    parts.append(s3d.at(s3d.material(s3d.wedge("upper_console", 710, 530, 621, top=268), *BODY), z=839))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_l", 210, 42), *CHROME), x=-140, y=-190, z=1109, rx=74))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spool_r", 210, 42), *CHROME), x=140, y=-190, z=1109, rx=74))
    parts.append(s3d.at(s3d.material(s3d.box("readout_bar", 473, 24, 90), *GLOW), y=-276, z=817))
    return s3d.assembly("holotape_deck_vault_archive", *parts)
