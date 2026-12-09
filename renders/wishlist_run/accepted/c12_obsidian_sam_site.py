"""Rust C12 obsidian skin sam site seated at z=0: volcanic obsidian (#16161a) and molten orange (#ff5a1f) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OBSIDIAN = ('painted_metal', '#16161a')
MOLTEN = ('painted_metal', '#ff5a1f')
STEEL = ('steel', '#34383e')
CONCRETE = ('concrete', '#787a74')
DARK = ('painted_metal', '#23262a')


def build():
    parts = []
    pad = s3d.chamfer(s3d.material(s3d.box('sam_pad', 1200, 1200, 120), *CONCRETE), 18)
    parts.append(s3d.at(pad, z=0))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder('turntable', 620, 180), *STEEL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder('launcher_hub', 420, 520), *OBSIDIAN), z=300))
        for i, (x, y) in enumerate(((-220, -220), (220, -220), (-220, 220), (220, 220))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f'tube_{i}', 180, 760), *OBSIDIAN), x=x, y=y, z=620, rx=18))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f'tube_mouth_{i}', 190, 30), *MOLTEN), x=x, y=y - 115, z=1320, rx=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder('radar_mast', 90, 900), *STEEL), x=420, y=260, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder('radar_dish', 520, 80), *MOLTEN), x=420, y=260, z=1020, rx=90))
    return s3d.assembly('c12_obsidian_sam_site', *parts)
