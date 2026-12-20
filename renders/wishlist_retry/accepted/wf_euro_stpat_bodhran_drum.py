"""480x140x520 mm traditional Irish bodhran frame drum on easel seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
SKIN = ("fabric", "#EDE5D5")
BRASS = ("brass", "#D8A84E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("easel_foot", 160, 24), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("easel_post", 36, 36, 220), *OAK), z=24))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bodhran_shell", 480, 100), *OAK), y=50, z=280, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("goatskin_head", 460, 12), *SKIN), y=-48, z=280, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tipper_stick", 18, 420), *OAK), x=-210, y=-70, z=280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("tipper_bead", 48), *BRASS), x=-210, y=-70, z=280))
    return s3d.assembly("wf_euro_stpat_bodhran_drum", *parts)
