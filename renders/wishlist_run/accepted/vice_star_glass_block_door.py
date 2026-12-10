"""Vice City C12 star_island glass block door seated at z=0: terracotta (#c96a4b) and ivory stucco (#f0e9dc) real double glass lobby door flanked by curved glass-block sidelights. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 1500, 150, 2150
OW, OH = 900, 2050
TERRA = ("ceramic", "#c96a4b")
IVORY = ("ceramic", "#f0e9dc")
GLASS = ("glass", "#9fd4e8")
BRASS = ("brass", "#d8a84e")
PIECE_META = {"colliderMode": "trimesh"}
def build():
    s3d.facets(8)
    pier = 150
    side = (W - OW) // 2
    parts = [s3d.at(s3d.material(s3d.box("stucco_pier_l", pier, D, H), *IVORY), x=-(W - pier) // 2, z=0), s3d.at(s3d.material(s3d.box("stucco_pier_r", pier, D, H), *IVORY), x=(W - pier) // 2, z=0), s3d.at(s3d.material(s3d.box("stucco_lintel", W - 2 * pier, D, H - OH), *TERRA), z=OH)]
    sidelight = (OW - 100) // 2
    for sign, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"glass_block_sidelight_{tag}", sidelight, 60, OH), *GLASS), x=sign * (OW - sidelight) // 2, z=0))
    leaf = (OW - 100) // 2
    for sign, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"glass_door_leaf_{tag}", leaf, 40, OH - 20), *GLASS), x=sign * (leaf // 2 + 25), z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"brass_pull_{tag}", 20, 60, 400), *BRASS), x=sign * 60, y=-45, z=900))
    return s3d.assembly("vice_star_glass_block_door", *parts)
