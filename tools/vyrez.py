#!/usr/bin/env python3
"""Výřez zápisu ze staženého snímku stránky (z jakéhokoli portálu).

Použití:
  vyrez.py <snimek.jpg> <klic> [x0,y0,x1,y1] [--kontrast]
      x0..y1 = oblast zápisu jako zlomky šířky a výšky stránky (0..1); bez nich se bere celá stránka.
      Uloží zdroje/<klic>.jpg (plné rozlišení) a vyrezy/<klic>.jpg (zmenšeno na max. 1800 px pro web).
      --kontrast = vybledlý zápis: šedá škála, papír vybělit a písmo ztmavit (obojí ve zdroje/ i vyrezy/).

Výřez dělejte velkoryse: celý zápis včetně hlavičky sloupců, okrajových poznámek a podpisů.
Potřebuje ImageMagick (příkaz `magick`).
"""
import glob, os, shutil, subprocess, sys
for _s in (sys.stdout, sys.stderr):   # UTF-8 výstup i na Windows bez -X utf8 (cp1250 neumí třeba „→“)
    if hasattr(_s, "reconfigure"):
        _s.reconfigure(encoding="utf-8", errors="replace")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Vybledlé snímky: nejsvětlejších 35 % pixelů (papír) do bílé, nejtmavší 2 % do černé. Řídí se rozložením jasu,
# takže funguje i vedle tmavých předtištěných linek (pevné -level by tam písmo skoro nezměnilo).
KONTRAST = ["-colorspace", "Gray", "-contrast-stretch", "2%x35%"]


def magick():
    """Cesta k ImageMagicku; když chybí, skončí hned (před stahováním) srozumitelnou hláškou."""
    m = (shutil.which("magick") or next(iter(sorted(glob.glob(r"C:\Program Files\ImageMagick*\magick.exe"))), None)
         or (os.name != "nt" and shutil.which("convert")))   # ImageMagick 6 bez magick; na Windows je convert.exe jiný program
    if not m:
        sys.exit("Chybí ImageMagick (příkaz magick). Nainstaluj ho (macOS: brew install imagemagick, "
                 "Windows: winget install ImageMagick.ImageMagick a restart Claude Code) a spusť nástroj znovu.")
    return m


def _vyrez_pil(I, src, full, small, box, kontrast):
    """Záloha bez ImageMagicku: stejný výřez přes Pillow (knihovnu najde cache.pil())."""
    from PIL import ImageOps
    im = ImageOps.exif_transpose(I.open(src)).convert("RGB")
    if box:
        x0, y0, x1, y1 = box
        w, h = im.size
        im = im.crop((round(x0 * w), round(y0 * h), round(x1 * w), round(y1 * h)))
    if kontrast:
        g = ImageOps.grayscale(im)
        hist = g.histogram(); n = sum(hist)
        lo = hi = 0; acc = 0
        for i, c in enumerate(hist):
            acc += c
            if acc >= 0.02 * n: lo = i; break
        acc = 0
        for i in range(255, -1, -1):
            acc += hist[i]
            if acc >= 0.35 * n: hi = i; break
        g = g.point(lambda v: 0 if v <= lo else 255 if v >= hi else round((v - lo) * 255 / max(1, hi - lo)))
        im = g.convert("RGB")
    im.save(full, quality=90)
    im.thumbnail((1800, 1800))
    im.save(small, quality=85)


def main():
    kontrast = "--kontrast" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--kontrast"]
    if len(args) < 2:
        sys.exit(__doc__)
    src, key = args[0], args[1]
    full = os.path.join(ROOT, "zdroje", key + ".jpg")
    small = os.path.join(ROOT, "vyrezy", key + ".jpg")
    if os.path.abspath(src) in (os.path.abspath(full), os.path.abspath(small)):   # jinak by se vstup přepsal výřezem
        sys.exit(f"Vstup {src} je zároveň výstup výřezu – nástroj by ho přepsal a další oprava by ořezávala už "
                 "oříznutý obrázek. Výřez dělej ze snímku celé stránky (pracovni/…, nebo cache.py najdi <adresa>); "
                 "když máš jen tento soubor, zkopíruj ho nejdřív do pracovni/ a výřez udělej z kopie.")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    os.makedirs(os.path.dirname(small), exist_ok=True)
    box = None
    if len(args) > 2:
        box = tuple(float(v) for v in args[2].split(","))
        if not (0 <= box[0] < box[2] <= 1 and 0 <= box[1] < box[3] <= 1):
            sys.exit(f"Oblast {args[2]} musí být zlomky 0..1 (x0 < x1, y0 < y1), ne pixely – "
                     "např. 0.1,0.25,0.9,0.6 = od 10 % do 90 % šířky a od 25 % do 60 % výšky.")
    if not (shutil.which("magick") or glob.glob(r"C:\Program Files\ImageMagick*\magick.exe") or (os.name != "nt" and shutil.which("convert"))):
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import cache
        I = cache.pil()
        if not I:
            magick()   # ani Pillow – skončí srozumitelnou hláškou
        _vyrez_pil(I, src, full, small, box, kontrast)
        print("uloženo (Pillow):", full, "a", small)
        return
    MAGICK = magick()
    cmd = [MAGICK, src, "-auto-orient"]   # fotky z mobilu: otočit podle EXIF (EXIF i s GPS pak smaže +profile, barevný profil ICC zůstane)
    if len(args) > 2:
        x0, y0, x1, y1 = (float(v) for v in args[2].split(","))
        if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):   # pixely by ImageMagick jen varoval a uložil celou stránku
            sys.exit(f"Oblast {args[2]} musí být zlomky 0..1 (x0 < x1, y0 < y1), ne pixely – "
                     "např. 0.1,0.25,0.9,0.6 = od 10 % do 90 % šířky a od 25 % do 60 % výšky.")
        w, h = (int(v) for v in subprocess.run([MAGICK, src + "[0]", "-auto-orient", "-format", "%w %h", "info:"],
                                                capture_output=True, text=True, check=True).stdout.split())
        cmd += ["-crop", f"{round((x1 - x0) * w)}x{round((y1 - y0) * h)}+{round(x0 * w)}+{round(y0 * h)}", "+repage"]
    if kontrast:
        cmd += KONTRAST
    subprocess.run(cmd + ["+profile", "!icc,*", "+set", "comment", "-quality", "90", full], check=True)
    subprocess.run([MAGICK, full, "-resize", "1800x1800>", "-quality", "85", small], check=True)
    print("uloženo:", full, "a", small, "(zvýšený kontrast – poznamenej to v přepisu)" if kontrast else "")


if __name__ == "__main__":
    main()
