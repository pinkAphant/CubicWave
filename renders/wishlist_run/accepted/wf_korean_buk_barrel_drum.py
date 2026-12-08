"""Korean traditional buk barrel drum on painted stand seated at z=0: 640x520x960 mm.

`oak` (#7a4c2a) lacquered drum (`s3d.facets(12)`) with red-blue-yellow taegeuk heads and wooden cradle.
"""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
RED = ("painted_metal", "#C8232A")
BLUE = ("painted_metal", "#1F4E9C")
YELLOW = ("painted_metal", "#E8C232")


def build():
    parts = []
    with s3d.facets(12):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_foot_{sx}", 90, 420, 60), *OAK), x=sx * 200, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"cradle_post_{sx}", 70, 70, 320), *OAK), x=sx * 200, z=60))
        parts.append(s3d.at(s3d.material(s3d.box("cradle_beam", 520, 90, 60), *OAK), z=380))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_body", 520, 420), *OAK), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_head_f", 540, 30), *RED), z=860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_head_b", 540, 30), *BLUE), z=410))
        parts.append(s3d.at(s3d.material(s3d.cylinder("taegeuk_red", 200, 12), *RED), z=890))
        parts.append(s3d.at(s3d.material(s3d.cylinder("taegeuk_blue", 200, 12), *BLUE), z=890, x=100))
        parts.append(s3d.at(s3d.material(s3d.cylinder("taegeuk_yellow", 90, 12), *YELLOW), z=890, x=50))
    return s3d.assembly("wf_korean_buk_barrel_drum", *parts)
