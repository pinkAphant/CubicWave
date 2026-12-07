"""kit_spice_rack_tiered — two-tier open birch spice rack with 8 seated 8-gon glass jars."""
import sand3d as s3d

BIRCH = ("birch", "#D4AE7C")
GLASS = ("glass", "#D9ECEF")
CAP = ("glossy_plastic", "#1E2126")
SPICES = [("sand", "#E0A428"), ("sand", "#B83A26"), ("sand", "#5E7C3A"), ("sand", "#5A4632"),
          ("sand", "#E0A428"), ("sand", "#B83A26"), ("sand", "#5E7C3A"), ("sand", "#5A4632")]


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"side_cheek_{sx}", 12, 140, 220), *BIRCH),
                                x=sx * 144, z=0))
        for tag, zs in (("lower", 0), ("upper", 124)):
            parts.append(s3d.at(s3d.material(s3d.box(f"{tag}_shelf", 276, 140, 12), *BIRCH), z=zs))
            parts.append(s3d.at(s3d.material(s3d.box(f"{tag}_front_rail", 260, 10, 26), *BIRCH),
                                y=-65, z=zs + 12))
        xs = (-105, -35, 35, 105)
        for tier, zj in ((0, 12), (1, 136)):
            for i, x in enumerate(xs):
                n = tier * 4 + i
                parts.append(s3d.material(s3d.at(s3d.cylinder(f"spice_jar_{n}", 58, 64),
                                                 x=x, y=0, z=zj), *GLASS))
                with s3d.facets(6):
                    parts.append(s3d.material(s3d.at(s3d.cylinder(f"spice_core_{n}", 46, 70),
                                                     x=x, y=0, z=zj + 2), *SPICES[n]))
                    parts.append(s3d.material(s3d.at(s3d.cylinder(f"spice_cap_{n}", 58, 20),
                                                     x=x, y=0, z=zj + 64), *CAP))
    return s3d.assembly("kit_spice_rack_tiered", *parts)
