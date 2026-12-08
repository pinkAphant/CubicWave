"""Retro wasteland Eyebot radio-drone on charging stand."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
CHROME = ("chrome", "#CFD6DC")
LENS = ("light", "#FFAA22")
ALU = ("aluminium", "#969CA2")


def build():
    parts = []
    with s3d.facets(18):
        # Dock base seated at z=0
        dock = s3d.at(s3d.material(s3d.cylinder("eyebot_dock_base", 440, 48), *STEEL), z=0)
        cradle = s3d.at(s3d.material(s3d.cylinder("eyebot_cradle_ring", 220, 120), *STEEL), z=48)
        parts.extend([dock, cradle])

        # Spherical chrome hull (d=440, z=168..608)
        hull = s3d.at(s3d.material(s3d.sphere("eyebot_hull", 440), *CHROME), z=168)
        parts.append(hull)

        # Front cyclops lens + bezel (max Y = 220)
        bezel = s3d.at(s3d.material(s3d.cylinder("eyebot_lens_bezel", 180, 24), *STEEL), y=-196, z=388, rx=90)
        lens = s3d.at(s3d.material(s3d.cylinder("eyebot_cyclops_lens", 140, 28), *LENS), y=-192, z=388, rx=90)
        parts.extend([bezel, lens])

        # Side speaker fins (width 440 mm)
        for side, sx in [("left", -200), ("right", 200)]:
            fin = s3d.at(s3d.material(s3d.box(f"eyebot_speaker_fin_{side}", 40, 160, 180), *STEEL), x=sx, z=308)
            parts.append(fin)

        # Swept whip antennas (z = 600..960)
        with s3d.facets(8):
            for side, sx, ang in [("left", -120, -18), ("right", 120, 18)]:
                ant = s3d.at(s3d.material(s3d.cylinder(f"eyebot_whip_ant_{side}", 16, 360), *ALU), x=sx, y=40, z=600, ry=ang)
                parts.append(ant)

    return s3d.assembly("robotics_floating_eyebot_sphere", *parts)
