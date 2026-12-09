"""High-tuned samba repinique tenor drum seated at z=0: chrome shell, 8 tension lugs, yellow shoulder strap."""
import sand3d as s3d

CHROME = ("chrome", "#D6DCE0")
YELLOW = ("fabric", "#F5C518")
DARK = ("painted_metal", "#23262C")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_shell", 320, 340), *CHROME), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_head", 336, 24), *DARK), z=340))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_foot", 340, 24), *DARK), z=0))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box(f"lug_{i}", 24, 24, 120), *CHROME),
                            x=0, y=168, z=160, rz=i * 45))
    parts.append(s3d.at(s3d.material(s3d.box("shoulder_strap", 36, 24, 420), *YELLOW),
                        x=150, y=0, z=0))
    return s3d.assembly("wf_carnival_rio_repinique_drum", *parts)
