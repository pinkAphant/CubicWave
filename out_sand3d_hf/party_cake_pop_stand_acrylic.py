import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 260, 190, 160
GLASS = ("glass", "#e6f4f8")
STICK = ("fabric", "#faf7f2")
PASTELS = ("#f472b6", "#38bdf8")
SPRINKLES = ("#facc15", "#faf7f2")


def build():
    parts = [
        s3d.at(s3d.material(s3d.box("acrylic_lower_display_step", 260, 190, 18), *GLASS), z=0),
        s3d.at(s3d.material(s3d.box("acrylic_upper_display_step", 220, 130, 18), *GLASS), y=20, z=70),
    ]
    for x in (-85, 85):
        parts.append(s3d.at(s3d.material(s3d.box(f"acrylic_riser_{x}", 20, 100, 52), *GLASS), x=x, y=20, z=18))
    for row in range(2):
        for col in range(6):
            i = row * 6 + col
            x = -100 + col * 40
            y = -50 if row == 0 else 45
            shelf_z = 18 if row == 0 else 88
            stick_h = 72 if row == 0 else 37
            color = PASTELS[(col + row) % 2]
            with s3d.facets(8):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cake_pop_stick_{i+1}", 10, stick_h), *STICK), x=x, y=y, z=shelf_z))
            with s3d.facets(4):
                parts.append(s3d.at(s3d.material(s3d.sphere(f"sprinkle_cake_pop_{i+1}", 34), "ceramic", color), x=x, y=y, z=shelf_z + stick_h))
            if i % 4 == 0:
                parts.append(s3d.at(s3d.material(s3d.box(f"cake_pop_sprinkle_{i+1}", 10, 10, 10), "ceramic", SPRINKLES[i % 2]), x=x, y=y - 17, z=shelf_z + stick_h + 15, rz=25))
    return s3d.assembly("party_cake_pop_stand_acrylic", *parts)
