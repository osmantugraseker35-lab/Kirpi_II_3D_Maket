"""BMC KIRPI II 4x4 - 1:50 basilabilir sergi maketi (yalniz dis gorunus).
BMC sayfasi: boy 7425, en 2880, yukseklik 2900 mm. Ayrinti yerleri BMC galerisindeki yan/on/arka gorsellerden oranlama.
Koordinatlar mm. X: arkadan buruna, Y: sol (+Y), Z: yukari, z=0 yer.
"""
import os, sys
import numpy as np
from manifold3d import Manifold, CrossSection, JoinType
from ortak import *

HW = 25.9                     # govde yari genisligi
ZU = 31.6                     # ust govde / alt sase ayrimi
XR, XS, XN = 4.8, 105.4, 147.2     # arka yuz, on cam dibi, burun yuzu
AKS = (31.5, 124.4)
WR, WZ, WIN, WOUT = 12.4, 12.4, 20.3, 28.7
TW = 15.0                     # camurluk icindeki tekne yari genisligi
SX, SZ, SIN = 7.0, 40.0, 26.6      # stepne merkezi ve ic yuzu
KX, KY, KZ = 92.0, -1.0, 60.8      # kule


def daire(u, v, r, n=64):
    return CrossSection.circle(r, n).translate([u, v])


def cerceve(c, w):
    return c.offset(w, JT) - c


def yan(c, s, d0, d1, y=HW):
    """XZ kesiti yan duvara: d = duvardan disa."""
    return c_xz(c, s * (y + d0), s * (y + d1))


def kab(x0, x1, z0, z1, s, h=0.5, y=HW, yon=1):
    """Yan duvara kabartma. yon=+1: alt yuzu 45 derece (dik basilan parca), -1: ust yuzu (ters basilan)."""
    d = box(x0, x1, s * (y - 0.1), s * y, z0 - h * (yon > 0), z1 + h * (yon < 0))
    return hull(d, box(x0, x1, s * (y - 0.1), s * (y + h), z0, z1))


def on(y0, y1, z0, z1, h=0.6, yon=1, x=XN):
    d = box(x - 1.0, x, y0, y1, z0 - h * (yon > 0), z1 + h * (yon < 0))
    return hull(d, box(x - 0.1, x + h, y0, y1, z0, z1))


def arka(y0, y1, z0, z1, h=0.6, yon=1, x=XR):
    d = box(x, x + 0.5, y0, y1, z0 - h * (yon > 0), z1 + h * (yon < 0))
    return hull(d, box(x - h, x + 0.1, y0, y1, z0, z1))


def civata_y(x, z, s, y=HW, r=0.42):
    return Manifold.cylinder(0.55, r, r * 0.8, 12).rotate([-90 * s, 0, 0]).translate([x, s * (y - 0.1), z])


def civata_x(y, z, x=XR, r=0.42):
    return Manifold.cylinder(0.55, r, r * 0.8, 12).rotate([0, -90, 0]).translate([x + 0.1, y, z])


# ------------------------------------------------------------ teker (yerel: merkez eksende, dis yuz y = +gen)
GEN = WOUT - WIN


def teker_yap():
    lastik = daire(0, 0, WR, 96)
    govde = c_xz(lastik, 0, GEN - 1.0) + hull(c_xz(lastik, GEN - 1.01, GEN - 1.0), c_xz(lastik.offset(-1.0, JT), GEN - 0.01, GEN))
    govde = govde ^ hull(c_xz(lastik.offset(-0.7, JT), 0, 0.01), c_xz(lastik, 0.7, GEN))
    for k in range(18):                                   # V dizilisli sirt bloklari
        a = 360 / 18 * k
        for y0, y1, da in ((-1, GEN * 0.5, 0.0), (GEN * 0.5, GEN + 1, 9.0)):
            govde -= box(WR - 1.1, WR + 1, y0, y1, -0.5, 0.5).rotate([0, a + da, 0])
    govde -= c_xz(daire(0, 0, WR + 1) - daire(0, 0, WR - 0.6), GEN / 2 - 0.3, GEN / 2 + 0.3)
    oluk = daire(0, 0, 7.6) - daire(0, 0, 6.9)            # jant cemberi
    oluk += daire(0, 0, 10.0) - daire(0, 0, 9.5)          # yanak halkasi
    oluk += daire(0, 0, 2.6) - daire(0, 0, 2.0)
    delik = CrossSection()
    for k in range(10):
        a = 2 * np.pi * k / 10
        delik += daire(4.8 * np.cos(a), 4.8 * np.sin(a), 0.72, 20)
    oluk += delik
    govde -= c_xz(oluk, GEN - 0.7, GEN + 1)
    jant = govde ^ c_xz(daire(0, 0, 7.25), GEN - 1.6, GEN + 1)
    jant -= c_xz(delik, GEN - 1.4, GEN)
    taban = govde ^ c_xz(delik, GEN - 1.3, GEN - 0.7)      # jant deliklerinin dibi (renk)
    return govde, jant - taban, taban


TEKER, JANT, TABAN = teker_yap()
D_TEK = d_sect(2.4, 1.55)
PIN_DX = 1.15           # pim eksenden kacik (sol geri, sag ileri): stepne yuvasi arka yuze yaklasmasin


def teker_koy(x, z, s, yic):
    """Ic yuzu |y| = yic olan teker; pim ice dogru."""
    pim = peg(D_TEK, 4.65).rotate([90, 0, 0]).translate([x - s * PIN_DX, yic, z])
    g, j, d = (m.translate([x, yic, z]) for m in (TEKER, JANT, TABAN))
    if s < 0:
        pim, g, j, d = (m.mirror([0, 1, 0]) for m in (pim, g, j, d))
    return g + pim, {"lastik": g - j - d, "kum": j, "koyu": (pim - g) + d}, pim


def teker_yuva(x, z, s, yuz, pah=0.2):
    """Duvar yuzu |y| = yuz; yuva iceri dogru."""
    m = socket(D_TEK, 4.9, pah).rotate([90, 0, 0]).translate([x, yuz, z])
    return m if s > 0 else m.mirror([0, 1, 0])


J = []
# ------------------------------------------------------------ on cam
_L = float(np.hypot(3.8, 13.0))


def cam_on(c, d0, d1):
    """Egik on cam: u = y, v = yuzey boyunca yukari, d = disa."""
    return c.extrude(d1 - d0).translate([0, 0, d0]).transform(
        [[0, -3.8 / _L, 13.0 / _L, XS], [1, 0, 0, 0], [0, 13.0 / _L, 3.8 / _L, 47.0]])


# izgara (iki parcaya da uygulanir)
IZGARA = cs([(-15.2, 20.6), (15.2, 20.6), (13.8, 37.0), (-13.8, 37.0)])
izgara_oyuk = c_yz(IZGARA, XN - 1.3, XN + 3)
izgara_koyu = c_yz(IZGARA, XN - 1.8, XN - 1.2)
izgara_ek = c_yz(cerceve(IZGARA, 0.8), XN - 0.2, XN + 0.5)
izgara_dilim = union(c_yz(IZGARA.offset(0.1, JT) ^ rect(-20, z, 20, z + 0.65), XN - 1.35, XN - 0.05) for z in np.arange(21.5, 36.0, 1.25))

