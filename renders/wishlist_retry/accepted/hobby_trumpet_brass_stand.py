"""B-flat brass trumpet mounted bell-down on a peg stand (160x160x420 mm)."""
import sand3d as s3d

BRASS = ("brass", "#E5B83B")
CHROME = ("chrome", "#DCE2E8")
PEARL = ("plastic", "#F4F2EC")
BASE_BLK = ("plastic", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        # Peg stand base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("trumpet_peg_base", 160, 24), *BASE_BLK), z=0)
        peg = s3d.at(s3d.material(s3d.cylinder("trumpet_peg_post", 24, 120), *BASE_BLK), z=24)
        parts.extend([base, peg])

        # Flared brass bell (z=120..240)
        bell = s3d.at(s3d.material(s3d.cone("trumpet_bell", 44, 120, d2=140), *BRASS), z=120)
        # Main leadpipe tube (z=236..420)
        leadpipe = s3d.at(s3d.material(s3d.cylinder("trumpet_leadpipe", 28, 184), *BRASS), z=236)
        # Mouthpiece
        mouthpiece = s3d.at(s3d.material(s3d.cone("trumpet_mouthpiece", 20, 28, d2=32), *CHROME), z=400)
        parts.extend([bell, leadpipe, mouthpiece])

        # 3 chrome piston valve casings with pearl caps
        for i in range(3):
            vx = -36 + i * 24
            casing = s3d.at(s3d.material(s3d.cylinder(f"valve_casing_{i}", 18, 96), *CHROME), x=vx, y=24, z=240)
            cap = s3d.at(s3d.material(s3d.cylinder(f"pearl_cap_{i}", 16, 12), *PEARL), x=vx, y=24, z=336)
            parts.extend([casing, cap])

        # Tuning slide loop
        slide = s3d.at(s3d.material(s3d.torus("tuning_slide_loop", 110, 14), *BRASS), z=180)
        parts.append(slide)

    return s3d.assembly("hobby_trumpet_brass_stand", *parts)
