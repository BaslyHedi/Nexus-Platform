"""Assembly animation of the harness-board sandwich (MEC-16), rendered by Blender.

    python3 plate1.py && python3 make-assembly.py      # the model it animates
    blender -b -P animate-harness-board.py                   # -> ../renders/harness-board-animation.mp4, about 30 s at 1080p
    blender -b -P animate-harness-board.py -- --preview      # quarter size, every 4th frame
    blender -b -P animate-harness-board.py -- --still 40     # one PNG at script second 40, for checking a moment
    blender -b -P animate-harness-board.py -- --check        # build and key the scene, render nothing

It follows MEC-16's build steps: plate 2 lies upside down beside the chassis, its parts
go on one by one, the lower fascia panel with the switches joins it, the whole
harness goes on in one take, plate 2 flips over, lowers onto its standoffs, the two plugs go in,
and plate 3 closes the stack. Every part has its own caption. Each shot is framed on what it
shows (render_look.py), so plate 2 and the chassis stay centred side by side. Parts are the assembly's own groups (P1_* from plate1.py,
the chassis from Hiwonder's CAD); the two wires that cross between the decks come from
plate1/states/, one mesh per position.

The hinge is the one plate1.plate2_move() uses: 180 deg about a line along the
vehicle's right side (vehicle X -85, Z 50.56). The flip goes over the top, so plate 2
never passes through the chassis.
"""
import bpy, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from blender_compat import fcurves                                   # noqa: E402
import render_look as R                                              # noqa: E402
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
CAD = os.path.join(HERE, "..", "cad")
OBJ = os.path.join(CAD, "chassis-3deck-fascia.obj")
STATES = os.path.join(CAD, "plate1", "states")
RENDERS = os.path.join(HERE, "..", "renders")
OUT = os.path.join(RENDERS, "harness-board-animation.mp4")
ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
PIVOT = Vector((-85.0, 0.0, 50.56))
LIFT = 60.0

# what stays on plate 1; everything else of ours rides on plate 2
STAY = ("P1_battery", "P1_driver", "P1_tire", "P1_run01a", "P1_run04a", "P1_sm2p-female", "P1_drop-")
PLATE2_CAD = ("obj36_", "obj146_", "obj147_", "obj148_", "obj149_", "FASCIA_LOWER")
DECK3 = ("DECK3", "FASCIA_UPPER")

FPS = 24
SPEED = 2                    # the timeline is written in seconds and plays SPEED times faster
S = lambda sec: int(round(sec * FPS / SPEED)) + 1

# when each part goes onto the upturned plate 2 (seconds), in MEC-16's order
PARTS = [("P1_bus-", 3.0), ("P1_fuse-main", 4.4), ("P1_fuse-motor", 5.6), ("P1_fuse-ubec", 6.8),
         ("P1_ina226", 8.2), ("P1_split-sw1", 9.6), ("P1_ubec", 11.0), ("P1_splice-s1", 12.4),
         ("P1_splice-s2", 13.4), ("P1_splice-s4", 14.2), ("P1_splice-s3", 15.2), ("P1_splice-s5", 16.0), ("P1_splice-s8", 16.8), ("P1_splice-s9", 17.6),
         ("FASCIA_LOWER", 20.5), ("P1_sw1", 21.6), ("P1_sw2", 21.6)]
# S6 and S7 are on plate 2's TOP face, beside the Bauer, which faces the floor while
# plate 2 lies open: a drop-in would push them through the plate. Like the Bauer and
# the carrier, they are simply there from the start.
DROP_IN = S(0.8) - 1         # how long a part takes to settle onto the face

W0 = 25.0                    # the whole harness goes on in one take: every run grows at once
W1 = W0 + 4.0
WIRES = (S(W0), S(W1))
GROW = WIRES[1] - WIRES[0]
FLIP = (S(W1 + 3), S(W1 + 9))            # over the top, lifting LIFT mm
LOWER = (S(W1 + 10.5), S(W1 + 14))       # held a moment at the top, then down onto the standoffs
PLUGS = S(W1 + 15.5)
DECK3_IN = (S(W1 + 19.5), S(W1 + 22.5))
END = S(W1 + 30)
T_FLIP, T_LOWER_END, T_PLUGS, T_DECK3 = W1 + 3, W1 + 14, W1 + 15.5, W1 + 19.5

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.obj_import(filepath=OBJ, use_split_objects=True, use_split_groups=True,
                      forward_axis='Y', up_axis='Z')
sc = bpy.context.scene
for m in bpy.data.materials:              # the workbench reads the viewport colour
    b = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
    if b:
        c = b.inputs["Base Color"].default_value
        m.diffuse_color = (c[0], c[1], c[2], b.inputs["Alpha"].default_value)

