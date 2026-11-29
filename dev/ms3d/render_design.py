#!/usr/bin/env python3
# MS 3D Printing · the gallery render · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""Renders a print file (.stl or .3mf) to the gallery picture: every design gets the same view, light, colour,
background and size, so the pictures line up on the portfolio's 3D prints page whatever the part is.

The look, fixed here and nowhere else:
  - 1600 x 1200 px (4:3), with a 640 x 480 px small copy, both WebP;
  - the part as it sits on the build plate (Z up), seen from the front right and above, with no perspective;
  - the part fitted to the frame with the same margin every time, in brass on the navy background, with a soft
    shadow on the plate under it;
  - curved surfaces shaded smooth, edges sharper than 40 degrees kept crisp.

Needs numpy and Pillow only. It reads binary and text STL, and 3MF (objects, components, build transforms and
the model files Bambu Studio keeps in 3D/Objects/). STL has no units; millimetres are assumed.

    python3 render_design.py <model.stl | model.3mf> <out.webp> [--turn 0|90|180|270]
    from render_design import load, size_mm, render
"""
import math, struct, sys, zipfile
import xml.etree.ElementTree as ET

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H, SS = 1600, 1200, 2                 # the picture, and how many times larger it is drawn before smoothing
SMALL = (640, 480)
MARGIN = 0.14                            # of the frame, on every side
AZIMUTH, ELEVATION = 35.0, 28.0          # degrees: turned to show the front right, seen from above
CREASE = 40.0                            # degrees: sharper edges stay crisp
BG_CENTRE, BG_EDGE = (38, 50, 74), (14, 21, 32)      # #26324A to #0E1520, the patches' centre
BRASS = (203, 170, 110)
MAX_TRIANGLES = 1_500_000

CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PROD = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}"
UNITS = {"micron": 0.001, "millimeter": 1.0, "centimeter": 10.0, "inch": 25.4, "foot": 304.8, "meter": 1000.0}


# ---------------------------------------------------------------- reading the model

def load_stl(path):
    d = open(path, "rb").read()
    if len(d) >= 84:
        n = struct.unpack("<I", d[80:84])[0]
        if 84 + n * 50 == len(d):
            a = np.frombuffer(d, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), count=n, offset=84)
            return a["v"].astype(np.float64)
    vs = []
    for line in d.decode("ascii", "ignore").splitlines():
        p = line.split()
        if p and p[0] == "vertex":
            vs.append([float(x) for x in p[1:4]])
    if not vs or len(vs) % 3:
        raise ValueError("not a readable STL file")
    return np.array(vs).reshape(-1, 3, 3)


def load_3mf(path):
    z = zipfile.ZipFile(path)
    names = {n.lower(): n for n in z.namelist()}

    def xml(p):
        k = p.lstrip("/").lower()
        if k not in names:
            raise ValueError("the 3MF file refers to %s, which is not in it" % p)
        return ET.fromstring(z.read(names[k]))

    root = "3D/3dmodel.model"
    if "_rels/.rels" in names:
        for r in ET.fromstring(z.read(names["_rels/.rels"])):
            if r.get("Type", "").endswith("/3dmodel"):
                root = r.get("Target")
    cache = {}

    def model(p):
        k = p.lstrip("/").lower()
        if k not in cache:
            m = xml(p)
            cache[k] = (m, {o.get("id"): o for o in m.iter(CORE + "object")}, UNITS.get(m.get("unit", "millimeter"), 1.0))
        return cache[k]

    def transform(s):
        if not s:
            return np.eye(3), np.zeros(3)
        v = np.array([float(x) for x in s.split()])
        return v[:9].reshape(3, 3), v[9:12]          # 3MF writes points as rows: p' = p A + t

    def resolve(p, oid, depth=0):
        if depth > 16:
            raise ValueError("the 3MF file's components refer to each other in a loop")
        m, objects, unit = model(p)
        o = objects.get(oid)
        if o is None:
            raise ValueError("the 3MF file refers to object %s, which is not in %s" % (oid, p))
        out, mesh, comps = [], o.find(CORE + "mesh"), o.find(CORE + "components")
        if mesh is not None:
            vs = np.array([[float(v.get(a)) for a in "xyz"] for v in mesh.find(CORE + "vertices")])
            ts = np.array([[int(t.get(a)) for a in ("v1", "v2", "v3")] for t in mesh.find(CORE + "triangles")], dtype=int)
            if len(ts):
                out.append(vs[ts] * unit)
        if comps is not None:
            for c in comps:
                A, t = transform(c.get("transform"))
                out += [tri @ A + t * unit for tri in resolve(c.get(PROD + "path") or p, c.get("objectid"), depth + 1)]
        return out

    m, objects, unit = model(root)
    build, tris = m.find(CORE + "build"), []
    items = [] if build is None else [i for i in build if i.get("printable") != "0"]
    if items:
        for item in items:
            A, t = transform(item.get("transform"))
            tris += [tri @ A + t * unit for tri in resolve(item.get(PROD + "path") or root, item.get("objectid"))]
    else:                                             # no build list: every mesh in the file
        for oid, o in objects.items():
            if o.find(CORE + "mesh") is not None:
                tris += resolve(root, oid)
    if not tris:
        raise ValueError("the 3MF file has no printable mesh")
    return np.concatenate(tris)


def load(path):
    """The model's triangles, in millimetres: an array of shape (n, 3, 3)."""
    p = str(path).lower()
    tris = load_3mf(path) if p.endswith(".3mf") else load_stl(path) if p.endswith(".stl") else None
    if tris is None:
        raise ValueError("only .stl and .3mf files can be rendered")
    tris = tris[np.isfinite(tris).all(axis=(1, 2))]
    if not len(tris):
        raise ValueError("the model has no triangles")
    if len(tris) > MAX_TRIANGLES:
        raise ValueError("the model has %d triangles; export it with fewer than %d" % (len(tris), MAX_TRIANGLES))
    return tris