# ------------------------------------------------------------ UST GOVDE
kabin = xz([[XR, ZU], [XS, ZU], [XS, 47.0], [101.6, 60.0], [62, 60.0], [8, 58.4], [XR, 56.5]], -30, 30)
kabin ^= c_yz(cs([(-HW, ZU - 1), (HW, ZU - 1), (HW, 55.0), (21.4, 60.6), (-21.4, 60.6), (-HW, 55.0)]), 0, 120)
kaput = xz([[XS - 0.5, ZU], [XN, ZU], [XN, 37.6], [144.0, 39.8], [XS - 0.5, 47.0]], -30, 30)
kaput ^= xy([[100, -HW], [145.6, -HW], [XN, -24.4], [XN, 24.4], [145.6, HW], [100, HW]], 0, 80)
kaput ^= c_yz(cs([(-HW, ZU - 1), (HW, ZU - 1), (HW, 38.0), (19.0, 47.6), (-19.0, 47.6), (-HW, 38.0)]), 90, 160)
ust = kabin + kaput

ek, oyuk, sonra, cam, koyu, krem, kirmizi = [], [], [], [], [], [], []

# on camlar, cerceve ve tel kafes
for y0, y1 in ((-19.3, -0.9), (0.9, 19.3)):
    p = cs([(y0, 1.3), (y1, 1.3), (y1, 9.2), (y1 - 1.8 * (y1 > 2), 11.6), (y0 + 1.8 * (y0 < -2), 11.6), (y0, 9.2)])
    ek.append(cam_on(cerceve(p, 0.9), -0.2, 0.6))
    oyuk.append(cam_on(p, -0.8, 1.5))
    cam.append(cam_on(p, -1.3, -0.8))
    tel = CrossSection()
    for u in np.arange(y0 + 1.9, y1 - 1.0, 2.3):
        tel += rect(u, 0.8, u + 0.45, 12.1)
    for v in (3.8, 6.4, 9.0):
        tel += rect(y0 - 0.3, v, y1 + 0.3, v + 0.45)
    sonra.append(cam_on(tel ^ p.offset(0.3, JT), -0.85, -0.1))

# yan camlar: kapi cami (egik on kenar) ve arkada dort kucuk pencere, panjurlu
KAPI_CAM = cs([(84.0, 47.4), (95.5, 47.4), (99.0, 50.4), (99.0, 54.4), (84.0, 54.4)])
PENCERE = [(16.9, 25.0), (29.3, 37.2), (41.3, 49.6), (53.7, 61.8)]
for s in (1, -1):
    for p, pitch in [(KAPI_CAM, 1.5)] + [(rect(a, 49.2, b, 53.8), 1.45) for a, b in PENCERE]:
        b = p.bounds()
        ek.append(yan(cerceve(p, 0.7), s, -0.2, 0.45))
        oyuk.append(yan(p, s, -0.7, 1.5))
        cam.append(yan(p, s, -1.1, -0.7))
        for z in np.arange(b[1] + 0.9, b[3] - 0.5, pitch):
            sonra.append(yan(p ^ rect(b[0] - 1, z, b[2] + 1, z + 0.5), s, -0.75, -0.15))
    # atis delikleri: menteseli kucuk kapaklar
    for a, b in PENCERE:
        m = (a + b) / 2
        ek.append(kab(m - 1.5, m + 1.5, 43.6, 46.6, s, 0.45))
        ek.append(civata_y(m, 45.1, s, HW + 0.4, 0.6))
        mn = kab(m - 1.3, m + 1.3, 46.8, 47.6, s, 0.7)
        ek.append(mn)
        koyu.append(mn)
    # plaka ek yerleri
    for x in (15.2, 39.3, 63.5, 77.5):
        oyuk.append(box(x, x + 0.45, s * (HW - 0.4), s * (HW + 1), ZU, 54.6))
    oyuk.append(box(XR if s > 0 else 12.0, 63.5, s * (HW - 0.4), s * (HW + 1), 41.6, 42.05))   # sagda stepne yuvasinin ustunde yok
    for x in (13.8, 16.8, 37.8, 40.8, 62.0, 65.0, 76.0):
        for z in (34.0, 40.4, 43.2, 47.5):
            ek.append(civata_y(x, z, s))
    for x in np.arange(8.0, 80.0, 6.0):
        ek.append(civata_y(float(x), 55.8 - 1.4, s))

    # kapi: oluk, mentese, kol
    kapi = cs([(81.4, 20), (100.8, 20), (100.8, 56.0), (81.4, 56.0)])
    oyuk.append(yan(cerceve(kapi, 0.5), s, -0.45, 1))
    for z in (36.0, 44.5):
        ek.append(kab(101.6, 103.8, z, z + 2.0, s, 0.7))
        ek.append(civata_y(102.7, z + 1.0, s, HW + 0.6, 0.5))
    ek.append(kab(83.2, 86.6, 41.0, 41.8, s, 0.7))
    ek.append(civata_y(86.5, 44.2, s, r=0.9))
    kol = kab(83.2, 86.6, 41.0, 41.8, s, 0.7)
    koyu.append(kol)
    for z in (34.0, 39.0, 49.0, 53.0):
        ek.append(civata_y(103.2, z, s))
    # kapi arkasindaki siyah tutamak
    yol = [(79.6, 33.4), (79.6, 42.0), (80.6, 45.5), (79.6, 53.6)]
    cub = []
    for (x0, z0), (x1, z1) in zip(yol, yol[1:]):
        cub.append(hull(box(x0 - 0.4, x0 + 0.4, s * (HW + 0.2), s * (HW + 0.95), z0 - 0.3, z0 + 0.4),
                        box(x1 - 0.4, x1 + 0.4, s * (HW + 0.2), s * (HW + 0.95), z1 - 0.3, z1 + 0.4)))
        cub.append(hull(box(x0 - 0.4, x0 + 0.4, s * (HW - 0.1), s * HW, z0 - 1.3, z0 + 0.4),
                        box(x0 - 0.4, x0 + 0.4, s * (HW - 0.1), s * (HW + 0.95), z0 - 0.3, z0 + 0.4)))
    cub.append(hull(box(79.2, 80.0, s * (HW - 0.1), s * HW, 52.3, 54.0), box(79.2, 80.0, s * (HW - 0.1), s * (HW + 0.95), 53.3, 54.0)))
    ek += cub
    koyu += cub
    # KIRPI II yazisi: harf cizgisi 0.4'un altina inmeyen en kucuk boy
    c, w = kalin_yazi("KİRPİ II", 2.4)
    if s > 0:
        c = c.mirror([1, 0]).translate([w, 0])
    yz_ = c.translate([(131.8 if s > 0 else 129.1) - w / 2, 33.2])
    ek.append(yan(yz_, s, -0.1, 0.35))
    koyu.append(yan(yz_, s, -0.1, 0.35))
    for x, z in ((108.5, 34.0), (108.5, 37.0), (118.5, 37.0), (140.0, 36.5)):
        if s > 0 or x != 118.5:                       # sagda panjurun yeri
            ek.append(civata_y(x, z, s))

