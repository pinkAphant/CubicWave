"""Korean janggu double-headed hourglass drum on stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#6B4226")
HEAD = ("fabric", "#EDE5D5")
BAMBOO = ("oak", "#C89B5A")


def build():
    with s3d.facets(12):
        # Turned oak waisted shell (z=120..300)
        shell = s3d.at(
            s3d.material(s3d.revolve("waisted_shell", s3d.poly([
                (0, 0), (110, 0), (150, 45), (150, 90), (110, 135), (110, 180),
                (150, 225), (150, 270), (110, 315), (0, 315),
            ])), *OAK),
            z=120,
        )
        # Fabric laced heads (seated on shell ends)
        head_l = s3d.at(s3d.material(s3d.cylinder("head_l", 220, 10), *HEAD), x=-110, z=270, ry=90)
        head_r = s3d.at(s3d.material(s3d.cylinder("head_r", 220, 10), *HEAD), x=110, z=270, ry=-90)
        # Carved oak stand legs (z=0..120)
        leg_l = s3d.at(s3d.material(s3d.box("stand_leg_l", 40, 200, 120), *OAK), x=-120)
        leg_r = s3d.at(s3d.material(s3d.box("stand_leg_r", 40, 200, 120), *OAK), x=120)
        # Bamboo chae stick resting across the waist
        chae = s3d.at(s3d.material(s3d.cylinder("chae_stick", 12, 320), *BAMBOO), x=-160, z=270, ry=90)
    return s3d.assembly("wf_korean_janggu_hourglass_drum", shell, head_l, head_r, leg_l, leg_r, chae)
