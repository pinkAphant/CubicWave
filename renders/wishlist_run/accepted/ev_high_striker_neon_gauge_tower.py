"""Retro neon high-striker gauge tower with stepped meter, lever pad, and mallet rack."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#1D2434")
NEON_PINK = ("light", "#FF44AA")
NEON_CYAN = ("light", "#38E8FF")
CHROME = ("chrome", "#D8E0E8")
RUBBER = ("rubber", "#22252A")

WIDTH = 1050
DEPTH = 1400
HEIGHT = 3600


def build():
    parts = []
    # Wide stepped base seated at z=0
    base_1 = s3d.at(s3d.material(s3d.box("fairground_base_1", 1050, 1400, 120), *DARK_METAL), z=0)
    base_2 = s3d.at(s3d.material(s3d.box("fairground_base_2", 820, 1160, 100), *DARK_METAL), z=120)
    parts.extend([base_1, base_2])

    # Main vertical column (z=220 .. 3480) + top cap (z=3480..3600)
    with s3d.facets(12):
        column = s3d.at(
            s3d.material(s3d.cylinder("striker_column", 220, 3260), *DARK_METAL),
            y=180,
            z=220,
        )
        top_cap = s3d.at(
            s3d.material(s3d.cylinder("striker_top_cap", 280, 120), *NEON_PINK),
            y=180,
            z=3480,
        )
        parts.extend([column, top_cap])

    # Stepped neon meter segments on front of column
    for i in range(6):
        seg = s3d.at(
            s3d.material(s3d.box(f"neon_meter_seg_{i}", 160, 40, 180), *(NEON_PINK if i % 2 == 0 else NEON_CYAN)),
            x=-220,
            y=180,
            z=1100 + i * 340,
        )
        parts.append(seg)

    # Spring-loaded lever pad on side arm
    arm = s3d.at(s3d.material(s3d.box("lever_support_arm", 420, 120, 80), *DARK_METAL), x=-280, y=180, z=860)
    lever_pad = s3d.at(s3d.material(s3d.box("spring_lever_pad", 260, 220, 60), *NEON_CYAN), x=-380, y=180, z=940)
    parts.extend([arm, lever_pad])

    # Mallet rack + 3 hanging mallets on +X side
    rack = s3d.at(s3d.material(s3d.box("mallet_rack_bar", 60, 480, 60), *CHROME), x=240, y=180, z=1480)
    parts.append(rack)
    with s3d.facets(8):
        for i, my in enumerate([-40, 180, 400]):
            mallet_rod = s3d.at(
                s3d.material(s3d.cylinder(f"mallet_rod_{i}", 24, 320), *CHROME),
                x=240,
                y=my,
                z=1200,
            )
            mallet_head = s3d.at(
                s3d.material(s3d.cylinder(f"mallet_head_{i}", 110, 140), *RUBBER),
                x=170,
                y=my,
                z=1120,
                ry=90,
            )
            parts.extend([mallet_rod, mallet_head])

    return s3d.assembly("ev_high_striker_neon_gauge_tower", *parts)
