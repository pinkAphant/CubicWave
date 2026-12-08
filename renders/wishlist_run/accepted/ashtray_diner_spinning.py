"""Retro chrome push-button spinning-top ashtray seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C4CCD4")
RED = ("painted_metal", "#C43228")


def build():
    parts = []
    with s3d.facets(12):
        # Lower chrome pedestal base (z=0..24)
        pedestal = s3d.at(
            s3d.material(s3d.cylinder("chrome_pedestal", 118, 24), *CHROME),
            z=0,
        )
        # Red painted-metal lower bowl (z=24..68)
        bowl = s3d.at(
            s3d.material(s3d.cylinder("red_lower_bowl", 112, 44), *RED),
            z=24,
        )
        # Upper chrome spinner cap (z=68..104)
        spinner = s3d.at(
            s3d.material(s3d.cylinder("chrome_spinner_cap", 104, 36), *CHROME),
            z=68,
        )
        # Top red plunger knob (z=104..128)
        knob = s3d.at(
            s3d.material(s3d.cylinder("plunger_knob", 48, 24), *RED),
            z=104,
        )
        parts.extend([pedestal, bowl, spinner, knob])

    return s3d.assembly("ashtray_diner_spinning", *parts)
