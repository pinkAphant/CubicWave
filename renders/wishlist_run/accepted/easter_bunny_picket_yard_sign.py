"""Pastel bunny peeking over a white picket fence yard stake."""
import sand3d as s3d

WHITE = ("painted_metal", "#FAF7F2")
PINK = ("plastic", "#F472B6")
BLACK = ("painted_metal", "#1E293B")


def build():
    parts = []
    with s3d.facets(8):
        for i, x in enumerate((-140, 0, 140)):
            parts.append(s3d.at(s3d.material(s3d.box(f"picket_post_{i}", 42, 24, 320), *WHITE), x=x, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("fence_rail_top", 420, 20, 36), *WHITE), z=220))
        parts.append(s3d.at(s3d.material(s3d.box("fence_rail_bottom", 420, 20, 36), *WHITE), z=80))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_head", 150), *PINK), z=320))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_paw_l", 56), *PINK), x=-55, y=-45, z=300))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_paw_r", 56), *PINK), x=55, y=-45, z=300))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_eye_l", 18), *BLACK), x=-32, y=-65, z=400))
        parts.append(s3d.at(s3d.material(s3d.sphere("bunny_eye_r", 18), *BLACK), x=32, y=-65, z=400))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ear_l", 36, 130), *PINK), x=-45, z=430))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ear_r", 36, 130), *PINK), x=45, z=430))
    return s3d.assembly("easter_bunny_picket_yard_sign", *parts)