# sol yan: uzun yatay boru (yalniz solda)
boru = cylx(14.0, 63.0, HW + 0.5, 38.6, 0.85, 24) + box(14.0, 63.0, HW - 0.1, HW + 0.5, 37.9, 39.3)
boru += hull(box(14.0, 63.0, HW - 0.1, HW, 36.4, 38.6), box(14.0, 63.0, HW - 0.1, HW + 1.0, 37.9, 38.6))
for x in (13.6, 63.4):
    boru += hull(box(x - 1.2, x + 1.2, HW - 0.1, HW, 35.8, 40.4), box(x - 1.2, x + 1.2, HW - 0.1, HW + 1.4, 37.4, 40.2))
ek.append(boru)


def sondurucu(x, s, z0):
    g = Manifold.cylinder(8.0, 1.5, 1.5, 24).translate([x, s * (HW + 0.9), z0])
    g += Manifold.cylinder(1.4, 1.5, 0.7, 24).translate([x, s * (HW + 0.9), z0 + 7.99])
    g += hull(box(x - 1.5, x + 1.5, s * (HW - 0.1), s * HW, z0 - 2.4, z0), box(x - 1.5, x + 1.5, s * (HW - 0.1), s * (HW + 2.3), z0 - 0.2, z0 + 0.3))
    g += box(x - 0.7, x + 0.7, s * (HW - 0.1), s * (HW + 1.0), z0, z0 + 10.0)
    return g


g = sondurucu(10.5, 1, 35.0)
ek.append(g)
kirmizi.append(g)


def yatik_tup(x, s, z, aci=35.0):
    """Arkaya dogru yukselen tup ve altindaki 45 derece besik."""
    g = cylx(-4.0, 4.4, 0, 0, 1.5, 32)
    g += Manifold.cylinder(1.4, 0.7, 1.5, 32).rotate([0, 90, 0]).translate([-5.39, 0, 0])
    g += box(-6.2, -5.3, -0.55, 0.55, -0.55, 0.55)
    koy = lambda m: m.rotate([0, aci, 0]).translate([x, s * (HW + 0.9), z])
    alt_yari = g ^ box(-7, 5, -2, 2, -2, 0)
    taban = alt_yari.rotate([0, aci, 0]).scale([1, 0.04, 1]).translate([x, s * (HW - 0.05), z - 2.4])
    return koy(g), hull(koy(alt_yari), taban) + koy(g)


tup, besik = yatik_tup(38.5, -1, 39.8)
ek.append(besik)
kirmizi.append(tup)

# sag kaput yaninda dikey siyah panjur: kaput yan egimini izler
_ye = HW - (44.9 - 38.0) * 6.9 / 9.6                   # egik yuzun z=44.9'daki yari genisligi
pn = c_yz(cs([(-HW + 2.5, 35.4), (-HW, 35.4), (-HW - 0.6, 36.0), (-HW - 0.6, 38.0), (-_ye - 0.7, 44.9), (-_ye + 2.0, 44.9)]), 113.6, 119.4)
pn ^= xz([[113.0, 30.0], [120.0, 30.0], [120.0, 44.0], [113.0, 45.2]], -40, 0)
ek.append(pn)
citalar = union(box(114.3, 118.7, -40, 0, float(z), float(z) + 0.5) for z in np.arange(36.4, 43.8, 1.15))
oyuk.append((pn - pn.translate([0, 0.6, 0])) ^ citalar)
koyu.append(pn)

# stepne yatagi (sag arka)
ek.append(hull(Manifold.cylinder(0.1, 6.0, 6.0, 48).rotate([90, 0, 0]).translate([SX, -HW + 0.1, SZ]),
               Manifold.cylinder(0.1, 5.4, 5.4, 48).rotate([90, 0, 0]).translate([SX, -(SIN - 0.15) + 0.1, SZ]))
          ^ box(XR, 40, -40, 0, 0, 80))

# burun yuzu: ust far kutulari
ek.append(izgara_ek)
oyuk.append(izgara_oyuk)
sonra.append(izgara_dilim)
for s in (1, -1):
    y0, y1 = sorted((s * 16.2, s * 24.4))
    ek.append(on(y0, y1, 32.6, 37.4, 0.8))
    oyuk.append(box(XN + 0.2, XN + 3, y0 + 0.6, y1 - 0.6, 33.2, 36.8))
    for y in (18.4, 22.0):
        lamba = cylx(XN - 0.1, XN + 0.6, s * y, 35.0, 1.4, 32)
        sonra.append(lamba)
        krem.append(lamba ^ cylx(XN, XN + 1, s * y, 35.0, 1.0))
    for y in np.arange(y0 + 1.6, y1 - 1.0, 1.8):
        sonra.append(box(XN + 0.2, XN + 0.8, float(y), float(y) + 0.45, 32.9, 37.1))

# kaput ustu: kabartma seritler, kapak kulplari, on cubuklar
for s in (1, -1):
    for y in (6.0, 12.5):
        ek.append(xz([[108, 44.0], [118, 42.0], [118, 45.2], [108, 47.2]], s * y - 0.7, s * y + 0.7))
    ek.append(box(130.0, 133.0, s * 8.0, s * 9.2, 40.0, 43.2))
    cubuk = cylz(144.5, s * 22.5, 37.0, 50.0, 0.55, seg=16) + cylz(144.5, s * 22.5, 37.0, 41.0, 1.1, 0.55, 16)
    ek.append(cubuk)
    koyu.append(cubuk)


def ayna(x, s, yb, zb, yk, gy=3.6, gz=5.4):
    """Govdedeki (yb, zb) noktasindan 45 derece kolla cikan ayna; kafanin merkezi |y| = yk."""
    zk = zb + (yk - yb)
    kol = hull(box(x - 0.7, x + 0.7, s * (yb - 0.6), s * (yb + 0.4), zb - 0.8, zb + 0.6),
               box(x - 0.7, x + 0.7, s * (yk - 0.6), s * (yk + 0.6), zk - 0.8, zk + 0.6))
    kafa = hull(box(x - 0.8, x + 0.8, s * (yk - 0.6), s * (yk + 0.6), zk - 0.2, zk + 0.2),
                box(x - 0.8, x + 0.8, s * (yk - gy / 2), s * (yk + gy / 2), zk + gy / 2, zk + gy / 2 + gz))
    return kol + kafa


aynalar = [ayna(108.0, 1, 22.7, 42.5, 28.8, 3.4, 4.8), ayna(140.5, 1, HW - 0.8, 39.1, 29.6, 3.4, 3.4),
           ayna(112.5, -1, 22.7, 42.5, 28.6, 4.0, 4.2)]
