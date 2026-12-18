"""Classic carnival high-striker strength bell tower with sliding puck."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
DARK_OAK = ("oak", "#5C3A21")
WHITE = ("painted_metal", "#FAF7F2")
RED = ("steel", "#DC2626")
BRASS = ("brass", "#D4A843")


def build():
    parts = []
    # Base plinth seated at z=0
    base = s3d.at(s3d.material(s3d.box("strength_base", 740, 1200, 120), *DARK_OAK), z=0)
    parts.append(base)

    # Levered oak strike pad
    strike_pad = s3d.at(s3d.material(s3d.box("strike_pad", 420, 320, 60), *OAK), y=-380, z=120)
    parts.append(strike_pad)

    # Vertical painted_metal scale mast
    mast = s3d.at(s3d.material(s3d.box("scale_mast", 220, 180, 2560), *WHITE), y=220, z=120)
    parts.append(mast)

    # Sliding steel puck on prismatic joint
    puck = s3d.at(s3d.material(s3d.box("puck_slide", 160, 120, 140), *RED), y=80, z=1400)
    parts.append(s3d.joint("puck_slide", puck, on=s3d.bbox(mast, "-Y"), kind="prismatic", axis="Z", range=(0, 1200)))

    # Top brass bell
    with s3d.facets(8):
        bell = s3d.at(s3d.material(s3d.cone("brass_bell", 320, 220, d2=120), *BRASS), y=220, z=2680)
        parts.append(bell)

    # Heavy oak mallet resting against base
    with s3d.facets(8):
        mallet_head = s3d.at(s3d.material(s3d.cylinder("oak_mallet_head", 140, 260), *DARK_OAK), x=220, y=-100, z=120)
        parts.append(mallet_head)

    return s3d.assembly("fest_strength_bell_highstriker", *parts)
