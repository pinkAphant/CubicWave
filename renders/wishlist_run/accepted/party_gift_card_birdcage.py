"""Vintage white wire birdcage wedding/birthday card box with hinged door."""
import sand3d as s3d

WHITE = ("painted_metal", "#FAF7F2")
PINK = ("fabric", "#F472B6")
GOLD = ("painted_metal", "#E5B83B")


def build():
    parts = []
    with s3d.facets(8):
        # Base plinth and wire cage floor
        base = s3d.at(s3d.material(s3d.cylinder("cage_base_plinth", 240, 24), *WHITE), z=0)
        floor = s3d.at(s3d.material(s3d.cylinder("cage_floor", 220, 12), *WHITE), z=24)
        parts.extend([base, floor])

        # 8 vertical wire bars (skip front -Y where the door goes)
        for i in range(8):
            if i == 6:
                continue
            ang = i * 45
            bx = int(round(104 * __import__("math").sin(__import__("math").radians(ang))))
            by = int(round(-104 * __import__("math").cos(__import__("math").radians(ang))))
            bar = s3d.at(s3d.material(s3d.cylinder(f"cage_bar_{i}", 10, 220), *WHITE), x=bx, y=by, z=36)
            parts.append(bar)

        # Stacked pink gift envelopes inside
        for i in range(3):
            env = s3d.at(s3d.material(s3d.box(f"gift_envelope_{i}", 110, 70, 16), *PINK), z=36 + i * 18, rz=i * 12)
            parts.append(env)

        # Slotted domed roof
        with s3d.facets(8):
            dome = s3d.at(s3d.material(s3d.dome("cage_domed_roof", 220, 120), *WHITE), z=256)
            finial = s3d.at(s3d.material(s3d.sphere("roof_finial", 24), *GOLD), z=356)
            parts.extend([dome, finial])

        # Hinged side door on -Y
        door_frame = s3d.at(s3d.material(s3d.box("door_frame", 76, 10, 220), *WHITE), y=-104, z=36)
        door_bars = [
            s3d.at(s3d.material(s3d.box(f"door_bar_{i}", 8, 8, 220), *WHITE), x=-24 + i * 16, y=-104, z=36)
            for i in range(4)
        ]
        door_group = s3d.group("door_hinge_group", door_frame, *door_bars)
        parts.append(s3d.joint("door_hinge", door_group, on=s3d.bbox(base, "-Y-Z"), kind="revolute", axis="Z", range=(0, 105)))

    return s3d.assembly("party_gift_card_birdcage", *parts)
