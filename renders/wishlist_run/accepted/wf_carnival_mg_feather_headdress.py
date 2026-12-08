"""Showgirl feathered Mardi Gras crown on mannequin bust seated at z=0."""
import sand3d as s3d

BRASS = ("brass", "#E2B644")
FABRIC_A = ("fabric", "#6E2585")
FABRIC_B = ("fabric", "#24A148")
BUST = ("ceramic", "#F2EAE0")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bust_base", 240, 40), *BUST), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("bust_neck", 120, 180, d2=80), *BUST), z=40))
        parts.append(s3d.at(s3d.material(s3d.sphere("mannequin_head", 180), *BUST), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("headband", 200, 48), *BRASS), z=320))
        parts.append(s3d.at(s3d.material(s3d.sphere("jewel_gem", 44), *FABRIC_A), y=-96, z=322))

    # 15 tall radiating ostrich plumes (7 on each side + 1 center)
    for i in range(15):
        if i == 7:
            parts.append(s3d.at(s3d.material(s3d.box(f"plume_{i}", 24, 12, 520), *FABRIC_A), z=360))
        elif i < 7:
            parts.append(s3d.at(s3d.material(s3d.box(f"plume_{i}", 20, 12, 420), *FABRIC_A), x=-24 - i * 22, z=340, ry=-12 - i * 4))
        else:
            j = i - 8
            parts.append(s3d.at(s3d.material(s3d.box(f"plume_{i}", 20, 12, 420), *FABRIC_B), x=24 + j * 22, z=340, ry=12 + j * 4))

    return s3d.assembly("wf_carnival_mg_feather_headdress", *parts)