meshes = [o for o in sc.objects if o.type == 'MESH']


def on_plate2(o):
    n = o.name
    if n.startswith("P1_"):
        return not n.startswith(STAY)
    return n.startswith(PLATE2_CAD)


def show(o, frames):
    """Visible only inside the given (start, end) frame windows."""
    o.hide_render = True
    o.keyframe_insert("hide_render", frame=1)
    for a, b in frames:
        o.hide_render = False
        o.keyframe_insert("hide_render", frame=a)
        o.hide_render = True
        o.keyframe_insert("hide_render", frame=b)
    for fc in fcurves(o.animation_data.action):
        for k in fc.keyframe_points:
            k.interpolation = 'CONSTANT'


# ---- the hinge: plate 2 and everything on it
hinge = bpy.data.objects.new("hinge", None)
sc.collection.objects.link(hinge)
hinge.location = PIVOT
hinge.rotation_euler = (0, math.pi, 0)
for o in meshes:
    if on_plate2(o):
        o.parent = hinge
        o.matrix_parent_inverse = Matrix.Translation(-PIVOT)
hinge.keyframe_insert("rotation_euler", frame=FLIP[0])
hinge.keyframe_insert("location", frame=FLIP[0])
hinge.rotation_euler = (0, 2 * math.pi, 0)      # the long way round: over the top
hinge.location = PIVOT + Vector((0, 0, LIFT))
hinge.keyframe_insert("rotation_euler", frame=FLIP[1])
hinge.keyframe_insert("location", frame=FLIP[1])
hinge.keyframe_insert("location", frame=LOWER[0])
hinge.location = PIVOT
hinge.keyframe_insert("location", frame=LOWER[1])

# ---- parts go on one by one, dropping onto the face (plate 2's -Z, which is up while open)
for o in meshes:
    n = o.name
    if not n.startswith("P1_") and not n.startswith("FASCIA_LOWER"):
        continue
    for prefix, f in PARTS:
        if n.startswith(prefix):
            f = S(f)
            f = f - S(0.5) + 1 if n.endswith("-tape") else f
            show(o, [(f, END + 1)])
            o.location = (0, 0, -40 if not n.startswith(("FASCIA", "P1_sw")) else -25)
            o.keyframe_insert("location", frame=f)
            o.location = (0, 0, 0)
            o.keyframe_insert("location", frame=f + DROP_IN)
            break

# ---- wires grow, all together
runs = [o for o in meshes if o.name.startswith("P1_run") and on_plate2(o)]
assert len(runs) == 30, len(runs)
for o in runs:
    mod = o.modifiers.new("grow", 'BUILD')
    mod.frame_start, mod.frame_duration = WIRES[0], GROW

# ---- the two crossing wires: tails while open, hanging while lowering, plugged when closed
for o in meshes:
    if o.name.startswith("P1_drop-"):
        show(o, [(PLUGS, END + 1)])


def import_state(state, window):
    d = os.path.join(STATES, state)
    for f in sorted(os.listdir(d)):
        bpy.ops.wm.stl_import(filepath=os.path.join(d, f))
        o = bpy.context.selected_objects[0]
        n = f[:-4]
        m = "connector" if n.endswith("-plug") else (
            "wire_orange" if "vm-plus" in n else ("wire_red" if "plus" in n else "wire_black"))
        o.data.materials.append(bpy.data.materials[m])
        show(o, [window])


import_state("open", (WIRES[1], FLIP[0]))
import_state("raised", (FLIP[1], LOWER[0] + 1))      # while it is held at the top

# ---- plate 3 and the upper panel come down last
for o in meshes:
    if o.name.startswith(DECK3):
        show(o, [(DECK3_IN[0], END + 1)])
        o.location = (0, 0, 90)
        o.keyframe_insert("location", frame=DECK3_IN[0])
        o.location = (0, 0, 0)
        o.keyframe_insert("location", frame=DECK3_IN[1])

