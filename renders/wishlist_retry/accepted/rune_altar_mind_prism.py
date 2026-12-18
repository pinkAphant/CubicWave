"""Mind Rune Altar: concentric rock steps, fluted pedestal, glowing spiral eye tablet, twin prism reflectors."""
import sand3d as s3d

ROCK = ("rock", "#7C7684")
GLOW = ("light", "#FF8C2A")
PRISM = ("glass", "#D8E8FF")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("step_lower", 1150, 120), z=0), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("step_upper", 880, 110), z=120), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("pedestal_base", 520, 80), z=230), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("pedestal_shaft", 380, 620), z=310), *ROCK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("pedestal_cap", 560, 90), z=930), *ROCK))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"flute_{i}", 44, 44, 600), *ROCK),
                            x=190 * __import__("math").cos(i * 0.785),
                            y=190 * __import__("math").sin(i * 0.785), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("tablet_frame", 520, 90, 560), *ROCK), y=120, z=1020))
    parts.append(s3d.at(s3d.material(s3d.box("tablet_glow", 420, 30, 440), *GLOW), y=70, z=1080))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("eye_pupil", 130), *GLOW), y=50, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("prism_reflector_l", 150, 150, 340), *PRISM), x=-430, y=0, z=230, ry=18))
    parts.append(s3d.at(s3d.material(s3d.box("prism_reflector_r", 150, 150, 340), *PRISM), x=430, y=0, z=230, ry=-18))
    return s3d.assembly("rune_altar_mind_prism", *parts)
