"""Hairy bark coconut shell cocktail cup with bendy straw and open paper parasol."""
import sand3d as s3d

BARK = ("bark", "#68442A")
PINK = ("plastic", "#FF4E8A")
YELLOW = ("fabric", "#FFE066")
WHITE = ("ceramic", "#F4F0E8")


def build():
    parts = []
    with s3d.facets(12):
        # Coconut shell cup seated at z=0
        shell = s3d.at(s3d.material(s3d.cylinder("coconut_shell", 106, 96), *BARK), z=0)
        shell = s3d.shell(shell, 10, open="+Z")
        parts.append(shell)

        # Pink bendy straw
        straw = s3d.at(s3d.material(s3d.cylinder("bendy_straw", 10, 110), *PINK), x=18, y=10, z=12)
        parts.append(straw)

        # Open yellow paper parasol on white stick
        stick = s3d.at(s3d.material(s3d.cylinder("parasol_stick", 8, 140), *WHITE), x=-16, y=-10, z=12)
        parts.append(stick)
        parasol = s3d.at(s3d.material(s3d.cone("paper_parasol", 106, 36, d2=16), *YELLOW), x=-16, y=-10, z=132)
        parts.append(parasol)

    return s3d.assembly("tiki_coconut_umbrella", *parts)
