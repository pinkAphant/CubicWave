"""720x720x2450 mm stylized low-poly midway signage (balloon cluster post) seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
BALLOON = ("plastic", "#E84068")
STRING = ("plastic", "#F4F2EC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_base", 240, 60), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stanchion_pole", 48, 1920), *STEEL), z=60))
        # 9 faceted helium spheres in a bouquet
        offsets = [(0, 0, 0), (-160, 0, 120), (160, 0, 120), (0, -160, 120), (0, 160, 120),
                   (-110, -110, 260), (110, -110, 260), (-110, 110, 260), (110, 110, 260)]
        for i, (ox, oy, oz) in enumerate(offsets):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"balloon_{i}", 220), *BALLOON), x=ox, y=oy, z=1980 + oz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"string_{i}", 12, 120), *STRING), x=ox, y=oy, z=1880 + oz))
    return s3d.assembly("ev_midway_signage_balloon_cluster_post", *parts)
