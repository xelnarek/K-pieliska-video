#!/usr/bin/env python3
"""Build a polished KapiKluska product film with Polish TTS and FFmpeg."""
from pathlib import Path
import math, os, subprocess, textwrap

from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
ROOT = Path(__file__).resolve().parent
WORK = ROOT / "build"
OUT = ROOT / "dist"
WORK.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

SCENES = [
    ("Logistyka nie wybacza chaosu",
     "Każdego dnia magazyny przetwarzają setki, tysiące, a nawet dziesiątki tysięcy przesyłek. Każda pomyłka, opóźnienie lub nieprawidłowo przypisany numer oznacza dodatkową pracę i koszty.",
     "MNIEJ RĘCZNEJ PRACY  •  WIĘKSZA KONTROLA"),
    ("Jeden system. Wiele kanałów danych.",
     "KapiKluska powstała po to, aby uporządkować ten proces w jednym środowisku. To rozbudowany system mobilny współpracujący z panelem administracyjnym WWW i serwerem HTTPS.",
     "APLIKACJA MOBILNA  +  PANEL WWW  +  HTTPS"),
    ("Dane trafiają do systemu różnymi drogami",
     "Łączy skanowanie kodów kreskowych, rozpoznawanie tekstu ze zdjęć, analizę plików CSV oraz automatyczne pobieranie danych z poczty elektronicznej.",
     "SKANER  •  OCR  •  CSV  •  POCZTA"),
    ("Walidacja i kontrola jakości",
     "System rozpoznaje numery przesyłek, analizuje ich strukturę, sprawdza poprawność danych i wykrywa duplikaty.",
     "ROZPOZNAWANIE  →  WALIDACJA  →  DEDUPLIKACJA"),
    ("Operator zachowuje kontrolę",
     "Operator może przypisywać przesyłki do sektorów, zmieniać statusy i kontrolować historię operacji. Dane mogą trafiać do systemu pojedynczo lub w dużych partiach.",
     "SEKTORY  •  STATUSY  •  HISTORIA OPERACJI"),
    ("Tracking i wymiana danych",
     "KapiKluska obsługuje również tracking przesyłek, raportowanie oraz eksport i import danych.",
     "TRACKING  •  RAPORTY  •  IMPORT / EKSPORT"),
    ("Ciągłość pracy",
     "Dzięki połączeniu pracy lokalnej i komunikacji online system może wspierać ciągłość operacji także przy problemach z dostępem do sieci.",
     "TRYB LOKALNY  +  KOMUNIKACJA ONLINE"),
    ("Centralny obraz operacji",
     "Panel administracyjny zapewnia centralny podgląd danych, statystyk i operacji. Wielu użytkowników może pracować w jednym środowisku, z możliwością synchronizacji danych.",
     "PANEL ADMINISTRACYJNY  •  WIELOUŻYTKOWNIKOWOŚĆ"),
    ("Mniej narzędzi. Spójniejszy proces.",
     "Największą wartością jest integracja wielu czynności, które w tradycyjnym procesie mogą wymagać osobnych narzędzi i ręcznej pracy.",
     "JEDEN PRZEPŁYW INFORMACJI"),
    ("Większa kontrola nad przesyłkami",
     "KapiKluska może ograniczać przepisywanie danych, ułatwiać kontrolę przesyłek i usprawniać przepływ informacji.",
     "UPORZĄDKOWANE DANE  •  CZYTELNY PROCES"),
    ("KapiKluska",
     "KapiKluska. Jeden system. Wiele kanałów danych. Większa kontrola nad procesem logistycznym. Nie kolejny zwykły skaner. Narzędzie do zarządzania operacjami przesyłkowymi.",
     "JEDEN SYSTEM. WIELE KANAŁÓW DANYCH.")
]

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)

