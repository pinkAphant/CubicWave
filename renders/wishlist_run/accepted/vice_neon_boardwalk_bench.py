"""Vice City C12 sunset_neon boardwalk bench seated at z=0: deep purple (#3c1e5c) with glowing magenta (#ff2e93) and cyan (#00f0ff) neon palm-avenue boardwalk bench with curved armrests and trash bin. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

PURPLE = ("painted_metal", "#3C1E5C")
MAGENTA = ("light", "#FF2E93")
CYAN = ("light", "#00F0FF")
STEEL = ("brushed_steel", "#2A2E38")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-280, 280):
            for sy in (-620, 620):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{sx}_{sy}", 48, 420), *STEEL), x=sx, y=sy, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("seat", 650, 1600, 60), *PURPLE), z=420))
        parts.append(s3d.at(s3d.material(s3d.box("backrest", 650, 60, 420), *PURPLE), y=770, z=480))
        parts.append(s3d.at(s3d.material(s3d.box("neon_seat_edge", 660, 1610, 24), *MAGENTA), z=440))
        parts.append(s3d.at(s3d.material(s3d.box("neon_back_edge", 660, 24, 24), *CYAN), y=770, z=880))
        for sx in (-300, 300):
            parts.append(s3d.at(s3d.material(s3d.box(f"arm_{sx}", 50, 120, 220), *PURPLE), x=sx, y=-560, z=480))
            parts.append(s3d.at(s3d.material(s3d.box(f"arm_neon_{sx}", 56, 126, 24), *CYAN), x=sx, y=-560, z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trash_bin", 260, 620), *PURPLE), x=0, y=-920, z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("bin_neon", 260, 24), *MAGENTA), x=0, y=-920, z=580))
    return s3d.assembly("vice_neon_boardwalk_bench", *parts)
