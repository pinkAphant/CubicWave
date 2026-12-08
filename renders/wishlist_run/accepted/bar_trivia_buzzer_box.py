"""Bar trivia wireless buzzer console with four domed arcade pushbuttons."""
import sand3d as s3d

BODY = ("painted_metal", "#2E343C")
TRIM = ("painted_metal", "#1E2228")
RED = ("light", "#FF4238")
GREEN = ("light", "#38E868")
BLUE = ("light", "#3898FF")
YELLOW = ("light", "#FFCC38")


def build():
    parts = []
    # Main console chassis (260 x 168 x 48 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("buzzer_chassis", 260, 168, 48), *BODY), z=0)
    parts.append(chassis)

    # Four domed arcade pushbuttons (2 per side, reaching z=78)
    with s3d.facets(8):
        for i, (bx, by, mat) in enumerate(((-64, -36, RED), (64, -36, BLUE), (-64, 36, GREEN), (64, 36, YELLOW))):
            btn = s3d.at(s3d.material(s3d.cylinder(f"buzzer_btn_{i}", 48, 30), *mat), x=bx, y=by, z=48)
            parts.append(btn)

    return s3d.assembly("bar_trivia_buzzer_box", *parts)