aynalar.append(box(111.7, 113.3, -30.4, -26.8, 54.4, 60.4))          # sagdaki ikinci ayna ustte
ek += aynalar
koyu += aynalar

# arka yuz
kapi = rect(-12.0, 20.0, 12.0, 55.5)
oyuk.append(c_yz(cerceve(kapi, 0.5), XR - 1, XR + 0.45))
oyuk.append(c_yz(rect(-12.0, 43.6, 12.0, 44.0), XR - 1, XR + 0.35))
for y in (-7.0, 7.0):
    ek.append(arka(y - 0.8, y + 0.8, 49.0, 53.6, 0.8))
    for z in (49.6, 52.8):
        ek.append(civata_x(y, z, XR - 0.7, 0.5))
    for z in (34.5, 39.0, 46.5):
        ek.append(civata_x(y * 1.5, z))
ek.append(arka(8.6, 10.6, 37.0, 42.5, 0.9))
pan = c_yz(rect(14.0, 47.6, 23.0, 54.6), XR - 0.5, XR + 0.3)
ek.append(pan)
for z in np.arange(48.6, 54.0, 1.35):
    oyuk.append(c_yz(rect(14.7, z, 22.3, z + 0.55), XR - 1, XR + 0.3))


def capraz_kapak(y0, y1, z0, z1, h=1.2):
    k = arka(y0, y1, z0, z1, h)
    ym, zm = (y0 + y1) / 2, (z0 + z1) / 2
    for a in (45, 135, 225, 315):
        yrk = c_yz(rect(1.2, -0.55, 4.0, 0.55).rotate(a).translate([ym, zm]), XR - h - 0.5, XR - h + 0.6)
        k -= yrk
    return k


ek.append(capraz_kapak(-23.5, -13.8, 46.0, 55.4))
ek.append(capraz_kapak(14.5, 24.0, 33.8, 45.6, 1.6))
# stepne vinci: sag arka kosede dikme ve kol
vinc = hull(box(XR - 0.1, XR, -25.4, -22.6, 42.0, 43.0), cylz(XR - 1.0, -24.0, 44.4, 45.0, 1.3, seg=24))
vinc += cylz(XR - 1.0, -24.0, 44.6, 57.0, 1.3, seg=24) + box(XR - 1.0, XR + 0.2, -25.0, -23.0, 53.0, 56.0)
vinc += hull(box(XR - 1.8, XR - 0.2, -26.4, -23.0, 52.0, 53.2), box(XR - 1.8, XR - 0.2, -27.8, -23.0, 55.4, 57.0))
ek.append(vinc)
for y in (-8.0, -2.0, 4.0, 10.0):
    ek.append(civata_x(y, 56.0))

# tavan
T = 57.6


def tavan(x0, x1, y0, y1, z1):
    return box(x0, x1, y0, y1, T, z1)


klima = tavan(42.0, 60.0, -10.0, 10.0, 64.0)
for x in np.arange(44.0, 58.5, 2.0):
    klima -= box(x, x + 0.8, -11, -9.3, 60.6, 63.2) + box(x, x + 0.8, 9.3, 11, 60.6, 63.2) + box(x, x + 0.8, -8.5, 8.5, 63.4, 65)
ek.append(klima)
for y in (-8.5, 8.5):                                                        # arka kacis kapaklari
    k = CrossSection.square([13.0, 10.0], True).offset(-1.5, JT).offset(1.5, JoinType.Round, 2.0, 32)
    ek.append(k.extrude(60.2 - T).translate([22.0, y, T]))
    ek.append(box(14.8, 17.0, y - 3.0, y + 3.0, 58.0, 60.8))
    ek.append(box(24.0, 25.0, y - 2.0, y + 2.0, 59.8, 61.0))
ek.append(cylz(33.0, 0.0, T, 60.8, 3.6, seg=48) - cylz(33.0, 0.0, 60.2, 62, 2.6, seg=48) + cylz(33.0, 0.0, T, 60.8, 1.4))
# turet arkasindaki acik kapak kalkani
ek.append(xz([[72.0, 59.0], [84.0, 59.0], [82.8, 66.6], [73.5, 66.6]], -9.0, -7.6) +
          xz([[72.0, 59.0], [84.0, 59.0], [82.8, 66.6], [73.5, 66.6]], 6.6, 8.0) +
          xz([[72.0, 59.0], [75.4, 59.0], [74.6, 66.6], [73.0, 66.6]], -9.0, 8.0))
ek.append(cylz(KX, KY, 59.0, KZ, 7.8, seg=96))                               # turet tabani


def projektor(x, y):
    g = box(x - 1.4, x + 1.4, y - 2.0, y + 2.0, 57.6, 60.4)
    g += hull(box(x - 1.4, x + 1.4, y - 2.0, y + 2.0, 60.3, 60.4), box(x - 2.4, x + 2.6, y - 3.0, y + 3.0, 61.4, 64.6))
    for z in (62.0, 63.2):
        g -= box(x + 2.1, x + 4, y - 2.4, y + 2.4, z, z + 0.5)
    return g


ek.append(projektor(97.5, -17.0))
ek.append(projektor(10.0, 17.0))
for x, y in ((11.0, -18.0), (66.0, 17.5)):                                   # kisa antenler
    a = cylz(x, y, 57.6, 72.0, 0.55, seg=16) + cylz(x, y, 57.6, 61.4, 1.5, 0.9, 24)
    ek.append(a)
    koyu.append(a)
for x in (8.0, 68.0, 97.0):                                                  # kaldirma mapalari
    for s in (1, -1):
        ek.append(box(x, x + 3.0, s * 19.2, s * 20.4, 57.4, 61.6) - box(x + 0.8, x + 2.2, -30, 30, 60.0, 60.9))
for x in np.arange(10.0, 100.0, 5.6):
    for s in (1, -1):
        ek.append(cylz(float(x), s * 16.0, 57.6, 58.6 + 1.6 * min(1.0, (x - 8) / 54), 0.42, seg=12))

ust += union(ek)
ust -= union(oyuk)
ust += union(sonra)
ust = ust - box(-20, 170, -50, 50, 0, ZU)

# ------------------------------------------------------------ ALT SASE (ters basilir: tum egimler ustten asagi daralir)
def kesitli(x0, x1, yari, zalt, pah_y, pah_z):
    return c_yz(cs([(-yari, ZU), (-yari, zalt + pah_z), (-(yari - pah_y), zalt), (yari - pah_y, zalt), (yari, zalt + pah_z), (yari, ZU)]), x0, x1)


