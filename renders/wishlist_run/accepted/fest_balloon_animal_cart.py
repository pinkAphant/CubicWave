"""Street busker balloon-twisting cart with helium tank and balloon dog."""
import sand3d as s3d

YELLOW = ("painted_metal", "#FACC15")
GREEN = ("painted_metal", "#10B981")
PINK = ("plastic", "#EC4899")
BLUE = ("plastic", "#38BDF8")
BLACK = ("painted_metal", "#1E293B")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{sx}", 220, 44), *BLACK), x=sx * 436, z=110, ry=90)
            parts.append(wheel)

    # Open-top cart body seated on axle bar at z=220
    axle = s3d.at(s3d.material(s3d.box("cart_axle_bar", 880, 60, 40), *BLACK), z=220)
    cart_floor = s3d.at(s3d.material(s3d.box("cart_floor", 820, 480, 36), *YELLOW), z=260)
    cart_back = s3d.at(s3d.material(s3d.box("cart_back_wall", 820, 36, 320), *YELLOW), y=222, z=296)
    cart_side_l = s3d.at(s3d.material(s3d.box("cart_side_l", 36, 444, 320), *YELLOW), x=-392, z=296)
    cart_side_r = s3d.at(s3d.material(s3d.box("cart_side_r", 36, 444, 320), *YELLOW), x=392, z=296)
    parts.extend([axle, cart_floor, cart_back, cart_side_l, cart_side_r])

    # Push handles extending to y=-460 (total Y = 560 mm)
    for sx in (-1, 1):
        handle = s3d.at(s3d.material(s3d.box(f"push_handle_{sx}", 32, 280, 32), *BLACK), x=sx * 340, y=-320, z=580)
        parts.append(handle)

    # Helium cylinder inside cart
    with s3d.facets(8):
        tank = s3d.at(s3d.material(s3d.cylinder("helium_tank", 180, 480), *GREEN), x=-220, y=40, z=296)
        valve = s3d.at(s3d.material(s3d.cylinder("tank_valve", 48, 60), *BLACK), x=-220, y=40, z=776)
        parts.extend([tank, valve])

    # Rack of long twisting balloons standing upright in holder block
    rack_block = s3d.at(s3d.material(s3d.box("balloon_rack_block", 240, 120, 60), *BLACK), x=140, y=40, z=616)
    parts.append(rack_block)
    with s3d.facets(6):
        for i, (bx, mat) in enumerate([(60, PINK), (120, BLUE), (180, PINK), (240, BLUE)]):
            stick = s3d.at(s3d.material(s3d.cylinder(f"balloon_stick_{i}", 14, 420), *BLACK), x=bx, y=40, z=676)
            balloon = s3d.at(s3d.material(s3d.cylinder(f"twist_balloon_{i}", 64, 260), *mat), x=bx, y=40, z=1096)
            parts.extend([stick, balloon])

    # Finished balloon dog sitting on front rim of cart (z=616..780)
    dog_body = s3d.at(s3d.material(s3d.box("balloon_dog_body", 180, 80, 90), *PINK), x=0, y=-220, z=616)
    dog_head = s3d.at(s3d.material(s3d.box("balloon_dog_head", 80, 70, 74), *PINK), x=90, y=-220, z=680)
    dog_ear_l = s3d.at(s3d.material(s3d.box("balloon_dog_ear_l", 24, 24, 40), *BLUE), x=70, y=-250, z=740)
    dog_ear_r = s3d.at(s3d.material(s3d.box("balloon_dog_ear_r", 24, 24, 40), *BLUE), x=70, y=-190, z=740)
    parts.extend([dog_body, dog_head, dog_ear_l, dog_ear_r])

    return s3d.assembly("fest_balloon_animal_cart", *parts)
