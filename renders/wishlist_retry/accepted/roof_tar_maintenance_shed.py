"""Compact rooftop elevator-machine penthouse with a louvered vent and door."""
import sand3d as s3d

TAR = ('concrete', '#525457')
GALV = ('brushed_steel', '#a8b0b6')
DARK = ('painted_metal', '#30363c')


def build():
    parts = []
    parts.append(s3d.material(s3d.box('tar_floor', 1500, 1900, 100), *TAR))
    parts.append(s3d.at(s3d.material(s3d.box('wall_back', 1500, 100, 1900), *TAR), y=900, z=100))
    parts.append(s3d.at(s3d.material(s3d.box('wall_l', 100, 1700, 1900), *TAR), x=-700, z=100))
    parts.append(s3d.at(s3d.material(s3d.box('wall_f_r', 450, 100, 1900), *TAR), x=525, y=-900, z=100))
    parts.append(s3d.at(s3d.material(s3d.box('wall_f_l', 250, 100, 1900), *TAR), x=-625, y=-900, z=100))
    parts.append(s3d.at(s3d.material(s3d.box('door_lintel', 800, 100, 300), *TAR), x=-100, y=-900, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box('door', 780, 40, 1580), *GALV), x=-100, y=-900, z=100))
    parts.append(s3d.at(s3d.material(s3d.box('vent_frame', 600, 80, 600), *DARK), x=0, y=840, z=1000))
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f'vent_louver_{i}', 560, 50, 40), *GALV), x=0, y=800, z=1060 + i * 100))
    parts.append(s3d.at(s3d.material(s3d.box('roof', 1500, 1900, 100), *GALV), z=2000))
    return s3d.assembly('roof_tar_maintenance_shed', *parts)
