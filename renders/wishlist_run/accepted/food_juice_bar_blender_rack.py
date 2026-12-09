"""Commercial smoothie blender beside a fruit bowl of oranges, bananas, and pineapple."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#23262C")
GLASS = ("glass", "#E6F4FA")
SMOOTHIE = ("water", "#FF7B54")
OAK = ("oak", "#8C522B")
ORANGE = ("plastic", "#F58220")
BANANA = ("plastic", "#F2D448")
PINEAPPLE = ("plastic", "#E0B832")

WIDTH = 460
DEPTH = 260
HEIGHT = 440


def build():
    parts = []
    with s3d.facets(8):
        # Commercial smoothie blender (left)
        blender_base = s3d.at(
            s3d.material(s3d.box("blender_motor_base", 180, 180, 110), *PAINTED_METAL),
            x=-130,
            z=0,
        )
        pitcher = s3d.at(
            s3d.material(s3d.cylinder("blender_glass_pitcher", 160, 220), *GLASS),
            x=-130,
            z=110,
        )
        smoothie = s3d.at(
            s3d.material(s3d.cylinder("blender_smoothie_fill", 144, 150), *SMOOTHIE),
            x=-130,
            z=114,
        )
        lid = s3d.at(
            s3d.material(s3d.cylinder("blender_lid", 168, 24), *PAINTED_METAL),
            x=-130,
            z=330,
        )
        parts.extend([blender_base, pitcher, smoothie, lid])

        # Oak fruit bowl (right)
        bowl = s3d.at(
            s3d.material(s3d.cylinder("oak_fruit_bowl", 220, 56), *OAK),
            x=110,
            z=0,
        )
        parts.append(bowl)

        # Fruits: oranges, bananas, pineapple
        for i, fx in enumerate((50, 110, 170)):
            fruit = s3d.at(
                s3d.material(s3d.sphere(f"bowl_orange_{i}", 64), *ORANGE),
                x=fx,
                y=-30,
                z=56,
            )
            parts.append(fruit)

        banana = s3d.at(
            s3d.material(s3d.cylinder("bowl_banana", 36, 140), *BANANA),
            x=60,
            y=40,
            z=74,
            ry=75,
        )
        pineapple = s3d.at(
            s3d.material(s3d.cylinder("bowl_pineapple", 76, 110), *PINEAPPLE),
            x=160,
            y=30,
            z=56,
        )
        parts.extend([banana, pineapple])

    return s3d.assembly("food_juice_bar_blender_rack", *parts)
