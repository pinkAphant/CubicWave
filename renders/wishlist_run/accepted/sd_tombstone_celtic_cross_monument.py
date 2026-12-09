"""Celtic cross grave monument with ring halo and moss clusters."""
import sand3d as s3d

ROCK = ("rock", "#5D6063")
MOSS = ("moss", "#3E5E30")


def build():
    parts = []
    # Two-tier beveled plinth seated at z=0
    plinth_1 = s3d.at(s3d.material(s3d.box("plinth_lower", 560, 220, 110), *ROCK), z=0)
    plinth_2 = s3d.at(s3d.material(s3d.box("plinth_upper", 420, 180, 90), *ROCK), z=110)
    parts.extend([plinth_1, plinth_2])

    # Tapered cross shaft (z=200..1180)
    shaft = s3d.at(s3d.material(s3d.box("cross_shaft", 110, 90, 980), *ROCK), z=200)
    # Horizontal crossbeam (z=760..870)
    crossbeam = s3d.at(s3d.material(s3d.box("cross_beam", 420, 84, 110), *ROCK), z=760)
    parts.extend([shaft, crossbeam])

    # Ring halo interlocking cross arms (outer dia 320, inner dia 200, depth 70)
    with s3d.facets(12):
        halo = s3d.at(s3d.material(s3d.tube("cross_halo", 320, 200, 70), *ROCK), y=35, z=890, rx=90)
        parts.append(halo)

    # Moss base clusters
    with s3d.facets(6):
        for i, (mx, my) in enumerate(((-180, -60), (180, -60), (0, 70))):
            moss = s3d.at(s3d.material(s3d.sphere(f"moss_cluster_{i}", 90), *MOSS), x=mx, y=my, z=110)
            parts.append(moss)

    return s3d.assembly("sd_tombstone_celtic_cross_monument", *parts)