alt = kesitli(15.0, 139.0, TW, 12.0, 6.0, 5.0)                    # merkez tekne
alt += kesitli(46.0, 81.6, HW, 11.4, 6.0, 5.0)                    # dingiller arasi sandik
alt += kesitli(81.0, 108.0, HW, 14.4, 3.5, 3.0)                   # kapi alti
alt += kesitli(136.5, XN, HW, 20.0, 2.0, 2.0) ^ xy([[130, -HW], [145.6, -HW], [XN, -24.4], [XN, 24.4], [145.6, HW], [130, HW]], 0, 60)
alt += kesitli(136.5, XN - 1, 17.0, 15.0, 3.0, 3.0)               # tampon arkasi
# arka alt: V kesitli kapi alti ve yan kutular
alt += c_yz(cs([(-13.0, ZU), (13.0, ZU), (13.0, 30.0), (6.0, 23.0), (-6.0, 23.0), (-13.0, 30.0)]), XR, 16.0)
for s in (1, -1):
    alt += box(XR + 0.6, 17.0, s * 14.0, s * HW, 16.5, ZU)

aek, aoyuk, asonra, akoyu, akrem, akirmizi = [], [], [], [], [], []

# camurluklar
for xc in AKS:
    dis = cs([(xc - 18.0, 18.0), (xc - 14.0, ZU), (xc + 14.0, ZU), (xc + 18.0, 18.0)])
    ic = cs([(xc - 15.6, 16.0), (xc - 12.0, 27.4), (xc + 12.0, 27.4), (xc + 15.6, 16.0)])
    kemer = dis - ic
    for s in (1, -1):
        aek.append(c_xz(kemer, s * 23.0, s * 28.8))
        aek.append(box(xc - 13.5, xc + 13.5, s * (TW - 0.5), s * 28.8, 27.4, ZU))
        aek.append(civata_y(xc, 30.0, s, 28.8, 0.6))

# dingil tasiyicilari (bagimsiz suspansiyon blogu)
yuvalar = []
for xc in AKS:
    for s in (1, -1):
        mil = Manifold.cylinder(20.15 - TW + 1, 4.4, 4.4, 48).rotate([-90, 0, 0]).translate([xc, TW - 1, WZ])
        blok = hull(box(xc - 4.4, xc + 4.4, TW - 1, 20.15, 28.0, 29.5), mil)
        blok = blok if s > 0 else blok.mirror([0, 1, 0])
        aek.append(blok)
        akoyu.append(blok)
        for dx in (-5.6, 5.6):                                                  # yay ve amortisor
            yay = cylz(xc + dx, s * 16.6, 17.0, 29.0, 1.6, seg=24)
            for z in np.arange(18.0, 27.0, 1.6):
                yay -= cylz(xc + dx, s * 16.6, z, z + 0.5, 3, seg=24) - cylz(xc + dx, s * 16.6, z - 1, z + 1, 1.15, seg=24)
            aek.append(yay)
            akoyu.append(yay)
        yuvalar.append(teker_yuva(xc - s * PIN_DX, WZ, s, 20.15, 0.1))          # agizda 0.6 cidar kalsin

# tampon, vinc, ceki
tampon = hull(box(142.0, 148.3, -25.0, 25.0, 15.0, 19.6), box(142.0, 146.6, -27.4, 27.4, 15.0, 19.6))
tampon += hull(box(142.0, 146.8, -27.4, 27.4, 19.5, 19.6), box(142.0, 145.3, -25.0, 25.0, 20.9, 21.0))
aek.append(tampon)
for s in (1, -1):
    for y, z in ((24.4, 18.0), (24.4, 16.4)):
        aoyuk.append(cylx(147.0, 150, s * y, z, 0.55, 16))
    aoyuk.append(box(147.6, 150, s * 14.0, s * 17.0, 17.0, 18.0))
    halka = box(147.0, 149.4, s * 8.2 - 0.8, s * 8.2 + 0.8, 15.0, 19.0) - cylx(140, 160, s * 8.2, 17.0, 0.6, 16)
    aek.append(halka)
    kara = box(146.0, 148.4, s * 20.0, s * 27.45, 14.9, 19.7)
    akoyu.append(kara ^ box(140, 150, -30, 30, 15, 17.2))
vinc_kutu = box(143.0, 148.0, -5.0, 5.0, 10.6, 15.2)
aek.append(vinc_kutu)
akoyu.append(vinc_kutu ^ box(140, 150, -4.2, 4.2, 10.9, 14.8))
aoyuk.append(box(146.2, 150, -3.6, 3.6, 11.2, 14.4))
tambur = Manifold.cylinder(7.3, 1.63, 1.63, 48).rotate([-90, 0, 0]).translate([146.6, -3.65, 12.8])
for y in np.arange(-2.6, 2.4, 1.0):
    tambur -= (Manifold.cylinder(0.4, 2.0, 2.0, 48) - Manifold.cylinder(0.4, 1.2, 1.2, 48)).rotate([-90, 0, 0]).translate([146.6, float(y), 12.8])
asonra.append(tambur)
akoyu.append(tambur)


def kanca_yap():
    """Halka, sap ve J agiz (y, z); tampondan 45 derece cikar (parca ters basilir)."""
    halka = daire(0, 17.6, 1.2) - daire(0, 17.6, 0.5)
    agiz = (daire(0.5, 15.6, 1.35) - daire(0.5, 15.6, 0.6)) ^ rect(-3, 13, 3, 15.6)
    p = halka + rect(-0.85, 15.55, -0.1, 16.7) + agiz + rect(1.1, 15.55, 1.85, 16.4)
    x0, x1 = 148.2, 149.0                     # ust arkasi tampon yuzunu (z 19.6) asmaz
    return p.extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, -1, x1 - x0]])


kanca = kanca_yap()
halat = box(147.9, 148.45, -0.3, 0.3, 13.5, 15.0)                          # tamburdan kancaya
asonra += [kanca, halat]
akirmizi.append(kanca)
akoyu.append(halat)

# burun yuzu alt farlar ve izgara
aek.append(izgara_ek)
aoyuk.append(izgara_oyuk)
asonra.append(izgara_dilim - box(-20, 170, -50, 50, 31.4, 90))   # 31.5 citasindan 0.1 yaprak kaliyordu
for s in (1, -1):
    for ya, yb, z0, z1, yl in ((17.2, 23.2, 26.6, 31.1, 20.2), (18.2, 24.2, 21.2, 25.6, 21.2)):
        y0, y1 = sorted((s * ya, s * yb))
        aek.append(on(y0, y1, z0, z1, 0.8, -1))
        aoyuk.append(box(XN + 0.2, XN + 3, y0 + 0.6, y1 - 0.6, z0 + 0.6, z1 - 0.6))
        zm = (z0 + z1) / 2
        lamba = cylx(XN - 0.1, XN + 0.6, s * yl, zm, 1.35, 32)
        asonra.append(lamba)
        akrem.append(lamba ^ cylx(XN, XN + 1, s * yl, zm, 1.0))
        for y in (y0 + 1.5, y1 - 1.9):
            asonra.append(box(XN + 0.2, XN + 0.8, y, y + 0.45, z0 + 0.3, z1 - 0.3))
    akoyu.append(box(141.0, XN + 0.1, s * 24.3, s * 27.0, 19.6, 27.0) ^ c_yz(cs([(s * 24.3, 19), (s * 27, 19), (s * 27, 28), (s * 24.3, 25)][::s]), 100, 160))

