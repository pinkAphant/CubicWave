"""Iron tripod stand suspending a bubbling witch cauldron (580x580x860mm)."""
import sand3d as s3d

IRON = ("steel", "#1E2226")
POT = ("steel", "#27272A")
BREW = ("light", "#4ADE80")


def build():
    parts = []
    with s3d.facets(8):
        # Three lashed tripod poles (z=0..860)
        for i, (px, py) in enumerate([(-250, 0), (250, 0), (0, 250)]):
            pole = s3d.material(s3d.cylinder(f"tripod_pole_{i}", 34, 860), *IRON)
            pole = s3d.at(pole, x=px, y=py, z=0)
            parts.append(pole)
        # Cross lashing ring tying the poles at mid-height
        lash = s3d.material(s3d.torus("lashing_ring", 420, 26), *IRON)
        lash = s3d.at(lash, z=430)
        parts.append(lash)
        # Pot-bellied cauldron suspended from the tripod apex
        belly = s3d.material(s3d.sphere("cauldron_belly", 420), *POT)
        belly = s3d.at(belly, z=240)
        parts.append(belly)
        rim = s3d.material(s3d.torus("cauldron_rim", 300, 44), *POT)
        rim = s3d.at(rim, z=600)
        parts.append(rim)
        # Glowing green brew surface
        brew = s3d.material(s3d.cylinder("green_brew", 260, 30), *BREW)
        brew = s3d.at(brew, z=580)
        parts.append(brew)
        # Rising bubble spheres
        for i, (bx, by, bz, bd) in enumerate([
                (0, 0, 640, 60), (-60, 30, 700, 44), (55, -40, 730, 40), (10, 50, 780, 34)]):
            b = s3d.material(s3d.sphere(f"brew_bubble_{i}", bd), *BREW)
            b = s3d.at(b, x=bx, y=by, z=bz)
            parts.append(b)
    return s3d.assembly("hallow_cauldron_tripod_bubbling", *parts)
