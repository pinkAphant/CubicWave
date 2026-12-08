"""Giant backyard wooden tumbling tower with 16 layers and two pulled blocks."""
import sand3d as s3d

OAK = ("oak", "#C8A97E")
BLOCK_H = 45
BLOCK_W = 240
BLOCK_D = 80


def build():
    parts = []
    for layer in range(16):
        z = layer * BLOCK_H
        if layer == 0:
            parts.append(s3d.at(s3d.material(s3d.box(f"jenga_base_{layer}", BLOCK_W, BLOCK_D, BLOCK_H), *OAK), z=z))
        elif layer == 15:
            parts.append(s3d.at(s3d.material(s3d.box(f"jenga_crown_{layer}", BLOCK_W, BLOCK_D, BLOCK_H), *OAK), z=z))
        else:
            for side, x in enumerate((-80, 0, 80)):
                parts.append(s3d.at(s3d.material(s3d.box(f"jenga_layer_{layer}_block_{side}", 76, BLOCK_D, BLOCK_H), *OAK), x=x, z=z))
    parts.append(s3d.at(s3d.material(s3d.box("jenga_pulled_block_left", 76, BLOCK_D, BLOCK_H), *OAK), x=-182, y=-40, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("jenga_pulled_block_right", 76, BLOCK_D, BLOCK_H), *OAK), x=182, y=-40, z=0))
    return s3d.assembly("party_giant_jenga_tower", *parts)