# yan yuzler: sandik kapagi, basamaklar, ek yerleri
for s in (1, -1):
    kapak = rect(49.5, 14.6, 78.5, 29.0).offset(-1.6, JT).offset(1.6, JoinType.Round, 2.0, 24)
    aoyuk.append(yan(cerceve(kapak, 0.45), s, -0.4, 1))
    for x in (55.0, 62.0, 69.0, 74.0):
        aek.append(kab(x, x + 1.0, 14.6, 16.4, s, 0.45, yon=-1))
    for x, z in ((51.5, 22.0), (76.5, 22.0)):
        aek.append(kab(x - 1.2, x + 1.2, z, z + 0.8, s, 0.45, yon=-1))
    kapi = rect(81.4, 10.0, 100.8, 40.0)
    aoyuk.append(yan(cerceve(kapi, 0.5), s, -0.45, 1))
    for z in (22.6, 17.8):                                          # ust iki basamak
        aek.append(kab(82.6, 91.8, z, z + 0.8, s, 1.6, yon=-1))
    alt_bas = box(82.6, 91.8, s * (HW - 4.0), s * (HW + 1.6), 13.4, 14.6)       # en alt basamak
    alt_bas += box(83.0, 84.2, s * (HW - 3.6), s * (HW - 2.4), 13.4, 16.0) + box(90.2, 91.4, s * (HW - 3.6), s * (HW - 2.4), 13.4, 16.0)
    for x in (83.0, 90.2):                                          # basamak destegi 45 derece (ters baski)
        alt_bas += c_yz(cs([(s * (HW - 3.0), 14.5), (s * (HW + 1.6), 14.5), (s * (HW + 1.6), 14.6),
                            (s * (HW - 1.1), 17.3), (s * (HW - 3.0), 17.3)]), x, x + 1.2)
    aek.append(alt_bas)
    akoyu.append(alt_bas)
    for x in (83.0, 92.8, 99.0, 104.5):
        for z in (19.0, 29.4):
            aek.append(civata_y(x, z, s))
    aek.append(civata_y(95.0, 26.0, s, r=0.9))
    # arka kose kutusu ve siyah camurluk etegi
    aoyuk.append(yan(cerceve(rect(7.4, 19.0, 13.6, 29.4), 0.45), s, -0.4, 1))
    for z in (21.0, 26.0):
        aek.append(kab(12.6, 14.4, z, z + 0.8, s, 0.45, yon=-1))
    akoyu.append(box(XR, 17.2, s * 20.0, s * (HW + 0.1), 16.0, 22.5))

# arka yuz alt: kapi alti, stop lambalari, ceki donanimi
aoyuk.append(c_yz(cerceve(rect(-12.0, 25.0, 12.0, 60.0), 0.5), XR - 1, XR + 0.45))
for s in (1, -1):
    y0, y1 = sorted((s * 13.6, s * 24.6))
    kutu_ = box(XR - 1.0, XR + 1.0, y0, y1, 27.0, ZU)
    aek.append(kutu_)
    for k in range(5):
        y = y0 + 0.7 + k * 2.0
        l = box(XR - 1.4, XR - 0.9, y, y + 1.4, 28.2, 30.6)
        aek.append(l)
        akirmizi.append(l)
    beyaz_ = box(XR - 1.0, XR + 1.0, s * 15.0, s * 17.0, 24.8, 27.2)
    aek.append(beyaz_)
    akrem.append(beyaz_ ^ box(0, XR - 0.4, -30, 30, 25.2, 26.8))
    akoyu.append(box(XR - 0.5, XR + 1.6, s * 18.0, s * HW, 16.5, 23.0))
ceki = box(XR + 4.0, 16.0, -5.0, 5.0, 14.0, 24.0) - box(0, 20, -3.4, -2.2, 15.0, 19.0) - box(0, 20, 2.2, 3.4, 15.0, 19.0)
aek.append(ceki)
akoyu.append(ceki)
halka = cylx(XR + 2.0, XR + 4.2, 0, 18.0, 2.0, 32) - cylx(0, 20, 0, 18.0, 0.8, 16)
aek.append(halka)
akoyu.append(halka)
# alt yuz: sase kirisleri
for y in (-6.0, 6.0):
    for x in np.arange(24.0, 118.0, 12.0):
        aoyuk.append(box(x, x + 0.6, y - 2.5, y + 2.5, 11.0, 12.4))

alt += union(aek)
alt -= union(aoyuk)
alt += union(asonra)
alt = alt - box(-20, 170, -50, 50, ZU, 90)
alt -= union(yuvalar)

# ------------------------------------------------------------ gecmeler: alt - ust (tek D kama)
PIM_X = 70.0
D_GOV = d_sect(4.0, 2.4).rotate(-90)
pim = peg(D_GOV, 4.2, 0.6) + peg(D_GOV, 4.2, 0.6).mirror([0, 0, 1])
pim = pim.translate([PIM_X, 0, ZU])
alt -= socket(D_GOV, 4.6).mirror([0, 0, 1]).translate([PIM_X, 0, ZU])
ust -= socket(D_GOV, 4.6).translate([PIM_X, 0, ZU])
J += [Joint("alt-ust: D kama alt yarim", "pim", "alt_sase", pim ^ box(0, 160, -30, 30, 0, ZU), None, (0, 0, 1), 4.2),
      Joint("alt-ust: D kama ust yarim", "ust_govde", "pim", pim ^ box(0, 160, -30, 30, ZU, 90), None, (0, 0, 1), 4.2)]

# ------------------------------------------------------------ tekerler ve stepne
tekerler, teker_renk = {}, {}
for ad, xc, s in (("teker_sol_on", AKS[1], 1), ("teker_sol_arka", AKS[0], 1), ("teker_sag_on", AKS[1], -1), ("teker_sag_arka", AKS[0], -1)):
    tekerler[ad], teker_renk[ad], p = teker_koy(xc, WZ, s, WIN)
    J.append(Joint(f"{ad}: D pim", ad, "alt_sase", p, None, (0, s, 0), 4.5))
stepne, stepne_renk, sp = teker_koy(SX, SZ, -1, SIN)
ust -= teker_yuva(SX + PIN_DX, SZ, -1, SIN - 0.15)
J.append(Joint("stepne: D pim", "stepne", "ust_govde", sp, None, (0, -1, 0), 4.5))

