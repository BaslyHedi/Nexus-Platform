"""The look every animation shares: bench, light, palette, captions, camera framing and output.

The four animate-*.py scripts build their scenes their own way; what the viewer sees around the parts comes from here, so the videos
match. PALETTE is plain data (plate1.py and make-assembly.py read it without Blender); everything that touches bpy imports it inside.

Framing: a shot names what it is about (objects, or points), the angle it is seen from and how much of the frame it fills. frame()
places the camera so the subject's bounding boxes, as the camera sees them, sit centred in the picture above the caption band. A
subject that moves, grows or appears is framed as it is at that moment, so no shot loses half its frame to empty bench.
"""
import math, os, sys

# ---------------------------------------------------------------- palette (r, g, b, alpha; the values Blender gets, as hex / 255)
BENCH = (0.20, 0.215, 0.24)                  # the background of every video
PALETTE = {
    "plate":    (0.30, 0.32, 0.36, 1),       # the Hiwonder decks: black sheet metal (the CAD's own colour)
    "tray":     (0.925, 0.937, 0.953, 1),    # printed trays, light grey PETG
    "brass":    (0.78, 0.55, 0.22, 1),       # standoffs
    "steel":    (0.64, 0.67, 0.71, 1),       # screws, nuts' faces
    "fr4":      (0.12, 0.48, 0.23, 1),       # green boards
    "wire_red":    (0.86, 0.15, 0.15, 1),
    "wire_black":  (0.07, 0.09, 0.15, 1),
    "wire_orange": (0.98, 0.45, 0.09, 1),
    "wire_green":  (0.09, 0.64, 0.29, 1),
    "wire_teal":   (0.00, 0.62, 0.58, 1),
    "bauer":    (0.18, 0.21, 0.24, 1),
}
CAPTION_BAND = (0.02, 0.02, 0.03, 0.80)
CAPTION_HEAD = (0.97, 0.97, 0.97, 1)
CAPTION_DETAIL = (0.72, 0.84, 1.0, 1)

LENS = 45.0                                  # mm on the 36 mm sensor: a product shot, little wide-angle stretch
ASPECT = 16 / 9
# the picture in lens units: u runs -1..1 across, v -0.5625..0.5625 up. The caption band covers the bottom from v -0.5625 to -0.38.
SAFE_U = 0.94
SAFE_V = (-0.33, 0.52)


# ---------------------------------------------------------------- framing, plain Python
def _sub(a, b): return (a[0] - b[0], a[1] - b[1], a[2] - b[2])
def _add(a, b): return (a[0] + b[0], a[1] + b[1], a[2] + b[2])
def _mul(a, s): return (a[0] * s, a[1] * s, a[2] * s)
def _dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def _cross(a, b): return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
def _unit(a):
    n = math.sqrt(_dot(a, a)) or 1.0
    return _mul(a, 1 / n)


def basis(az, el):
    """Camera axes for a camera at azimuth az, elevation el (degrees) from its target: forward, right, up. Horizon level."""
    a, e = math.radians(az), math.radians(el)
    fwd = (-math.cos(e) * math.cos(a), -math.cos(e) * math.sin(a), -math.sin(e))
    right = _unit(_cross(fwd, (0, 0, 1)))
    return fwd, right, _cross(right, fwd)


def project(points, cam, az, el, lens=LENS):
    """Each point as (u, v) on the picture."""
    fwd, right, up = basis(az, el)
    k = lens / 18.0
    out = []
    for p in points:
        q = _sub(p, cam)
        z = max(_dot(q, fwd), 1e-3)
        out.append((_dot(q, right) / z * k, _dot(q, up) / z * k))
    return out


