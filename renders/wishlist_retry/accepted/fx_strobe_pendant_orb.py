"""Clustered chrome multi-lens club strobe pendant seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C0C8D0")
STROBE = ("light", "#FFE45E")


def build():
    parts = []
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("strobe_base", 340, 80), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("strobe_stem", 60, 120), *CHROME), z=80))
        parts.append(s3d.at(s3d.material(s3d.sphere("strobe_orb", 240), *STROBE), z=120))
    return s3d.assembly("fx_strobe_pendant_orb", *parts)