# ------------------------------------------------------------ kule (uzaktan komutali silah istasyonu)
D_KULE = d_sect(2.4, 1.55).rotate(-90)
jk = dik_gecme("kule: D pim", "kule", "ust_govde", D_KULE, KX, KY - 0.65, KZ)     # yan cidar icin saga kacik
J.append(jk)
ust += jk.pin
Z = KZ
kule = cylz(KX, KY, Z, Z + 1.8, 7.2, seg=96) - (cylz(KX, KY, Z + 0.9, Z + 1.3, 9, seg=96) - cylz(KX, KY, Z, Z + 3, 6.7, seg=96))
kule += hull(box(KX - 4.5, KX + 4.5, KY - 4.6, KY + 3.0, Z + 1.7, Z + 1.8), box(KX - 4.0, KX + 4.0, KY - 4.0, KY + 2.6, Z + 5.0, Z + 5.2))
govde_k = xz([[KX - 4.0, Z + 5.0], [KX + 4.0, Z + 5.0], [KX + 6.0, Z + 7.0], [KX + 6.0, Z + 12.6], [KX - 4.0, Z + 12.6]], KY - 4.6, KY + 3.4)
kule += govde_k
# arkaya tasan optik siperligi, alti 45 derece
kule += xz([[KX - 4.0, Z + 6.0], [KX - 9.4, Z + 11.4], [KX - 9.4, Z + 13.4], [KX + 2.0, Z + 13.4], [KX + 2.0, Z + 12.0]], KY - 4.2, KY + 2.6)
# sol yandaki kalkan / muhimmat sandigi, alti 45 derece
kule += hull(box(KX - 3.6, KX + 3.0, KY + 2.0, KY + 2.1, Z + 1.8, Z + 14.4), box(KX - 3.6, KX + 3.0, KY + 2.0, KY + 12.6, Z + 13.8, Z + 14.4))
kule -= box(KX - 3.0, KX + 2.4, KY + 8.6, KY + 11.8, Z + 13.9, Z + 16)
kule -= box(KX + 5.2, KX + 8, KY - 3.4, KY + 1.0, Z + 6.6, Z + 9.25)           # optik yuvasi
optik = box(KX + 4.6, KX + 5.2, KY - 3.4, KY + 1.0, Z + 6.6, Z + 9.25) + cylx(KX + 5.0, KX + 5.7, KY - 2.2, Z + 8.0, 0.9, 24)
kule += optik
NY, NZ = KY + 1.9, Z + 10.9
# namlu yatagi: yuva cevresinde 0.8 cidar, alti 45 derece
NB = 2.05
kule += hull(box(KX + 5.9, KX + 6.0, NY - NB, NY + NB, NZ - NB - 1.6, NZ + NB), box(KX + 6.0, KX + 7.6, NY - NB, NY + NB, NZ - NB, NZ + NB))
kule += hull(box(KX + 3.2, KX + 6.0, KY + 3.3, KY + 3.4, NZ - NB - 0.35, Z + 12.6), box(KX + 3.2, KX + 6.0, KY + 3.3, NY + NB, NZ - NB, Z + 12.6))
for y, z in ((KY - 4.7, Z + 7.0), (KY - 4.7, Z + 10.6)):
    for x in (KX - 2.0, KX + 2.5):
        kule += civata_y(x, z, -1, -y, 0.45)
NX = KX + 7.6
kule -= jk.yuva
# pim dik yamuk (alt 2.0, ust 0.4, boy 1.4): donuk halde yuvaya girmez
PIM = CrossSection([[[-1.1, -0.7], [0.9, -0.7], [-0.7, 0.7], [-1.1, 0.7]]])


def pim_prizma(kesit, x0, x1):
    return kesit.translate([NY, NZ]).extrude(x1 - x0).transform([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]])


YUVA = PIM.offset(CL, JoinType.Miter, 4.0)
kule -= pim_prizma(YUVA, NX - 4.0, NX + 0.1)
kule -= hull(pim_prizma(YUVA, NX - 0.2, NX - 0.19), pim_prizma(YUVA.offset(0.2, JoinType.Round), NX, NX + 0.1))
# namlu: kare kesit, yatik basilir
namlu = pim_prizma(PIM, NX - 3.8, NX + 0.01) + box(NX, NX + 11.6, NY - 0.7, NY + 0.7, NZ - 0.7, NZ + 0.7) + box(NX + 8.8, NX + 11.6, NY - 0.7, NY + 0.95, NZ - 0.7, NZ + 0.7)
J.append(Joint("namlu: yamuk pim", "namlu", "kule", namlu ^ box(0, NX, -30, 30, 0, 90), None, (1, 0, 0), 3.8))


# ------------------------------------------------------------ boya (yalniz renk; baski geometrisini degistirmez)
def px(pts):
    """BMC yan gorseli pikselinden model XZ (sol yan: burun solda)."""
    return [((892 - u * 0.776) * 0.1777, (589 - (v - 19) * 0.776) * 0.1777) for u, v in pts]


def yumusat(pts, n=6):
    """kose noktalarindan gecen kapali yumusak egri (leke kenarlari yuvarlak)."""
    out = []
    for i in range(len(pts)):
        p0, p1, p2, p3 = [np.array(pts[(i + k - 1) % len(pts)], float) for k in range(4)]
        for t in np.arange(n) / n:
            q = 0.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)
            out.append((float(q[0]), float(q[1])))
    return out


def yama(pts, s):
    return xz(px(yumusat(pts)), s * 14, s * 40)


YESIL_SOL = [[(413, 343), (517, 343), (535, 375), (543, 407), (544, 459), (535, 505), (536, 531), (545, 551), (550, 573), (550, 667), (511, 669), (496, 635), (480, 607), (457, 573), (448, 547), (454, 526), (465, 505), (472, 474), (467, 438), (449, 414), (423, 394), (402, 375)],
             [(626, 339), (662, 339), (686, 352), (709, 370), (725, 396), (730, 427), (735, 459), (746, 479), (774, 490), (794, 479), (800, 469), (810, 459), (828, 448), (839, 433), (841, 401), (852, 381), (867, 370), (888, 359), (936, 359), (930, 381), (919, 401), (909, 427), (904, 453), (899, 474), (883, 485), (852, 492), (831, 505), (826, 526), (820, 552), (807, 578), (794, 599), (781, 625), (779, 646), (787, 667), (797, 677), (800, 692), (713, 693), (712, 677), (703, 656), (705, 625), (720, 594), (727, 563), (704, 552), (691, 526), (678, 505), (670, 479), (670, 448), (662, 422), (649, 396), (636, 370)],
             [(1057, 370), (1112, 370), (1114, 456), (1080, 456), (1060, 443), (1049, 427), (1054, 407), (1065, 396), (1062, 381)],
             [(135, 494), (143, 487), (163, 484), (188, 480), (186, 495), (176, 510), (163, 519), (150, 517), (137, 508)]]
KOYU_SOL = [[(236, 468), (270, 460), (321, 448), (325, 474), (317, 495), (304, 503), (288, 498), (278, 480), (265, 473), (252, 481), (241, 477)],
             [(104, 577), (124, 576), (135, 589), (137, 610), (148, 620), (137, 641), (135, 654), (98, 654), (97, 631), (109, 625)],
             [(1054, 586), (1073, 576), (1096, 578), (1096, 656), (1023, 659), (1018, 625), (1039, 617), (1052, 602)]]