def size_mm(tris):
    """Width, depth and height (X, Y, Z) in millimetres, as the file has the part on the plate."""
    v = tris.reshape(-1, 3)
    return [round(float(x), 1) for x in (v.max(0) - v.min(0))]


# ---------------------------------------------------------------- drawing

def _rot(axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return {"x": np.array([[1, 0, 0], [0, c, -s], [0, s, c]]), "z": np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])}[axis]


def _corner_normals(tris):
    """A normal for each corner of each triangle: the faces meeting at that point are averaged where they meet at
    less than CREASE degrees, so curves shade smooth and real edges stay sharp."""
    fn = np.cross(tris[:, 1] - tris[:, 0], tris[:, 2] - tris[:, 0])
    area = np.linalg.norm(fn, axis=1)
    keep = area > 1e-12
    tris, fn, area = tris[keep], fn[keep], area[keep]
    unit = fn / area[:, None]
    pts = tris.reshape(-1, 3)
    span = float(np.linalg.norm(pts.max(0) - pts.min(0))) or 1.0
    _, vid = np.unique(np.round((pts - pts.min(0)) / (span * 1e-6)).astype(np.int64), axis=0, return_inverse=True)
    vid = vid.reshape(-1)
    order = np.argsort(vid, kind="stable")
    counts = np.bincount(vid)
    starts = np.concatenate([[0], np.cumsum(counts)[:-1]])
    out, cosc = np.zeros((len(pts), 3)), math.cos(math.radians(CREASE))
    for k in np.unique(counts):
        if k == 0:
            continue
        corners = order[starts[counts == k][:, None] + np.arange(k)]           # groups of k corners at one point
        g, wt = unit[corners // 3], fn[corners // 3]
        out[corners] = (g @ g.transpose(0, 2, 1) > cosc).astype(np.float64) @ wt
    ln = np.linalg.norm(out, axis=1)
    out[ln < 1e-12] = np.repeat(unit, 3, axis=0)[ln < 1e-12]
    out /= np.maximum(np.linalg.norm(out, axis=1), 1e-12)[:, None]
    return tris, unit, out.reshape(-1, 3, 3)


def _box_blur(a, r):
    """A box blur of radius r pixels, done with running sums."""
    for axis in (0, 1):
        pad = [(0, 0), (0, 0)]
        pad[axis] = (r + 1, r)
        c = np.cumsum(np.pad(a, pad, mode="edge"), axis=axis, dtype=np.float64)
        n = a.shape[axis]
        hi, lo = [slice(None)] * 2, [slice(None)] * 2
        hi[axis], lo[axis] = slice(2 * r + 1, 2 * r + 1 + n), slice(0, n)
        a = (c[tuple(hi)] - c[tuple(lo)]) / (2 * r + 1)
    return a


def render(tris, out, small=None, turn=0):
    """Draws the gallery picture of the model to `out` (1600 x 1200 WebP) and, if given, the small copy."""
    R = _rot("x", ELEVATION - 90.0) @ _rot("z", -(AZIMUTH + turn))
    tris, unit, normals = _corner_normals(np.asarray(tris, dtype=np.float64))
    sw, sh = W * SS, H * SS
    v = tris @ R.T
    flat = v.reshape(-1, 3)
    mn, mx = flat.min(0), flat.max(0)
    centre = (mn + mx) / 2
    sc = min(sw * (1 - 2 * MARGIN) / max(mx[0] - mn[0], 1e-9), sh * (1 - 2 * MARGIN) / max(mx[1] - mn[1], 1e-9))
    cx, cy = sw / 2, sh * 0.485                       # a little above the middle: the shadow falls below
    X = lambda p: (p[..., 0] - centre[0]) * sc + cx
    Y = lambda p: cy - (p[..., 1] - centre[1]) * sc

    # the faces, nearest kept at each pixel; the smooth normal is kept with it
    fnv = unit @ R.T
    nv = normals @ R.T
    away = fnv[:, 2] < 0                              # either side of a face may show: turn its normals to the eye
    nv[away] *= -1
    x, y, z = X(v), Y(v), v[..., 2] * sc
    zbuf = np.full((sh, sw), -np.inf)
    nbuf = np.zeros((sh, sw, 3), dtype=np.float32)
    x0s = np.maximum(np.floor(x.min(1)).astype(int), 0); x1s = np.minimum(np.ceil(x.max(1)).astype(int), sw - 1)
    y0s = np.maximum(np.floor(y.min(1)).astype(int), 0); y1s = np.minimum(np.ceil(y.max(1)).astype(int), sh - 1)
    den = (y[:, 1] - y[:, 2]) * (x[:, 0] - x[:, 2]) + (x[:, 2] - x[:, 1]) * (y[:, 0] - y[:, 2])
    for i in np.nonzero((np.abs(den) > 1e-9) & (x1s >= x0s) & (y1s >= y0s))[0]:
        x0, x1, y0, y1 = x0s[i], x1s[i], y0s[i], y1s[i]
        xs = np.arange(x0, x1 + 1) + 0.5
        ys = (np.arange(y0, y1 + 1) + 0.5)[:, None]
        w0 = ((y[i, 1] - y[i, 2]) * (xs - x[i, 2]) + (x[i, 2] - x[i, 1]) * (ys - y[i, 2])) / den[i]
        w1 = ((y[i, 2] - y[i, 0]) * (xs - x[i, 2]) + (x[i, 0] - x[i, 2]) * (ys - y[i, 2])) / den[i]
        w2 = 1 - w0 - w1
        m = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
        if not m.any():
            continue
        zz = w0 * z[i, 0] + w1 * z[i, 1] + w2 * z[i, 2]
        sub = zbuf[y0:y1 + 1, x0:x1 + 1]
        m &= zz > sub
        if not m.any():
            continue
        sub[m] = zz[m]
        nn = w0[m][:, None] * nv[i, 0] + w1[m][:, None] * nv[i, 1] + w2[m][:, None] * nv[i, 2]
        nbuf[y0:y1 + 1, x0:x1 + 1][m] = nn

    hit = np.isfinite(zbuf)
    n = nbuf.astype(np.float64)
    n[..., 2] = np.maximum(n[..., 2], 0.03)
    n /= np.maximum(np.linalg.norm(n, axis=2), 1e-9)[..., None]

    # the light: a key from the upper left, a fill from the right, the plate's upward faces a little brighter
    unitv = lambda a: np.array(a, dtype=np.float64) / np.linalg.norm(a)
    key, fill, up = unitv([-0.50, 0.62, 0.62]), unitv([0.72, 0.05, 0.55]), R @ np.array([0.0, 0.0, 1.0])
    half = unitv(key + np.array([0, 0, 1.0]))
    dif = np.clip(n @ key, 0, 1)
    shade = 0.30 + 0.56 * dif + 0.15 * np.clip(n @ fill, 0, 1) + 0.10 * np.clip(n @ up, 0, 1)
    spec = 0.20 * np.clip(n @ half, 0, 1) ** 42
    rim = 0.07 * (1 - n[..., 2]) ** 3
    # hollows a little darker: where a point lies behind the surface around it
    r = max(2, int(sw * 0.012))
    zfill = np.where(hit, zbuf, 0.0)
    cover = _box_blur(_box_blur(hit.astype(np.float64), r), r)
    around = _box_blur(_box_blur(zfill, r), r) / np.maximum(cover, 1e-6)
    hollow = np.clip((around - zfill) / (r * 1.6), 0, 1) * 0.42
    shade = shade * (1 - np.where(hit, hollow, 0))
    col = np.clip(shade[..., None] * (np.array(BRASS) / 255.0) + spec[..., None] + rim[..., None], 0, 1)

    # the background, and the part's shadow on the plate
    yy, xx = np.mgrid[0:sh, 0:sw]
    d = np.sqrt(((xx - sw * 0.5) / sw) ** 2 + ((yy - sh * 0.36) / sw) ** 2) / 0.62
    t = np.clip(d, 0, 1)[..., None]
    bg = (np.array(BG_CENTRE) * (1 - t) + np.array(BG_EDGE) * t) / 255.0
    world = tris.reshape(-1, 3)
    ray = unitv([0.22, -0.30, 1.0])                   # the shadow falls a little toward the viewer and the right
    foot = world - ray * ((world[:, 2] - world[:, 2].min()) / ray[2])[:, None]
    fv = (foot @ R.T).reshape(-1, 3, 3)
    q = 4                                             # the shadow is soft, so it is drawn smaller
    mask = Image.new("L", (sw // q, sh // q), 0)
    pen = ImageDraw.Draw(mask)
    fx, fy = X(fv) / q, Y(fv) / q
    for a in range(len(fv)):
        pen.polygon([(fx[a, 0], fy[a, 0]), (fx[a, 1], fy[a, 1]), (fx[a, 2], fy[a, 2])], fill=255)
    soft = np.asarray(mask.filter(ImageFilter.GaussianBlur(sw / q * 0.016)).resize((sw, sh), Image.BILINEAR), dtype=np.float64) / 255
    tight = np.asarray(mask.filter(ImageFilter.GaussianBlur(sw / q * 0.004)).resize((sw, sh), Image.BILINEAR), dtype=np.float64) / 255
    bg = bg * (1 - 0.34 * soft - 0.22 * tight)[..., None]

    img = np.where(hit[..., None], col, bg)
    im = Image.fromarray((np.clip(img, 0, 1) * 255 + 0.5).astype(np.uint8), "RGB").resize((W, H), Image.LANCZOS)
    im.save(out, "WEBP", quality=90, method=6)
    if small:
        im.resize(SMALL, Image.LANCZOS).save(small, "WEBP", quality=86, method=6)
    return im


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        sys.exit(__doc__)
    turn = int(sys.argv[sys.argv.index("--turn") + 1]) if "--turn" in sys.argv else 0
    model = load(args[0])
    render(model, args[1], small=args[1][:-5] + "-640.webp" if args[1].endswith(".webp") else None, turn=turn)
    print("%s: %d triangles, %s mm" % (args[0], len(model), " x ".join(str(s) for s in size_mm(model))))