def font(size, bold=False):
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def make_slide(index, title, kicker):
    im = Image.new("RGB", (W, H), (8, 15, 29))
    px = im.load()
    # Subtle navy-to-blue gradient
    for y in range(H):
        t = y / H
        c = (int(8+3*t), int(15+14*t), int(29+24*t))
        for x in range(W):
            px[x, y] = c
    d = ImageDraw.Draw(im, "RGBA")
    # Technical grid
    for x in range(0, W, 80):
        d.line((x, 0, x, H), fill=(55, 103, 140, 22), width=1)
    for y in range(0, H, 80):
        d.line((0, y, W, y), fill=(55, 103, 140, 22), width=1)
    # Accent glow
    glow = Image.new("RGBA", (W, H), (0,0,0,0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((1180, 110, 2020, 950), fill=(0, 180, 220, 48))
    glow = glow.filter(ImageFilter.GaussianBlur(100))
    im = Image.alpha_composite(im.convert("RGBA"), glow)
    d = ImageDraw.Draw(im, "RGBA")
    # Left rail and top brand
    d.rounded_rectangle((100, 92, 112, 988), radius=6, fill=(26, 205, 224, 230))
    d.text((150, 100), "KAPIKLUSKA", font=font(30, True), fill=(230, 245, 250, 255))
    d.text((150, 150), "SYSTEM OPERACJI PRZESYŁKOWYCH", font=font(17), fill=(116, 161, 185, 255))
    d.rounded_rectangle((150, 270, 460, 322), radius=20, fill=(14, 45, 65, 230), outline=(30, 180, 210, 170), width=2)
    d.text((176, 283), f"PREZENTACJA  /  {index:02d}", font=font(18, True), fill=(74, 221, 232, 255))
    # Main headline
    words = title.split()
    lines, line = [], ""
    ftitle = font(70, True)
    for word in words:
        test = (line + " " + word).strip()
        if d.textbbox((0,0), test, font=ftitle)[2] > 1370 and line:
            lines.append(line); line = word
        else:
            line = test
    if line: lines.append(line)
    y = 390
    for ln in lines[:3]:
        d.text((150, y), ln, font=ftitle, fill=(246, 250, 252, 255), stroke_width=1, stroke_fill=(246,250,252,80))
        y += 92
    # right-side abstract process panel
    d.rounded_rectangle((1370, 330, 1770, 790), radius=34, fill=(10, 28, 46, 190), outline=(67, 167, 193, 110), width=2)
    labels = ["DANE", "KONTROLA", "OPERACJE"]
    for j, lab in enumerate(labels):
        yy = 405 + j*120
        d.rounded_rectangle((1420, yy, 1720, yy+76), radius=18, fill=(15, 57+j*9, 76+j*8, 230), outline=(35, 185, 205, 130), width=2)
        d.ellipse((1440, yy+25, 1466, yy+51), fill=(36, 219, 211, 255))
        d.text((1490, yy+22), lab, font=font(22, True), fill=(225, 243, 247, 255))
        if j < 2:
            d.line((1570, yy+78, 1570, yy+115), fill=(44, 199, 215, 210), width=4)
            d.polygon([(1560,yy+108),(1580,yy+108),(1570,yy+120)], fill=(44,199,215,220))
    # Bottom descriptor
    d.rounded_rectangle((150, 830, 1770, 910), radius=20, fill=(8, 27, 43, 220), outline=(33, 117, 148, 120), width=1)
    d.text((185, 855), kicker, font=font(23, True), fill=(91, 220, 226, 255))
    d.text((150, 965), "KAPIKLUSKA  •  LOGISTYKA POD KONTROLĄ", font=font(17, True), fill=(111, 145, 165, 255))
    d.text((1715, 962), f"{index:02d}", font=font(22, True), fill=(130, 178, 193, 255))
    path = WORK / f"slide_{index:02d}.png"
    im.convert("RGB").save(path, quality=95)
    return path

def main():
    if not shutil_which("ffmpeg") or not shutil_which("espeak-ng"):
        raise SystemExit("Brakuje ffmpeg lub espeak-ng w środowisku.")
    voice = "pl"
    segments, durations = [], []
    for i, (title, narration, kicker) in enumerate(SCENES, 1):
        slide = make_slide(i, title, kicker)
        wav = WORK / f"voice_{i:02d}.wav"
        # Polish language voice; moderate pace for a business presentation.
        run(["espeak-ng", "-v", voice, "-s", "142", "-p", "38", "-a", "170", "-w", str(wav), narration])
        probe = subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(wav)
        ], text=True).strip()
        duration = float(probe) + 0.65
        durations.append(duration)
        segment = WORK / f"segment_{i:02d}.mp4"
        # Gentle slow zoom creates motion without distracting from the message.
        vf = ("scale=2048:1152,zoompan=z='min(zoom+0.00018,1.035)':"
              "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1920x1080:fps=30,"
              "format=yuv420p")
        run(["ffmpeg", "-y", "-loop", "1", "-i", str(slide), "-i", str(wav),
             "-t", f"{duration:.3f}", "-vf", vf, "-r", "30",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
             "-c:a", "aac", "-b:a", "160k", "-shortest", str(segment)])
        segments.append(segment)

    concat = WORK / "concat.txt"
    concat.write_text("".join(f"file '{p.as_posix()}'\n" for p in segments), encoding="utf-8")
    final_mp4 = OUT / "KapiKluska_Prezentacja.mp4"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat),
         "-c", "copy", "-movflags", "+faststart", str(final_mp4)])

    # SRT subtitles aligned to each spoken scene, with conservative word-based timing.
    srt, cursor = [], 0.0
    for i, (_, narration, _) in enumerate(SCENES, 1):
        words = narration.split()
        scene_duration = durations[i-1]
        # Split into readable chunks of about 8–11 words.
        chunks, buf = [], []
        for word in words:
            buf.append(word)
            if len(buf) >= 9:
                chunks.append(" ".join(buf)); buf = []
        if buf: chunks.append(" ".join(buf))
        total_words = max(1, len(words))
        for chunk in chunks:
            chunk_words = len(chunk.split())
            span = scene_duration * chunk_words / total_words
            start, end = cursor, cursor + span
            srt.append(f"{len(srt)+1}\n{stamp(start)} --> {stamp(end)}\n{chunk}\n")
            cursor = end
        cursor += 0.65
    (OUT / "KapiKluska_Napisy_PL.srt").write_text("\n".join(srt), encoding="utf-8")
    print(f"Rendered: {final_mp4} ({final_mp4.stat().st_size} bytes)")
    print(f"Duration: {sum(durations):.1f}s")

def shutil_which(name):
    from shutil import which
    return which(name)

def stamp(seconds):
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

if __name__ == "__main__":
    main()
