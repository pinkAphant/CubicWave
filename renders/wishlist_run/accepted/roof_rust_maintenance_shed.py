"""Rooftop industrial rusted_ind maintenance shed seated at z=0: weathered rust (#8a432b) and slate gray (#4f565e) compact rooftop elevator-machine penthouse shed with louvered vent and door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("painted_metal", "#8A432B")
SLATE = ("painted_metal", "#4F565E")
DARK = ("steel", "#2B2E33")

W, D, H = 1500, 1900, 2100


def build():
    parts = []
    # Compact rusted penthouse shed with sloped roof
    parts.append(s3d.material(s3d.box("shed_floor", W, D, 80), *SLATE))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall", W, 60, H - 80), *RUST), y=D // 2 - 30, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 60, D - 60, H - 80), *RUST), x=-W // 2 + 30, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 60, D - 60, H - 80), *RUST), x=W // 2 - 30, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_wall_l", 450, 60, H - 80), *RUST), x=-525, y=-D // 2 + 30, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_wall_r", 450, 60, H - 80), *RUST), x=525, y=-D // 2 + 30, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("front_lintel", 600, 60, H - 1980), *RUST), y=-D // 2 + 30, z=1880))
    parts.append(s3d.at(s3d.material(s3d.box("shed_roof", W + 80, D + 80, 100), *SLATE), z=H - 100))
    # Louvered vent box on side
    parts.append(s3d.at(s3d.material(s3d.box("vent_box", 120, 600, 500), *DARK), x=W // 2 + 60, z=1200))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"louver_{i}", 30, 540, 40), *SLATE), x=W // 2 + 120, z=1280 + i * 110))
    asm = s3d.assembly("roof_rust_maintenance_shed", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
