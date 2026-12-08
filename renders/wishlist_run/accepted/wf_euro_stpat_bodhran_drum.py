"""Traditional Irish bodhran frame drum on easel seated at z=0: oak shell,
goatskin head, double-ended tipper."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
SKIN = ("fabric", "#EDE5D5")
TIPPER = ("walnut", "#5E3A20")


def build():
    with s3d.facets(12):
        shell = s3d.at(s3d.material(s3d.tube("bodhran_shell", 480, 420, 140), *OAK), z=260, rx=90)
        head = s3d.at(s3d.material(s3d.cylinder("goatskin_head", 440, 16), *SKIN), y=-62, z=260, rx=90)
    easel = s3d.at(s3d.material(s3d.box("easel_foot", 220, 140, 24), *OAK), z=0)
    post = s3d.at(s3d.material(s3d.box("easel_post", 40, 40, 240), *OAK), z=24)
    tipper = s3d.at(s3d.material(s3d.cylinder("tipper_rod", 16, 300), *TIPPER), x=120, y=20, z=120, ry=20)
    with s3d.facets(8):
        tip_a = s3d.at(s3d.material(s3d.sphere("tipper_tip_a", 34), *TIPPER), x=120, y=20, z=400)
        tip_b = s3d.at(s3d.material(s3d.sphere("tipper_tip_b", 34), *TIPPER), x=12, y=20, z=100)
    return s3d.assembly("wf_euro_stpat_bodhran_drum", shell, head, easel, post, tipper, tip_a, tip_b)
