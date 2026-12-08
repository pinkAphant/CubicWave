"""Wizard Tower Defense Crystal: marble tripod base, brass ring halo, hovering ruby laser prism."""
import sand3d as s3d

MARBLE = ("marble", "#CFC8BC")
BRASS = ("brass", "#D8A84E")
RUBY = ("light", "#FF4468")


def build():
    parts = []
    with s3d.facets(8):
        # Marble tripod base seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("marble_tripod_base", 420, 120), *MARBLE), z=0)
        collar = s3d.at(s3d.material(s3d.cylinder("marble_collar", 280, 140), *MARBLE), z=120)
        parts.extend([base, collar])

        # Brass ring halo around hovering ruby prism
        halo = s3d.at(s3d.material(s3d.torus("brass_ring_halo", 460, 44), *BRASS), z=1020)
        parts.append(halo)

        # Hovering ruby laser prism (facets(8))
        prism = s3d.at(s3d.material(s3d.cylinder("ruby_laser_prism", 180, 480), *RUBY), z=720)
        parts.append(prism)

        # Brass support struts connecting base to halo
        for i in range(4):
            strut = s3d.at(
                s3d.material(s3d.box(f"brass_strut_{i}", 36, 36, 760), *BRASS),
                x=0,
                y=210,
                z=260,
                ry=0,
                rz=i * 90,
            )
            parts.append(strut)

    return s3d.assembly("arcane_crystal_turret_beacon", *parts)
