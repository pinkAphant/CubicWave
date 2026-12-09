"""Clip-on lavalier microphone with alligator clip, windscreen ball, and coiled cord."""
import sand3d as s3d

CHROME = ("chrome", "#32363E")
FOAM = ("foam", "#222428")
RUBBER = ("rubber", "#2C3036")


def build():
    parts = []
    with s3d.facets(8):
        # Alligator clip seated flush at z=0
        clip_base = s3d.at(s3d.material(s3d.box("alligator_clip_base", 18, 34, 10), *CHROME), x=0, y=-26, z=0)
        clip_jaw = s3d.at(s3d.material(s3d.box("alligator_clip_jaw", 14, 26, 8), *CHROME), x=0, y=-22, z=10)
        parts.extend([clip_base, clip_jaw])

        # Microphone capsule + foam windscreen ball
        mic_body = s3d.at(s3d.material(s3d.cylinder("mic_capsule", 16, 22), *CHROME), x=0, y=14, z=10)
        windmuff = s3d.at(s3d.material(s3d.sphere("foam_windmuff", 36), *FOAM), x=0, y=14, z=14)
        parts.extend([mic_body, windmuff])

        # Coiled rubber cord connecting clip to mic
        cord = s3d.wire("coiled_cord", [(0, -10, 10), (0, 0, 14), (0, 14, 14)], 6)
        parts.append(s3d.material(cord, *RUBBER))

    return s3d.assembly("lapel_mic_windmuff", *parts)
