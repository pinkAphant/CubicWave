"""Medieval pear-bodied lute seated at z=0: ribbed oak bowl, spruce soundboard, carved rose, angled pegbox."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
SPRUCE = ("pine", "#D9B77C")
WALNUT = ("walnut", "#4A2C1A")
ROSE = ("oak", "#3A2414")


def build():
    parts = []
    with s3d.facets(10):
        bowl = s3d.loft(
            "lute_bowl",
            s3d.at(s3d.ellipse(220, 150), z=0),
            s3d.at(s3d.ellipse(320, 180), z=120),
            s3d.at(s3d.ellipse(250, 160), z=300),
            s3d.at(s3d.ellipse(150, 120), z=430),
        )
        parts.append(s3d.material(bowl, *OAK))
    # spruce soundboard seated on the bowl shoulder
    board = s3d.at(s3d.box("soundboard", 240, 16, 300), y=-82, z=120)
    parts.append(s3d.material(board, *SPRUCE))
    # carved rose window
    with s3d.facets(8):
        rose = s3d.at(s3d.cylinder("rose_window", 90, 12), y=-92, z=270, rx=90)
        parts.append(s3d.material(rose, *ROSE))
    # neck + fingerboard
    neck = s3d.at(s3d.box("neck", 44, 30, 330), y=-60, z=420)
    parts.append(s3d.material(neck, *WALNUT))
    fingerboard = s3d.at(s3d.box("fingerboard", 56, 14, 340), y=-84, z=410)
    parts.append(s3d.material(fingerboard, *WALNUT))
    # angled pegbox
    pegbox = s3d.at(s3d.box("pegbox", 40, 34, 110), y=-40, z=710, rx=-20)
    parts.append(s3d.material(pegbox, *WALNUT))
    return s3d.assembly("wf_euro_harlequin_lute_prop", *parts)
