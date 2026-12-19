"""Ceremonial Holika Dahan stacked-log bonfire pyre seated at z=0."""
import sand3d as s3d

BARK = ("bark", "#5C3D24")
EMBER = ("light", "#FF6A1A")


def build():
    parts = []
    with s3d.facets(8):
        # 6 crisscrossed timber logs leaning into central pole
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pyre_log_{i}", 110, 1320), *BARK), x=0, y=0, z=120, rx=62, rz=i * 60))
        # Central vertical pole
        parts.append(s3d.at(s3d.material(s3d.cylinder("central_pole", 90, 1520), *BARK), z=0))
        # Glowing ember core at base
        parts.append(s3d.at(s3d.material(s3d.sphere("ember_core", 420), *EMBER), z=60))
    return s3d.assembly("wf_holi_holika_bonfire_pyre", *parts)
