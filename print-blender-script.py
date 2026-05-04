import bpy
import os

# ─────────────────────────────────────────
# SETTINGS — change these only
# ─────────────────────────────────────────

OUTPUT_FOLDER = "C:/papercraft/dog/"   # Windows path
# OUTPUT_FOLDER = "/home/yourname/papercraft/dog/"  # Linux/Mac

OUTPUT_FILENAME = "dog_lifesize"

# A1 paper in mm
PAGE_WIDTH_MM  = 594
PAGE_HEIGHT_MM = 841

# scale = 1 means life size
# if your dog in Blender is 1 metre tall → prints 1 metre tall
# change to 2 if you want 2x life size etc.
SCALE = 1

# Glue tab width in mm
STICKER_WIDTH = 10

# ─────────────────────────────────────────
# STEP 1 — clean the mesh first
# ─────────────────────────────────────────

obj = bpy.context.active_object

if not obj or obj.type != 'MESH':
    raise Exception("Select your dog mesh first!")

# Switch to edit mode and clean
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0001)       # merge overlapping verts
bpy.ops.mesh.normals_make_consistent(inside=False)  # fix flipped faces
bpy.ops.mesh.quads_convert_to_tris()                # triangulate (required!)
bpy.ops.object.mode_set(mode='OBJECT')

print("✓ Mesh cleaned and triangulated")

# ─────────────────────────────────────────
# STEP 2 — export as A1 paper model SVG
# ─────────────────────────────────────────

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

filepath = os.path.join(OUTPUT_FOLDER, OUTPUT_FILENAME + ".svg")

bpy.ops.export_mesh.paper_model(
    filepath            = filepath,

    # Page size — A1 in mm
    page_size_preset    = 'USER',
    output_size_x       = PAGE_WIDTH_MM,
    output_size_y       = PAGE_HEIGHT_MM,

    # Life size — scale 1:1
    # addon auto-calculates how many A1 pages are needed
    scale               = SCALE,
    limit_by_page       = False,   # don't shrink pieces to fit — let them spread across pages

    # Glue tabs (the "envelope" flaps for assembly)
    do_create_stickers  = True,
    sticker_width       = STICKER_WIDTH,

    # Edge numbers so you know which tab joins which
    do_create_numbers   = True,

    # Fold lines
    output_type         = 'NONE',  # no texture baking, just fold lines

    # Line styles
    line_style          = 'SOLID',
)

print(f"✓ Exported! Check folder: {OUTPUT_FOLDER}")
print("  Files named: dog_lifesize_page1.svg, _page2.svg ...")