def frame(points, az, el, fill=0.85, lens=LENS, dx=0.0, dy=0.0):
    """Camera location and target that show `points` centred in the safe area, filling `fill` of it.

    dx, dy move the subject off centre, in fractions of the safe area (rule of thirds: dx = +-0.33 puts it on a third).
    """
    if not points:
        raise ValueError("frame(): the subject has nothing visible at this frame")
    fwd, right, up = basis(az, el)
    n = len(points)
    t = tuple(sum(p[i] for p in points) / n for i in range(3))
    d = max(math.dist(p, t) for p in points) * 3 + 50
    uc = dx * SAFE_U
    vc = (SAFE_V[0] + SAFE_V[1]) / 2 + dy * (SAFE_V[1] - SAFE_V[0]) / 2
    for _ in range(60):
        cam = _sub(t, _mul(fwd, d))
        uv = project(points, cam, az, el, lens)
        us, vs = [q[0] for q in uv], [q[1] for q in uv]
        du, dv = (min(us) + max(us)) / 2 - uc, (min(vs) + max(vs)) / 2 - vc
        s = max((max(us) - min(us)) / (2 * SAFE_U * fill), (max(vs) - min(vs)) / ((SAFE_V[1] - SAFE_V[0]) * fill))
        t = _add(t, _add(_mul(right, du * d * 18 / lens), _mul(up, dv * d * 18 / lens)))
        d *= 1 + 0.6 * (s - 1)
        if abs(du) < 1e-4 and abs(dv) < 1e-4 and abs(s - 1) < 1e-4:
            break
    return _sub(t, _mul(fwd, d)), t


def broadside(points, near_az):
    """The azimuth that sees the subject's long horizontal axis across the picture, on the side nearest near_az (degrees)."""
    n = len(points)
    mx, my = sum(p[0] for p in points) / n, sum(p[1] for p in points) / n
    sxx = sum((p[0] - mx) ** 2 for p in points); syy = sum((p[1] - my) ** 2 for p in points)
    sxy = sum((p[0] - mx) * (p[1] - my) for p in points)
    axis = 0.5 * math.degrees(math.atan2(2 * sxy, sxx - syy))
    best = min((axis + 90 + k * 180 for k in range(-2, 3)), key=lambda a: abs((a - near_az + 180) % 360 - 180))
    return best


# ---------------------------------------------------------------- Blender
def points_of(objs, frame_no=None):
    """World-space bounding-box corners of the objects that render at that frame."""
    import bpy
    from mathutils import Vector
    sc = bpy.context.scene
    if frame_no is not None:
        sc.frame_set(frame_no)
    pts = []
    for o in objs:
        if o.type not in ('MESH', 'CURVE') or o.hide_render:
            continue
        mw = o.matrix_world
        pts += [tuple(mw @ Vector(c)) for c in o.bound_box]
    return pts


def camera(sc, lens=LENS):
    """A camera that tracks an empty, horizon level. Returns (camera, target)."""
    import bpy
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.clip_end = 5000
    cam.data.lens = lens
    sc.collection.objects.link(cam)
    sc.camera = cam
    target = bpy.data.objects.new("target", None)
    sc.collection.objects.link(target)
    tc = cam.constraints.new('TRACK_TO')
    tc.target = target
    tc.track_axis = 'TRACK_NEGATIVE_Z'
    tc.up_axis = 'UP_Y'
    return cam, target


def points_over(objs, frames):
    """The corners over several frames together: a subject that moves is framed so it stays in the picture all the way."""
    pts = []
    for f in frames:
        pts += points_of(objs, f)
    return pts


def _key(cam, target, f, c, t):
    cam.location, target.location = c, t
    cam.keyframe_insert("location", frame=f)
    target.keyframe_insert("location", frame=f)


def shots(cam, target, plan, lens=LENS):
    """Key the camera from a shot list: (start frame, end frame, subject, az, el, fill[, drift]).

    subject: a list of objects (framed as they are at the start frame, and again at the end frame) or of points. drift = (daz, push):
    over the shot the camera turns daz degrees and closes in by push (0.05 = 5 % fuller) - a hold that still breathes. Between two
    shots the camera eases from one to the next.
    """
    for sh in plan:
        f0, f1, subj, az, el, fill = sh[:6]
        daz, push = sh[6] if len(sh) > 6 else (3.0, 0.04)
        for f, a, fl in ((f0, az, fill), (f1, az + daz, fill * (1 + push))):
            pts = subj if subj and isinstance(subj[0], tuple) else points_of(subj, f)
            _key(cam, target, f, *frame(pts, a, el, fl, lens))


def orbit(cam, target, f0, f1, subj, az0, az1, el0, el1, fill, n=12, lens=LENS):
    """Round the subject from az0 to az1 (and el0 to el1), reframed at every one of n + 1 keys."""
    for i in range(n + 1):
        k = i / n
        f = round(f0 + (f1 - f0) * k)
        pts = subj if subj and isinstance(subj[0], tuple) else points_of(subj, f)
        _key(cam, target, f, *frame(pts, az0 + (az1 - az0) * k, el0 + (el1 - el0) * k, fill, lens))