YESIL_SAG = [[(315, 370), (390, 368), (385, 440), (445, 500), (500, 470), (540, 360), (640, 350), (590, 400), (560, 470), (480, 560), (490, 700), (440, 700), (430, 620), (470, 560), (460, 540), (390, 520), (340, 470)],
             [(700, 360), (800, 360), (790, 450), (750, 500), (760, 620), (730, 700), (660, 700), (690, 610), (680, 540), (700, 470)],
             [(820, 300), (880, 300), (870, 380), (830, 390)], [(1045, 500), (1095, 490), (1100, 530), (1060, 540)]]


def sag(pts):
    """Sag gorselde burun sagda: piksel x'i sol gorsel eksenine cevir."""
    return [(1232 - u, v) for u, v in pts]


yesil = union([yama(p, 1) for p in YESIL_SOL] + [yama(sag(p), -1) for p in YESIL_SAG])
karakam = union([yama(p, 1) for p in KOYU_SOL] + [yama(p, -1) for p in KOYU_SOL])


def leke(pts):
    return xy(yumusat(pts), 56.4, 80)


tavan_bolge = box(-5, XS - 4, -21.6, 21.6, 56.4, 80)
yesil = (yesil - tavan_bolge) + leke([(4, -23), (30, -23), (26, -6), (34, 6), (20, 23), (4, 23)]) + \
    leke([(58, -23), (80, -23), (72, -8), (88, 4), (84, 23), (66, 23), (70, 6), (60, -6)])
yesil += xz([[101, 46], [150, 30], [150, 60], [101, 60]], -5.0, 1.5) + c_yz(cs([(-6, 20), (1, 20), (3, 30), (-2, 40), (-7, 40), (-4, 30)]), 140, 152)
yesil += c_yz(cs([(-10, 34), (4, 34), (9, 44), (2, 56), (-11, 56), (-7, 45)]), -5, XR + 1.5)


def boya(m, ozel=()):
    """m'yi renk katmanlarina boler. ozel: [(renk, hacim)] once ayrilir."""
    out, kalan = {}, m
    for renk, hacim in ozel:
        p = kalan ^ hacim
        out[renk] = out.get(renk, Manifold()) + p
        kalan -= p
    out["kamkoyu"] = kalan ^ karakam
    kalan -= karakam
    out["kamyesil"] = kalan ^ yesil
    out["kum"] = kalan - yesil
    return out


ust_renk = boya(ust, [("cam", union(cam)), ("cam", optik), ("krem", union(krem)), ("kirmizi", union(kirmizi)), ("koyu", union(koyu) + izgara_koyu)])
alt_renk = boya(alt, [("krem", union(akrem)), ("kirmizi", union(akirmizi)), ("koyu", union(akoyu) + izgara_koyu)])

# ------------------------------------------------------------ parcalar
PARCALAR = {
    "alt_sase": (alt, alt_renk),
    "ust_govde": (ust, ust_renk),
    **{a: (tekerler[a], teker_renk[a]) for a in tekerler},
    "stepne": (stepne, stepne_renk),
    "kule": (kule, {"kum": kule - optik, "cam": kule ^ optik}),
    "namlu": (namlu, {"koyu": namlu}),
    "pim": (pim, {"koyu": pim}),
}
# D kamanin duz yuzu tablaya: +X yonu asagi
PIM_YAT = [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]
TEKER_BASKI = tekerler["teker_sol_on"]
STL = {"1_alt_sase": (alt, [[1, 0, 0], [0, -1, 0], [0, 0, -1]]),
       "2_ust_govde": (ust, DIK),
       "3_teker_5adet": (TEKER_BASKI, YATIK(1)),
       "4_kule": (kule, DIK),
       "5_namlu": (namlu, DIK),
       "6_kama": (pim, PIM_YAT)}

# ------------------------------------------------------------ stand
CUKUR, KAL = 1.0, 5.0
levha, kabart = stand_levha(-11.0, 157.0, -41.0, 34.0, CUKUR, KAL, "KİRPİ II")
for x in AKS:
    for s in (1, -1):
        yuva = Manifold.cylinder(GEN + 0.6, WR + 0.25, WR + 0.25, 96).rotate([-90, 0, 0]).translate([x, WIN - 0.3, WZ])
        levha -= yuva if s > 0 else yuva.mirror([0, 1, 0])
STL["7_stand"] = (levha + kabart, DIK)


M = {"ad": "kirpi_2", "parcalar": PARCALAR, "stl": STL, "stand_renk": {"stand": levha, "beyaz": kabart}, "stand_alt": CUKUR - KAL - 0.02,
     "merkez": [74, 0, 35],
     "explode": {"alt_sase": [0, 0, 0], "ust_govde": [0, 0, 42], "pim": [0, 0, 20], "kule": [0, 0, 68], "namlu": [18, 0, 68],
                 "teker_sol_on": [0, 26, 0], "teker_sol_arka": [0, 26, 0], "teker_sag_on": [0, -26, 0], "teker_sag_arka": [0, -26, 0],
                 "stepne": [0, -30, 42]},
     "shots": [["render_34.png", [395, 290, 190], [74, 0, 33], 80, 0, [1600, 1100], 1, 0],
               ["render_yan.png", [74, 700, 38], [74, 0, 38], 0, 176, [1800, 1000], 0, 0],
               ["render_yan_sag.png", [74, -700, 38], [74, 0, 38], 0, 176, [1800, 1000], 0, 0],
               ["render_on.png", [700, 0, 40], [74, 0, 39], 0, 100, [1300, 1200], 0, 0],
               ["render_arka.png", [-560, 0, 40], [74, 0, 39], 0, 100, [1300, 1200], 0, 0],
               ["render_arka_34.png", [-250, -270, 190], [70, 0, 33], 80, 0, [1600, 1100], 1, 0],
               ["render_ust.png", [74, 0, 700], [74, 0, 0], 0, 176, [1800, 900], 0, 0],
               ["render_stand.png", [380, -330, 230], [74, -4, 28], 72, 0, [1600, 1100], 1, 1],
               ["render_detay_on.png", [280, 150, 110], [122, 4, 40], 95, 0, [1600, 1100], 1, 0],
               ["render_detay_yan.png", [120, 230, 95], [80, 10, 40], 90, 0, [1600, 1100], 1, 0]],
     "parcalar_cam": [[420, -420, 350], [74, 0, 55], 66],
     "kesitler": [(["alt_sase", "ust_govde", "pim", "kule"], box(-20, 170, KY, 60, -5, 90), 0, [0, 0, 0]),
                  (["alt_sase", "teker_sol_on", "teker_sag_on"], box(AKS[1] - 0.01, AKS[1] + 0.01, -40, 40, -5, ZU), 90, [225, 0, 0]),
                  (["ust_govde", "stepne"], box(SX - 0.01, SX + 0.01, -40, 0, 24, 60), 90, [252, 0, 0]),
                  (["kule", "namlu"], box(NX - 14, NX + 14, NY - 0.01, NY + 0.01, KZ, 80), 0, [190, 0, 0])],
     "montaj_cam": [[140, -700, 35], [140, 0, 35], 300]}

if __name__ == "__main__":
    yaz(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(__file__)), M)
