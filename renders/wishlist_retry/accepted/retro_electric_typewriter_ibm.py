"""Classic IBM Selectric-style electric typewriter with red-enamel shell."""
import sand3d as s3d

RED_ENAMEL = ("painted_metal", "#C43228")
DARK_KEY = ("plastic", "#24262A")
CHROME = ("chrome", "#CFD6DC")
PAPER = ("fabric", "#F4F2EC")


def build():
    parts = []
    # Chamfered red-enamel lower chassis (520 x 440 x 110 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("typewriter_chassis", 520, 440, 110), *RED_ENAMEL), z=0)
    parts.append(chassis)

    # Stepped dark keybank deck & 3 staggered key rows
    keybank = s3d.at(s3d.material(s3d.box("keybank_deck", 460, 180, 24), *DARK_KEY), y=-110, z=104)
    parts.append(keybank)
    for row_i in range(3):
        keys = s3d.at(
            s3d.material(s3d.box(f"keybank_row_{row_i}", 420, 36, 16), *DARK_KEY),
            y=-165 + row_i * 52,
            z=122,
        )
        parts.append(keys)

    # Chrome platen roller + return knob + paper sheet
    with s3d.facets(12):
        platen = s3d.at(
            s3d.material(s3d.cylinder("chrome_platen_roller", 46, 480), *CHROME),
            x=-240, y=110, z=156, ry=90,
        )
        parts.append(platen)
        knob_l = s3d.at(
            s3d.material(s3d.cylinder("platen_knob_l", 42, 26), *CHROME),
            x=-258, y=110, z=156, ry=90,
        )
        knob_r = s3d.at(
            s3d.material(s3d.cylinder("platen_knob_r", 42, 26), *CHROME),
            x=232, y=110, z=156, ry=90,
        )
        parts.extend([knob_l, knob_r])

    paper = s3d.at(s3d.material(s3d.box("loaded_paper_sheet", 210, 10, 140), *PAPER), y=118, z=100)
    parts.append(paper)

    # Carriage return lever on left side (reaching exact x=-260)
    lever_arm = s3d.at(s3d.material(s3d.box("carriage_return_lever", 14, 14, 14), *CHROME), x=-253, y=110, z=148)
    lever_knob = s3d.at(s3d.material(s3d.box("carriage_return_knob", 14, 24, 24), *DARK_KEY), x=-253, y=86, z=144)
    parts.extend([lever_arm, lever_knob])

    return s3d.assembly("retro_electric_typewriter_ibm", *parts)