# ---- camera: shots framed on what they show (render_look.frame), plate 2 and the chassis side by side while it lies open
scene_objs = [o for o in sc.objects if o.type == 'MESH']
plate2 = [o for o in scene_objs if on_plate2(o)]
CAM, TGT = R.camera(sc)
F = lambda sec: S(sec)
R.shots(CAM, TGT, [
    (F(0), F(1.5), scene_objs, -112, 42, 0.78, (6, 0.05)),                      # establishing: the open plate beside the chassis
    (F(3.0), F(20.0), scene_objs, -98, 55, 0.95, (8, 0.05)),                    # the parts go on; both stay in the picture
    (F(21.0), F(24.5), scene_objs, -90, 55, 0.95, (3, 0.03)),                   # the panel with the switches joins
    (F(25.5), F(T_FLIP - 1), plate2, -84, 60, 0.92, (10, 0.06)),               # the harness, in one take, then a slow push
    (F(T_FLIP + 0.3), F(T_FLIP + 6.5), R.points_over(scene_objs, range(FLIP[0], FLIP[1] + 1, 6)), -62, 32, 0.9, (6, 0.0)),
    (F(T_FLIP + 7.5), F(T_PLUGS - 0.3), scene_objs, -48, 24, 0.9, (6, 0.04)),   # down onto the standoffs
    (F(T_PLUGS + 0.5), F(T_DECK3 - 0.5), scene_objs, -150, 22, 0.88, (-8, 0.04)),  # the plugs, from the vehicle's right side
])
R.orbit(CAM, TGT, F(T_DECK3), END, R.points_over(scene_objs, (DECK3_IN[0], DECK3_IN[1], END)), -160, 20, 26, 20, 0.9, n=14)

# ---- captions, riding with the camera: a heading line and a detail line
CAPTIONS = [((0, 3), "Plate 2 upside down beside the chassis", "pack and driver already on plate 1; the two buses, fuses and splices come from the BOM"),
            ((3.0, 4.4), "1  Both WAGO 221-415 buses, levers down", "(+) bus uses 2 of 5 ports, (-) bus 4 of 5 - the star ground (HW-06)"),
            ((4.4, 5.6), "2  Main fuse holder, 7.5 A", "flat on the face, lid to the side, 3M foam tape"),
            ((5.6, 6.8), "3  Motor fuse holder, 5 A", "its leads reach the driver's splice"),
            ((6.8, 8.2), "4  UBEC fuse holder, 5 A", "lid to the left side"),
            ((8.2, 9.6), "5  INA226 current sensor, upside down", "terminals face plate 2's opening"),
            ((9.6, 11.0), "6  SW1 split: DOMAXWILL 3-port lever clip", "one switched feed becomes the motor and UBEC fuses"),
            ((11.0, 12.4), "7  UBEC (servo supply), jumper set to 6 V first", "35 x 12 x 5 mm, potted - foam tape only"),
            ((12.4, 13.4), "8  Splice S1: SM-2P (+) to the main fuse", "DOMAXWILL 2-port lever clip"),
            ((13.4, 14.2), "9  Splice S2: motor fuse to the driver's VM (+)", "DOMAXWILL 2-port lever clip"),
            ((14.2, 15.2), "10  Splice S4: driver VM (-)", "stacked under S2"),
            ((15.2, 16.0), "11  Splice S3: UBEC fuse to the UBEC (+) input", "DOMAXWILL 2-port lever clip"),
            ((16.0, 16.8), "12  Splice S5: a DOMAXWILL 5-port clip", "UBEC (-), the run to the (-) bus, and both switch LED returns; S3 hangs under it"),
            ((16.8, 17.6), "13  Splice S8: a 3-port clip toward the rear", "one (+) bus port feeds both switches"),
            ((17.6, 20.5), "14  Splice S9: a 3-port clip beside the SW1 split", "S6 (3-port) and S7 for the Bauer already sit on the carrier tray (MEC-17)"),
            ((20.5, 23.5), "15  The lower rear panel, with SW1 and SW2, held to plate 2", "a temporary M3 x 8 into each captive nut (MEC-07)"),
            ((23.5, T_FLIP - 0.5), "16  Wire the whole harness on the bench", "30 runs laid in lanes, side by side; each ends in a clip, a terminal or a plug, never in another wire"),
            ((T_FLIP - 0.5, T_FLIP + 7), "17  Flip plate 2 and the panel over", "nothing crosses the decks yet except the two plugs"),
            ((T_FLIP + 7, T_PLUGS), "18  Lower onto the standoffs", "check nothing is pinched against the pack"),
            ((T_PLUGS, T_DECK3), "19  From the right side: driver VM plug, fuses in, SM-2P last", "the battery connector is the disconnect (HW-08)"),
            ((T_DECK3, T_DECK3 + 13), "20  Plate 3 and the upper panel close the stack", "MEC-16")]
R.captions(sc, CAM, [((S(a), min(S(b), END + 1)), head, detail) for (a, b), head, detail in CAPTIONS], show)

# ---- render
sc.frame_start, sc.frame_end = 1, END
R.look(sc)
R.output(sc, ARGS, OUT, "harness-board", S)
