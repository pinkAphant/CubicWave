"""Stylized low-poly oak locker-room team bench with steel legs and towel-hook rail."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
STEEL = ("steel", "#2C3036")


def build():
    parts = []
    # 4 heavy steel legs at z=0..400
    with s3d.facets(8):
        for lx in (-880, 880):
            for ly in (-180, 180):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"bench_leg_{lx}_{ly}", 44, 400), *STEEL), x=lx, y=ly, z=0))

    # Oak bench seat at z=400..440
    seat = s3d.at(s3d.material(s3d.box("oak_bench_seat", 2000, 400, 40), *OAK), z=400)
    parts.append(seat)

    # Center towel-hook rail at z=440..480
    rail = s3d.at(s3d.material(s3d.box("towel_hook_rail", 1920, 36, 40), *OAK), z=440)
    parts.append(rail)

    return s3d.assembly("ev_scoreboard_locker_team_bench", *parts)
