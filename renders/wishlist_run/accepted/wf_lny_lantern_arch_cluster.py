"""Triple-cluster street arch lantern span with central palace lantern and twin silk globes."""
import sand3d as s3d

METAL = ("painted_metal", "#B51E1E")
GOLD = ("brass", "#D6A84C")
GLOW = ("light", "#FFE296")
SILK = ("fabric", "#F5E6CC")


def build():
    parts = []
    # Arched painted_metal crossbar (1200 x 380 x 720)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_post_{sx}", 48, 48, 420), *METAL), x=sx * 576, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"arch_arm_{sx}", 580, 48, 48), *METAL), x=sx * 310, z=420))
    parts.append(s3d.at(s3d.material(s3d.box("arch_crown", 120, 120, 48), *METAL), z=440))

    # Central 420 mm palace lantern (z = 220..640)
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("palace_glow", 220, 320), *GLOW), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("palace_cap_bot", 260, 36), *GOLD), z=190))
        parts.append(s3d.at(s3d.material(s3d.cylinder("palace_cap_top", 260, 36), *GOLD), z=540))
        parts.append(s3d.at(s3d.material(s3d.cone("palace_roof", 280, 100, d2=40), *METAL), z=576))
        parts.append(s3d.at(s3d.material(s3d.cylinder("palace_finial", 24, 44), *GOLD), z=676))

        # Two flanking 280 mm silk globe lanterns (z = 220..500)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"silk_globe_{sx}", 280), *SILK), x=sx * 420, z=220))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"silk_cap_{sx}", 120, 32), *GOLD), x=sx * 420, z=490))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"silk_tassel_{sx}", 24, 60), *METAL), x=sx * 420, z=168))

    return s3d.assembly("wf_lny_lantern_arch_cluster", *parts)
