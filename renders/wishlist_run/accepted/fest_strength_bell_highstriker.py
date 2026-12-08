"""Classic carnival high-striker strength bell tower with sliding puck and mallet."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
OAK_DARK = ("oak", "#5C3A21")
WHITE = ("painted_metal", "#FAF7F2")
RED = ("steel", "#DC2626")
BRASS = ("brass", "#D4A843")
BLACK = ("painted_metal", "#1E2228")


def build():
    parts = []
    # Base plinth (740 x 1200 x 120)
    base = s3d.at(s3d.material(s3d.box("base_plinth", 740, 1200, 120), *OAK_DARK), z=0)
    parts.append(base)

    # Vertical scale mast (z=120..2900)
    mast = s3d.at(s3d.material(s3d.box("scale_mast", 180, 140, 2780), *WHITE), y=220, z=120)
    parts.append(mast)

    # Top brass bell (facets(8))
    with s3d.facets(8):
        bell = s3d.at(s3d.material(s3d.cone("brass_bell", 340, 260, d2=120), *BRASS), y=220, z=2640)
        parts.append(bell)

    # Levered oak strike pad (z=120..240)
    strike_pad = s3d.at(s3d.material(s3d.box("strike_pad", 420, 360, 120), *OAK), y=-340, z=120)
    parts.append(strike_pad)

    # Sliding red steel puck on mast
    puck = s3d.at(s3d.material(s3d.box("puck_slide", 240, 120, 160), *RED), y=80, z=1480)
    parts.append(s3d.joint("puck_slide", puck, on=s3d.bbox(mast, "-Y-Z"), kind="prismatic", axis="Z", range=(0, 1100)))

    # Heavy oak mallet resting on strike pad
    mallet_head = s3d.at(s3d.material(s3d.box("mallet_head", 180, 240, 140), *OAK_DARK), y=-340, z=240)
    mallet_handle = s3d.at(s3d.material(s3d.box("mallet_handle", 44, 44, 420), *OAK), y=-340, z=380)
    parts.extend([mallet_head, mallet_handle])

    return s3d.assembly("fest_strength_bell_highstriker", *parts)
