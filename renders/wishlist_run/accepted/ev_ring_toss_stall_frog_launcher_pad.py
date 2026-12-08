"""Stylized low-poly ring toss stall (frog launcher pad) seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
GREEN = ("plastic", "#3EA848")
RED = ("painted_metal", "#C83228")
CREAM = ("painted_metal", "#F2E8D0")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    # Striped midway booth counter + rear awning posts
    parts.append(s3d.at(s3d.material(s3d.box("booth_counter", 2100, 1500, 880), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 2140, 1540, 60), *CREAM), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 90, 90, 1410), *OAK), x=-980, y=620, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 90, 90, 1410), *OAK), x=980, y=620, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("awning_roof", 2160, 1560, 80), *RED), z=2270))

    # Spring-lever oak launch pads aimed at rotating lily-pad bowl ring
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lily_bowl", 420, 140), *GREEN), x=0, y=-120, z=940))
        parts.append(s3d.at(s3d.material(s3d.torus("lily_ring", 360, 48), *BRASS), x=0, y=-120, z=1080))
        parts.append(s3d.at(s3d.material(s3d.cylinder("launch_pad_l", 160, 80), *OAK), x=-420, y=-320, z=940))
        parts.append(s3d.at(s3d.material(s3d.cylinder("launch_pad_r", 160, 80), *OAK), x=420, y=-320, z=940))
        parts.append(s3d.at(s3d.material(s3d.box("spring_lever_l", 40, 220, 40), *BRASS), x=-420, y=-320, z=1020, rx=-25))
        parts.append(s3d.at(s3d.material(s3d.box("spring_lever_r", 40, 220, 40), *BRASS), x=420, y=-320, z=1020, rx=-25))

    return s3d.assembly("ev_ring_toss_stall_frog_launcher_pad", *parts)
