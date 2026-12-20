"""Horned Steel Anvil on Oak Stump 760x480x820 mm seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6E4C30")
STEEL = ("steel", "#383E46")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    with s3d.facets(8):
        stump = s3d.at(s3d.material(s3d.cylinder("oak_stump", 420, 480), *OAK), z=0)
        parts.append(stump)
        for bz in (120, 340):
            band = s3d.at(s3d.material(s3d.cylinder(f"stump_band_{bz}", 436, 28), *IRON), z=bz)
            parts.append(band)

    # Heavy London-pattern anvil (z=480..820)
    anvil_foot = s3d.at(s3d.material(s3d.box("anvil_foot", 360, 260, 60), *STEEL), z=480)
    anvil_waist = s3d.at(s3d.material(s3d.box("anvil_waist", 220, 160, 120), *STEEL), z=540)
    anvil_face = s3d.at(s3d.material(s3d.box("anvil_face", 420, 220, 120), *STEEL), z=660)
    parts.extend([anvil_foot, anvil_waist, anvil_face])

    with s3d.facets(8):
        horn = s3d.at(
            s3d.material(s3d.cone("anvil_horn", 160, 340, d2=24), *STEEL),
            x=210, z=720, ry=90,
        )
        parts.append(horn)

    # Hammer resting on anvil face
    hammer_head = s3d.at(s3d.material(s3d.box("hammer_head", 110, 44, 44), *IRON), x=-80, y=20, z=780)
    hammer_handle = s3d.at(s3d.material(s3d.box("hammer_handle", 280, 22, 22), *OAK), x=100, y=20, z=790)
    parts.extend([hammer_head, hammer_handle])

    return s3d.assembly("smithy_horn_anvil_stump", *parts)
