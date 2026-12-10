"""Vice City C12 star_island boardwalk bench seated at z=0: terracotta (#c96a4b) and ivory stucco (#f0e9dc) palm-avenue boardwalk bench with curved armrests and trash bin. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TERRA = ("concrete", "#C96A4B")
IVORY = ("concrete", "#F0E9DC")
STEEL = ("brushed_steel", "#B8C0C8")
DARK = ("painted_metal", "#2A2E34")

W, D, H = 1600, 650, 850


def build():
    parts = []
    # twin stucco plinth legs
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"plinth_{sx}", 120, 520, 400), *IVORY), x=sx, z=0))
    # terracotta seat slab
    parts.append(s3d.at(s3d.material(s3d.box("seat_slab", W, D, 60), *TERRA), z=400))
    # backrest: stucco frame + terracotta slats
    parts.append(s3d.at(s3d.material(s3d.box("back_frame", W, 60, 450), *IVORY), y=295, z=400))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"back_slat_{i}", W - 80, 40, 90), *TERRA), y=255, z=470 + i * 130))
    # curved armrests: quarter-torus arcs rising from the seat
    with s3d.facets(8):
        for sx in (-740, 740):
            parts.append(s3d.at(s3d.material(s3d.torus(f"armrest_{sx}", 240, 36), *STEEL), x=sx, y=60, z=460, rx=90))
    # side trash bin on the right end
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bin_body", 260, 620), *DARK), x=620, y=-420, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bin_lid", 280, 40), *STEEL), x=620, y=-420, z=620))
    return s3d.assembly("vice_star_boardwalk_bench", *parts)
