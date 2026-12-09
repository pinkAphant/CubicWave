"""ev_ceremony_props_ribbon_stanchion_pair — 1800x380x980 mm stylized low-poly ceremony props (ribbon stanchion pair) seated at z=0: two chrome ceremonial posts linked by a wide taut satin grand-opening ribbon."""
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
RIBBON = ("fabric", "#D82820")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stanchion_base_{sx}", 380, 40), *CHROME), x=sx * 710, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"stanchion_post_{sx}", 60, 940), *CHROME), x=sx * 710, z=40))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"stanchion_cap_{sx}", 90), *CHROME), x=sx * 710, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("satin_ribbon", 1420, 24, 120), *RIBBON), z=800))
    return s3d.assembly("ev_ceremony_props_ribbon_stanchion_pair", *parts)
