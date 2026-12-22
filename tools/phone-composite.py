#!/usr/bin/env python3
"""Composite an app screenshot onto the phone screen in a photo -> static/images/booking-phone.webp.

Fits a rounded rectangle (in the phone's own coordinates) through a homography to the
photo's screen edge with sub-pixel accuracy: 4 corners + corner radius are optimised
(Nelder-Mead) so the anti-aliased model matches a soft screen/bezel alpha in a band
around the edge. The notch (top centre) and home indicator are ignored; the screenshot
covers them. Fingers over the screen are kept on top. The photo's own screen fall-off
is multiplied in so exposure matches.

Requires numpy and Pillow. Regenerate the front page image (photo: Pexels 6611918,
download the original, ~2000 px wide):

  python3 -I tools/phone-composite.py pexels-6611918.jpg \
      content/guide/screenshots/book-service-times.webp $TMPDIR/phone-full.png \
      1035,1590 560,950,1560,2150 static/images/booking-phone.webp 900

usage: phone-composite.py photo screenshot out.png seed_x,seed_y [crop x0,y0,x1,y1 out.webp max_w]
  seed  a pixel inside the blank screen; crop and seed are in photo pixels (2000 px wide).
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

photo_path, shot_path, out_path, seed_s = sys.argv[1:5]
photo = Image.open(photo_path).convert("RGB")
shot = Image.open(shot_path).convert("RGB")
W, H = photo.size
P = np.asarray(photo).astype(np.float64)
lum = P @ np.array([0.299, 0.587, 0.114])
sw, sh = shot.size
seed = tuple(int(v) for v in seed_s.split(","))

# --- Hard mask (flood fill) for initialisation and the light field.
thr = lum[seed[1], seed[0]] * 0.62
b = Image.fromarray((lum > thr).astype(np.uint8) * 100).copy()
ImageDraw.floodfill(b, seed, 255)
mask = np.asarray(Image.fromarray(((np.asarray(b) == 255) * 255).astype(np.uint8)).filter(ImageFilter.MedianFilter(5))) > 127

# --- Soft photo alpha: 0 at bezel darkness, 1 at the local screen brightness.
k = 41
num = np.asarray(Image.fromarray(np.clip(lum * mask, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(k)), float)
den = np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(k)), float) / 255
hi = num / np.maximum(den, 1e-3)
lo = np.percentile(lum[(~mask) & (np.asarray(Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(15))) > 127)], 30)
alpha_photo = np.clip((lum - lo) / np.maximum(hi - lo, 1), 0, 1)
print(f"bezel lum ~{lo:.0f}, screen lum ~{np.median(hi[mask]):.0f}")

# --- Initial corners from PCA extents of the mask.
ys, xs = np.nonzero(mask)
pts = np.stack([xs, ys], 1).astype(float); c = pts.mean(0)
_, _, vt = np.linalg.svd(pts - c, full_matrices=False)
al, as_ = vt[0], vt[1]
if al[1] < 0: al = -al
if as_[0] < 0: as_ = -as_
pl, ps = (pts - c) @ al, (pts - c) @ as_
L0, L1 = np.percentile(pl, [0.1, 99.9]); S0, S1 = np.percentile(ps, [0.1, 99.9])
corner = lambda l, s: c + l * al + s * as_
init = np.array([corner(L0, S0), corner(L0, S1), corner(L1, S1), corner(L1, S0)])  # TL TR BR BL

# --- Band of pixels around the edge where the fit is evaluated.
m8 = Image.fromarray((mask * 255).astype(np.uint8))
band = (np.asarray(m8.filter(ImageFilter.MaxFilter(13))) > 127) & ~(np.asarray(m8.filter(ImageFilter.MinFilter(13))) > 127)
by, bx = np.nonzero(band)
bx = bx.astype(float) + 0.0; by = by.astype(float)
A_photo = alpha_photo[band]
print("band px", len(bx))

def homography(src, dst):
    A, Bv = [], []
    for (x, y), (u, v) in zip(src, dst):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        Bv += [u, v]
    return np.append(np.linalg.solve(np.array(A, float), np.array(Bv, float)), 1).reshape(3, 3)

SRC = np.array([(0, 0), (sw, 0), (sw, sh), (0, sh)], float)

def apply(Hm, x, y):
    w = Hm[2, 0] * x + Hm[2, 1] * y + Hm[2, 2]
    return (Hm[0, 0] * x + Hm[0, 1] * y + Hm[0, 2]) / w, (Hm[1, 0] * x + Hm[1, 1] * y + Hm[1, 2]) / w

def sdf(u, v, r):
    qx = np.abs(u - sw / 2) - (sw / 2 - r)
    qy = np.abs(v - sh / 2) - (sh / 2 - r)
    return np.hypot(np.maximum(qx, 0), np.maximum(qy, 0)) + np.minimum(np.maximum(qx, qy), 0) - r

def model_alpha(corners, r, x, y, grow=0.0):
    """Anti-aliased coverage of the rounded screen at photo pixels (x, y)."""
    Hm = homography(corners, SRC)
    u, v = apply(Hm, x, y)
    d = sdf(u, v, r)
    # Photo-space distance: divide by the gradient magnitude of d w.r.t. photo coords.
    ux, vx = apply(Hm, x + 0.5, y); ux2, vx2 = apply(Hm, x - 0.5, y)
    uy, vy = apply(Hm, x, y + 0.5); uy2, vy2 = apply(Hm, x, y - 0.5)
    gx = sdf(ux, vx, r) - sdf(ux2, vx2, r); gy = sdf(uy, vy, r) - sdf(uy2, vy2, r)
    dp = d / np.maximum(np.hypot(gx, gy), 1e-6)
    return np.clip(0.5 - dp + grow, 0, 1), u, v

def loss(params):
    corners = params[:8].reshape(4, 2); r = params[8] * sw
    if not (0.03 < params[8] < 0.25): return 1e18
    a, u, v = model_alpha(corners, r, bx, by)
    # Ignore the notch (top centre) — the screenshot covers it.
    keep = ~((v < 0.065 * sh) & (u > 0.17 * sw) & (u < 0.83 * sw))
    return np.sum((a[keep] - A_photo[keep]) ** 2)

def nelder_mead(f, x0, step, iters=4000, tol=1e-6):
    n = len(x0)
    simplex = [x0] + [x0 + np.eye(n)[i] * step[i] for i in range(n)]
    vals = [f(x) for x in simplex]
    for it in range(iters):
        order = np.argsort(vals); simplex = [simplex[i] for i in order]; vals = [vals[i] for i in order]
        if abs(vals[-1] - vals[0]) < tol * (abs(vals[0]) + 1e-9) and it > 50: break
        cen = np.mean(simplex[:-1], 0)
        xr = cen + (cen - simplex[-1]); fr = f(xr)
        if fr < vals[0]:
            xe = cen + 2 * (cen - simplex[-1]); fe = f(xe)
            simplex[-1], vals[-1] = (xe, fe) if fe < fr else (xr, fr)
        elif fr < vals[-2]:
            simplex[-1], vals[-1] = xr, fr
        else:
            xc = cen + 0.5 * (simplex[-1] - cen); fc = f(xc)
            if fc < vals[-1]:
                simplex[-1], vals[-1] = xc, fc
            else:
                simplex = [simplex[0]] + [simplex[0] + 0.5 * (s - simplex[0]) for s in simplex[1:]]
                vals = [vals[0]] + [f(s) for s in simplex[1:]]
    return simplex[int(np.argmin(vals))], min(vals), it

x = np.append(init.flatten(), 0.105)
print("initial loss", loss(x))
for rnd, st in enumerate([4.0, 1.0, 0.3, 0.1]):
    x, fv, its = nelder_mead(loss, x, np.append(np.full(8, st), st / sw * 2))
    print(f"round {rnd}: loss {fv:.2f} after {its} iters, radius {x[8]:.4f}")
corners = x[:8].reshape(4, 2); r = x[8] * sw
print("corners TL TR BR BL", np.round(corners, 2).tolist())
a, u, v = model_alpha(corners, r, bx, by)
res = a - A_photo
keep = ~((v < 0.065 * sh) & (u > 0.17 * sw) & (u < 0.83 * sw))
print(f"edge residual rms {np.sqrt(np.mean(res[keep]**2)):.3f} (alpha units)")

# --- Render.
x0, y0 = int(corners[:, 0].min()) - 8, int(corners[:, 1].min()) - 8
x1, y1 = int(corners[:, 0].max()) + 9, int(corners[:, 1].max()) + 9
gy, gx = np.mgrid[y0:y1, x0:x1].astype(float)
alpha, U, V = model_alpha(corners, r, gx, gy, grow=0.6)  # cover the anti-aliased rim of the white screen

# Occluders (fingers): inside the model but clearly not screen-bright, away from notch/home bar.
inside = alpha > 0.99
dark = alpha_photo[y0:y1, x0:x1] < 0.5
phone_ui = (V < 0.07 * sh) | (V > 0.95 * sh)
occl = inside & dark & ~phone_ui
occl = np.asarray(Image.fromarray((occl * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(5))) > 127
print("occluder px", int(occl.sum()))
alpha = alpha * (1 - np.asarray(Image.fromarray((occl * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.0)), float) / 255)

# Screenshot sampled through the homography (supersampled source, bicubic).
SS = 4
big = np.asarray(shot.resize((sw * SS, sh * SS), Image.LANCZOS), float)
Hm = homography(corners, SRC * SS)
uu, vv = apply(Hm, gx, gy)
crop_img = Image.fromarray(big.astype(np.uint8))
Hc = Hm @ np.array([[1, 0, x0], [0, 1, y0], [0, 0, 1]], float)
Hc = Hc / Hc[2, 2]
warped = np.asarray(crop_img.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, tuple(Hc.flatten()[:8]), Image.BICUBIC), float)

# Light: the photo's screen fall-off (luminance) with a hint of its colour.
Pc = P[y0:y1, x0:x1]
mk = mask[y0:y1, x0:x1]
kk = 31
numc = np.asarray(Image.fromarray(np.clip(Pc * mk[..., None], 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(kk)), float)
denc = np.asarray(Image.fromarray((mk * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(kk)), float)[..., None] / 255
light = numc / np.maximum(denc, 1e-3) / 255
light = light / np.percentile(light[mk].max(1), 99)
grey = light.mean(2, keepdims=True)
light = np.clip(grey + 0.3 * (light - grey), 0, 1) * 0.98
out = P.copy()
out[y0:y1, x0:x1] = Pc * (1 - alpha[..., None]) + warped * light * alpha[..., None]
res_img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))
res_img.save(out_path)
if len(sys.argv) > 6:
    cx0, cy0, cx1, cy1 = (int(t) for t in sys.argv[5].split(","))
    webp, maxw = sys.argv[6], int(sys.argv[7])
    cimg = res_img.crop((cx0, cy0, cx1, cy1)); cimg.thumbnail((maxw, maxw * 3), Image.LANCZOS)
    cimg.save(webp, "WEBP", quality=82, method=6); print("webp", cimg.size)
