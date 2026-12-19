"""Trio of graduated carved African djembe goblet drums."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
SKIN = ("fabric", "#D8C3A0")
ROPE = ("fabric", "#E6D5B8")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Three graduated drums: bass (left), mid (center), high (right)
    with s3d.facets(12):
        for idx, (dx, h, d_bot, d_waist, d_top, h_body) in enumerate([
            (-320, 680, 240, 140, 320, 560),
            (0, 540, 200, 120, 260, 440),
            (320, 420, 160, 100, 200, 340),
        ]):
            # Hollowed oak goblet drum body via revolved profile
            profile = s3d.poly([
                (0, 0),
                (d_bot // 2, 0),
                (d_waist // 2, h_body // 2),
                (d_top // 2, h_body),
                (d_top // 2 - 16, h_body),
                (d_waist // 2 - 16, h_body // 2),
                (0, 20),
            ])
            body = s3d.at(s3d.material(s3d.revolve(f"drum_body_{idx}", profile), *OAK), x=dx, z=0)
            parts.append(body)

            # Skin head seated at top of body
            head = s3d.at(s3d.material(s3d.cylinder(f"drum_skin_{idx}", d_top - 8, 16), *SKIN), x=dx, z=h_body)
            parts.append(head)

            # Brass tuning collar at waist
            collar = s3d.at(s3d.material(s3d.cylinder(f"drum_collar_{idx}", d_waist + 12, 20), *BRASS), x=dx, z=h_body // 2 - 10)
            parts.append(collar)

            # Rope tuning ring around waist
            rope_ring = s3d.at(s3d.material(s3d.cylinder(f"drum_rope_{idx}", d_waist + 24, 16), *ROPE), x=dx, z=h_body // 2 - 8)
            parts.append(rope_ring)

    return s3d.assembly("wf_carnival_djembe_drum_trio", *parts)
