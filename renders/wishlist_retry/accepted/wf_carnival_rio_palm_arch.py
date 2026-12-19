"""Tropical palm-frond and hibiscus carnival arch (2400x540x2650 mm)."""
import sand3d as s3d

BARK = ("bark", "#7A5230")
LEAF = ("leaf", "#24A148")
CORAL = ("painted_metal", "#FF5DA2")
GOLD = ("brass", "#E0B43E")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"palm_trunk_{sx}", 150, 2300), *BARK), x=sx * 1080, z=0))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"palm_crown_{sx}", 220), *LEAF), x=sx * 1080, z=2280))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"hibiscus_{sx}", 160), *CORAL), x=sx * 1080, z=2490))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown_beam", 2320, 140, 140), *BARK), z=2260))
    parts.append(s3d.at(s3d.material(s3d.box("arch_gold_trim", 2360, 150, 40), *GOLD), z=2400))
    return s3d.assembly("wf_carnival_rio_palm_arch", *parts)
