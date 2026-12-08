"""Electric 12-hole takoyaki octopus-ball griddle pan with sizzling batter spheres."""
import sand3d as s3d

RED = ("painted_metal", "#D42626")
STEEL = ("steel", "#23262C")
OAK = ("oak", "#D49B58")


def build():
    parts = []
    # Red housing base seated at z=0
    housing = s3d.at(s3d.material(s3d.box("griddle_housing", 360, 240, 48), *RED), z=0)
    parts.append(housing)

    # Dimpled cast steel plate on top
    plate = s3d.at(s3d.material(s3d.box("cast_steel_plate", 340, 220, 16), *STEEL), z=48)
    parts.append(plate)

    # 12 takoyaki batter spheres (4 x 3 grid)
    with s3d.facets(8):
        for ix in range(4):
            for iy in range(3):
                bx = -120 + ix * 80
                by = -70 + iy * 70
                ball = s3d.at(s3d.material(s3d.sphere(f"takoyaki_{ix}_{iy}", 48), *OAK), x=bx, y=by, z=64)
                parts.append(ball)

    return s3d.assembly("food_takoyaki_griddle_tray", *parts)
