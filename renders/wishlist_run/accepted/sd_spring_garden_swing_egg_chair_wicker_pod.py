"""Hanging wicker egg chair on C-stand with swaying pod."""
import sand3d as s3d

METAL = ("painted_metal", "#EAE4DC")
OAK = ("oak", "#C8A068")
FABRIC = ("fabric", "#F4C8D4")


def build():
    parts = []
    with s3d.facets(10):
        # C-stand base plate seated at z=0
        base = s3d.at(s3d.material(s3d.cylinder("c_stand_base", 420, 24), *METAL), x=420, z=0)
        # Vertical steel post
        post = s3d.at(s3d.material(s3d.cylinder("c_stand_post", 48, 1926), *METAL), x=420, z=24)
        # Curved overhead boom arm
        boom = s3d.at(s3d.material(s3d.box("c_stand_boom", 480, 48, 48), *METAL), x=210, z=1902)
        parts.extend([base, post, boom])

        # Suspended woven oak egg pod (hollowed shell)
        pod_outer = s3d.at(s3d.material(s3d.sphere("wicker_egg_outer", 680), *OAK), x=-120, z=420)
        pod_cut = s3d.at(s3d.sphere("wicker_egg_cut", 600), x=-120, z=520)
        pod_shell = s3d.cut(pod_outer, pod_cut)
        # Front opening cut
        front_cut = s3d.at(s3d.box("pod_front_cut", 420, 420, 480), x=-120, y=-320, z=560)
        pod_shell = s3d.cut(pod_shell, front_cut)

        # Suspension chain from boom to pod
        chain = s3d.at(s3d.material(s3d.cylinder("pod_chain", 16, 420), *METAL), x=-120, z=1480)
        # Plush fabric cushion inside pod
        cushion = s3d.at(s3d.material(s3d.cylinder("pod_cushion", 520, 120), *FABRIC), x=-120, z=480)

        pod_group = s3d.group("egg_pod_group", pod_shell, chain, cushion)
        parts.append(s3d.joint("pod_sway", pod_group, on=s3d.bbox(boom, "-Z"), kind="revolute", axis="X", range=(-18, 18)))

    return s3d.assembly("sd_spring_garden_swing_egg_chair_wicker_pod", *parts)
