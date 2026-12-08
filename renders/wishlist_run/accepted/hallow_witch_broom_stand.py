"""Gnarled wooden witch broomstick on iron stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#5C3A21")
BROOM = ("oak", "#B5895A")
VELVET = ("velvet", "#6B21A8")
IRON = ("steel", "#1E2226")


def build():
    parts = []
    with s3d.facets(8):
        # Iron stand base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("broom_stand_base", 320, 24), *IRON), z=0)
        cradle = s3d.at(s3d.material(s3d.cylinder("broom_stand_cradle", 120, 120), *IRON), z=24)
        parts.extend([base, cradle])

        # Curved oak branch handle rising to z=1480
        handle = s3d.at(s3d.material(s3d.cylinder("witch_broom_handle", 34, 1220), *OAK), z=260)
        grip = s3d.at(s3d.material(s3d.cylinder("witch_broom_grip", 44, 180), *OAK), z=1300)
        knob = s3d.at(s3d.material(s3d.sphere("witch_broom_knob", 56), *OAK), z=1424)
        parts.extend([handle, grip, knob])

        # Velvet ribbon binding handle to bristles
        ribbon = s3d.at(s3d.material(s3d.cylinder("witch_broom_ribbon", 56, 48), *VELVET), z=220)
        parts.append(ribbon)

        # Flared oak twig bristle bundle (z=24..220)
        for i in range(6):
            bx = -60 + i * 24
            bristle = s3d.at(
                s3d.material(s3d.cone(f"witch_broom_bristle_{i}", 36, 200, d2=12), *BROOM),
                x=bx,
                y=0,
                z=24,
            )
            parts.append(bristle)

    return s3d.assembly("hallow_witch_broom_stand", *parts)