def look(sc):
    """Workbench render with the shared bench, light and outlines, 1080p 24 fps."""
    import bpy
    sc.render.engine = 'BLENDER_WORKBENCH'
    sc.render.fps = 24
    sc.render.resolution_x, sc.render.resolution_y = 1920, 1080
    sc.display.render_aa = '8'
    sh = sc.display.shading
    sh.color_type, sh.light = 'MATERIAL', 'STUDIO'
    sh.studio_light = 'paint.sl'                 # lights the undersides too; the default studio light leaves them black
    sh.use_world_space_lighting = False
    sh.show_cavity = True
    sh.cavity_type = 'BOTH'
    sh.cavity_ridge_factor, sh.cavity_valley_factor = 1.0, 1.0
    sh.show_shadows = True
    sh.shadow_intensity = 0.3
    sh.show_specular_highlight = True
    sh.show_object_outline = True
    sh.object_outline_color = (0.05, 0.06, 0.07)
    sh.background_type = 'VIEWPORT'
    sh.background_color = BENCH
    sc.world = bpy.data.worlds.new("bench")      # the render reads the world, not the viewport
    sc.world.color = BENCH
    sc.view_settings.view_transform = 'Standard'


def captions(sc, cam, entries, show, lens_keys=()):
    """Captions riding with the camera: entries are ((first frame, last frame), heading[, detail]). They keep one size on screen
    whatever the lens: lens_keys = [(frame, lens), ...] for a camera that zooms."""
    import bpy
    holder = bpy.data.objects.new("caption-holder", None)
    sc.collection.objects.link(holder)
    holder.parent = cam
    for f, lens in (lens_keys or [(1, cam.data.lens)]):
        cam.data.lens = lens
        cam.data.keyframe_insert("lens", frame=f)
        holder.scale = (32.0 / lens, 32.0 / lens, 1.0)
        holder.keyframe_insert("scale", frame=f)
    mats = {}
    for name, col in (("caption-band", CAPTION_BAND), ("caption", CAPTION_HEAD), ("caption-detail", CAPTION_DETAIL)):
        m = bpy.data.materials.new(name)
        m.diffuse_color = col
        mats[name] = m
    bpy.ops.mesh.primitive_plane_add(size=1)
    band = bpy.context.active_object
    band.name = "caption-band"
    band.data.materials.append(mats["caption-band"])
    band.parent = holder
    band.location = (0, -5.3, -20.05)            # just behind the text, across the frame (the picture is 22.5 x 12.7 at 20 mm, lens 32)
    band.scale = (24, 2.0, 1)
    for e in entries:
        (a, b), lines = e[0], e[1:]
        rows = [(lines[0], 0.5, -4.95 if len(lines) > 1 else -5.4, "caption")]
        if len(lines) > 1:
            rows.append((lines[1], 0.38, -5.85, "caption-detail"))
        for text, size, y, m in rows:
            cu = bpy.data.curves.new("cap", 'FONT')
            cu.body = text
            cu.size = size
            t = bpy.data.objects.new("cap", cu)
            t.data.materials.append(mats[m])
            sc.collection.objects.link(t)
            t.parent = holder
            t.location = (-10.8, y, -20)         # 20 mm in front of the lens: nothing gets closer
            show(t, [(a, b)])
    return holder


def output(sc, args, out, still_name, frame_of):
    """Render the video to `out`, or with --still SEC one PNG at that moment (--small: 60 %), with --preview half size, every 4th
    frame, or with --check nothing at all (the scene is built and keyed, then the script stops)."""
    import bpy
    from blender_compat import mp4
    renders = os.path.dirname(out)
    if "--check" in args:                        # build and key everything, render nothing
        print(f"checked {os.path.basename(out)}: {sc.frame_end} frames, {sc.frame_end / sc.render.fps:.1f} s")
        sys.exit(0)
    if "--still" in args:
        sec = float(args[args.index("--still") + 1])
        sc.frame_set(frame_of(sec))
        sc.render.resolution_percentage = 60 if "--small" in args else 100
        sc.render.image_settings.file_format = 'PNG'
        sc.render.filepath = os.path.join(renders, f"{still_name}-still-{sec:g}.png")
        bpy.ops.render.render(write_still=True)
        print("wrote", sc.render.filepath)
        sys.exit(0)
    if "--preview" in args:
        sc.render.resolution_percentage = 50
        sc.frame_step = 4
    mp4(sc)
    sc.render.filepath = out
    bpy.ops.render.render(animation=True)
    print("wrote", out)
