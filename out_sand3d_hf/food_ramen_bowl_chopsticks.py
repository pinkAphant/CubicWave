"""Ceramic ramen noodle bowl with broth, narutomaki, soft egg, and resting chopsticks (195x195x130 mm)."""
import sand3d as s3d

BOWL_CERAMIC = ("ceramic", "#23262C")
RIM_ACCENT = ("ceramic", "#8C3226")
BROTH = ("water", "#C87A28")
NOODLES = ("plastic", "#F4D06F")
EGG_WHITE = ("ceramic", "#F2EFE8")
EGG_YOLK = ("plastic", "#F09822")
CHOPSTICK_OAK = ("oak", "#9C6B3B")


def build():
    parts = []
    with s3d.facets(8):
        # Foot ring + flared outer bowl with true hollow interior
        parts.append(s3d.at(s3d.material(s3d.cylinder("bowl_foot_ring", 86, 16), *BOWL_CERAMIC), z=0))
        outer = s3d.at(s3d.material(s3d.cone("bowl_outer", 94, 96, d2=195), *BOWL_CERAMIC), z=14)
        inner_cut = s3d.at(s3d.cone("bowl_inner_cut", 74, 88, d2=173), z=26)
        parts.append(s3d.cut(outer, inner_cut))
        # Red inner lip ring
        parts.append(s3d.at(s3d.material(s3d.torus("bowl_rim_ring", 176, 18), *RIM_ACCENT), z=102))
        # Broth disc + wavy noodle mound inside cavity
        parts.append(s3d.at(s3d.material(s3d.cylinder("ramen_broth", 156, 14), *BROTH), z=68))
        parts.append(s3d.at(s3d.material(s3d.dome("noodle_mound", 118, 28), *NOODLES), x=-8, y=6, z=76))
        # Soft-boiled egg halves
        for ex, ey in ((34, -22), (48, 12)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"egg_white_{ex}", 36, 14), *EGG_WHITE), x=ex, y=ey, z=80))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"egg_yolk_{ex}", 20), *EGG_YOLK), x=ex, y=ey, z=84))
        # Narutomaki fishcake slice
        parts.append(s3d.at(s3d.material(s3d.cylinder("narutomaki", 34, 10), *EGG_WHITE), x=-38, y=-28, z=82))
        # Pair of tapered oak chopsticks resting across the rim
        for cy, rz in ((-12, 8), (12, 12)):
            parts.append(s3d.at(s3d.material(s3d.cone(f"chopstick_{cy}", 10, 195, d2=8), *CHOPSTICK_OAK), x=-96, y=cy, z=125, ry=90, rz=rz))
    return s3d.assembly("food_ramen_bowl_chopsticks", *parts)
