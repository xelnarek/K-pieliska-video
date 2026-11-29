#!/usr/bin/env python3
"""KapiKluska product film: Polish Piper TTS, bespoke logistics visuals, synced captions."""
from pathlib import Path
import subprocess, textwrap, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W,H=1920,1080\nTOTAL_CHAPTERS=14
ROOT=Path(__file__).resolve().parent
WORK,OUT=ROOT/"build",ROOT/"dist"
MODEL=ROOT/"models/pl_PL-bass-high.onnx"
CONFIG=ROOT/"models/pl_PL-bass-high.onnx.json"
WORK.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
SCENES=[
("Problem","Każda przesyłka ma swoją drogę. I każdy błąd na tej drodze kosztuje czas.\nRęczne przepisywanie numerów, szukanie informacji i poprawianie pomyłek spowalniają pracę magazynu.","Mniej chaosu. Więcej kontroli.","warehouse"),
("Jedno środowisko pracy","KapiKluska porządkuje obsługę przesyłek w jednym środowisku.\nŁączy aplikację mobilną z panelem administracyjnym dostępnym przez przeglądarkę.","Aplikacja mobilna + panel administracyjny","platform"),
("Dane z wielu źródeł","Dane można wprowadzać skanerem kodów kreskowych, ze zdjęć, z plików z danymi tabelarycznymi oraz z poczty elektronicznej.\nZamiast przepisywać informacje ręcznie, operator może zebrać je w jednym miejscu.","Skanowanie • zdjęcia • import • poczta","inputs"),
("Kontrola danych","System odczytuje numery przesyłek i sprawdza ich poprawność.\nWykrywa również powtarzające się wpisy, aby ograniczyć ryzyko duplikatów i niepotrzebnych korekt.","Odczyt → sprawdzenie → wykrywanie duplikatów","validation"),
("Praca operatora","Operator przypisuje przesyłki do sektorów, aktualizuje ich statusy i może wrócić do historii operacji.\nObsługa obejmuje zarówno pojedyncze wpisy, jak i większe partie danych.","Sektory • statusy • historia","sectors"),
("Śledzenie i raporty","KapiKluska udostępnia funkcje śledzenia przesyłek oraz wymiany danych.\nInformacje można importować, eksportować i wykorzystywać w raportowaniu.","Statusy • import • eksport • raporty","charts"),
("Praca lokalna i online","Połączenie pracy lokalnej z komunikacją przez internet pomaga utrzymać porządek w danych.\nZakres dostępności poszczególnych funkcji zależy od połączenia i konfiguracji systemu.","Dane lokalne + synchronizacja","sync"),
("Widok administracyjny","Panel administracyjny daje centralny podgląd danych i operacji.\nWspólne środowisko może obsługiwać pracę wielu użytkowników, z synchronizacją informacji.","Jeden widok operacji","dashboard"),
("Spójny przepływ","Najważniejsza jest integracja czynności, które często są rozdzielone między różne narzędzia.\nMniej przełączania się między źródłami oznacza prostszy przepływ informacji.","Od przyjęcia danych do kontroli operacji","flow"),
("Wartość operacyjna","KapiKluska ma pomagać ograniczać ręczne przepisywanie, szybciej wychwytywać niezgodności i porządkować obsługę przesyłek.\nTo narzędzie wspierające codzienną pracę zespołu magazynowego.","Czytelniejsze dane. Sprawniejszy proces.","value"),
("Automatyzacja kontroli","Weryfikacja danych i wykrywanie powtórzeń pomagają ograniczać niepotrzebne kroki operatora.","Kontrola jakości danych w jednym przepływie","validation"),\n("Przejrzystość procesu","Zestawienie statusów, sektorów i historii operacji ułatwia obserwację przebiegu pracy.","Widoczność procesu zamiast rozproszonych informacji","dashboard"),\n("Pilotaż i pomiar","Wartość wdrożenia należy mierzyć w pilotażu: czas obsługi, odsetek korekt, liczbę duplikatów i kompletność danych.","Mierzymy. Weryfikujemy. Dopiero potem skalujemy.","metrics"),\n("Finał","KapiKluska. Jeden system do porządkowania wielu kanałów danych.\nWiększa przejrzystość obsługi przesyłek. Większa kontrola nad operacjami.","KapiKluska — logistyka pod kontrolą","end")]
BG=(7,15,29); CYAN=(41,211,218); WHITE=(241,247,250); MUTED=(147,174,190)
def run(cmd,input_text=None):
    subprocess.run(cmd,check=True,input=input_text,text=input_text is not None,stdout=subprocess.DEVNULL if input_text is None else None)
def font(size,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,size) if Path(p).exists() else ImageFont.load_default()
def rr(d,b,fill,outline=None,r=20,w=2): d.rounded_rectangle(b,radius=r,fill=fill,outline=outline,width=w)
def label(d,xy,t,s=22,c=WHITE,b=False): d.text(xy,t,font=font(s,b),fill=(*c,255))
def base(i,title,kicker):
    im=Image.new("RGB",(W,H),BG); p=im.load()
    for y in range(H):
        t=y/H; c=(7+int(2*t),15+int(13*t),29+int(22*t))
        for x in range(W): p[x,y]=c
    d=ImageDraw.Draw(im,"RGBA")
    for x in range(0,W,80): d.line((x,0,x,H),fill=(52,103,134,20))
    for y in range(0,H,80): d.line((0,y,W,y),fill=(52,103,134,20))
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(glow).ellipse((970,80,2070,1120),fill=(0,164,190,38))
    im=Image.alpha_composite(im.convert("RGBA"),glow.filter(ImageFilter.GaussianBlur(125)))
    d=ImageDraw.Draw(im,"RGBA"); rr(d,(92,82,102,988),(*CYAN,240),r=5)
    label(d,(142,82),"KAPIKLUSKA",27,WHITE,True); label(d,(142,125),"SYSTEM OBSŁUGI PRZESYŁEK",16,MUTED,True)
    label(d,(142,210),f"{i:02d} / {TOTAL_CHAPTERS:02d}",18,CYAN,True)
    y=270
    for line in textwrap.wrap(title,width=27)[:2]: label(d,(142,y),line,64,WHITE,True); y+=80
    label(d,(145,445),kicker.upper(),19,CYAN,True)
    rr(d,(142,900,1780,974),(8,26,42,238),(36,112,137,130),18,1)
    label(d,(174,923),"KAPIKLUSKA / LOGISTYKA POD KONTROLĄ",18,MUTED,True); label(d,(1718,919),f"{i:02d}",25,CYAN,True)
    return im
def package(d,x,y,s=1):
    w,h=int(150*s),int(115*s); rr(d,(x,y,x+w,y+h),(194,151,94,255),(238,199,139,255),12,3)
    d.polygon([(x,y+20*s),(x+w/2,y-18*s),(x+w,y+20*s),(x+w/2,y+55*s)],fill=(218,174,113,255))
    d.line((x+w/2,y-15*s,x+w/2,y+h),fill=(117,78,43,255),width=max(2,int(5*s)))
    rr(d,(x+w*.57,y+h*.48,x+w*.91,y+h*.82),(245,245,237,255),None,4,1)
    for k in range(5): d.line((x+w*.61+k*5*s,y+h*.54,x+w*.61+k*5*s,y+h*.77),fill=(24,31,37,255),width=2)
def warehouse(d):
    for row in range(3):
        y=600+row*90; rr(d,(850,y,1660,y+54),(17,48,66,255),(39,126,150,210),14,2)
        for x in range(880,1640,65): d.ellipse((x,y+17,x+28,y+45),fill=(76,111,125,255))
    package(d,960,465,.9); package(d,1200,520,.72); package(d,1430,440,.82)
    for x,t in [(900,"PRZYJĘCIE"),(1260,"SORTOWANIE"),(1510,"WYSYŁKA")]:
        d.line((x,335,x,400),fill=(*CYAN,210),width=4); d.polygon([(x-12,390),(x+12,390),(x,412)],fill=(*CYAN,230)); label(d,(x-10,300),t,16,CYAN,True)
def platform(d):
    rr(d,(875,340,1170,790),(8,19,32,255),(76,173,191,255),36,5); rr(d,(900,385,1145,735),(17,42,60,255),18,2)
    label(d,(930,420),"SKANUJ",22,CYAN,True); rr(d,(930,485,1115,570),(8,24,38,255),(45,133,155,255),12)
    for x in range(950,1090,12): d.line((x,500,x,550),fill=(215,233,238,255),width=3 if x%3 else 6)
    rr(d,(1230,380,1740,740),(12,29,46,255),(76,173,191,255),20,3); label(d,(1270,415),"PANEL OPERACYJNY",22,WHITE,True)
    for i,(n,v) in enumerate([("Przesyłki","1 248"),("Do kontroli","16"),("Zamknięte","932")]):
        x=1270+i*145; rr(d,(x,475,x+128,585),(18,54,71,255),(37,143,161,190),12,2); label(d,(x+12,495),n,14,MUTED); label(d,(x+12,530),v,24,CYAN,True)
    for i in range(4): rr(d,(1270,620+i*25,1695,636+i*25),(28,64+i*5,78+i*5,255),None,6,1)
def inputs(d):
    for i,(name,sym) in enumerate([("KOD KRESKOWY","▥"),("ZDJĘCIE","▧"),("PLIK CSV","CSV"),("E-MAIL","✉")]):
        x=870+(i%2)*390; y=365+(i//2)*220; rr(d,(x,y,x+340,y+165),(13,38,56,255),(45,146,166,210),22,2)
        label(d,(x+30,y+22),sym,42,CYAN,True); label(d,(x+30,y+105),("IMPORT PLIKÓW" if name=="PLIK CSV" else name),21,WHITE,True)
    rr(d,(1050,805,1540,860),(8,53,68,255),(45,190,197,220),18,2); label(d,(1135,819),"JEDNA BAZA DANYCH",21,CYAN,True)
def validation(d):
    for i,(num,status,ok) in enumerate([("PL123456789","POPRAWNY",1),("PL987654321","POPRAWNY",1),("PL123456789","DUPLIKAT",0),("PL555123456","SPRAWDŹ",0)]):
        y=365+i*112; rr(d,(860,y,1720,y+82),(13,38,55,255),(40,110,132,180),14,2); label(d,(900,y+24),num,24,WHITE,True)
        c=(69,215,164) if ok else (255,177,89); rr(d,(1390,y+17,1660,y+65),(*c,32),(*c,190),12,2); label(d,(1420,y+29),status,17,c,True)
    label(d,(880,835),"NUMER → WALIDACJA → DECYZJA",20,CYAN,True)
def sectors(d):
    for i in range(4):
        for j in range(3):
            x=870+i*210; y=365+j*145; sel=(i,j)==(2,1); rr(d,(x,y,x+178,y+112),(15,74,86,255) if sel else (13,39,56,255),(64,220,207,255) if sel else (42,111,135,210),14,3 if sel else 2)
            label(d,(x+18,y+18),f"SEKTOR {i*3+j+1:02d}",17,CYAN if sel else MUTED,True); label(d,(x+18,y+57),f"{18+i*j*7:02d} paczek",20,WHITE,True)
    rr(d,(900,835,1660,878),(9,43,59,255),(40,145,164,190),12,2); label(d,(950,845),"STATUS: PRZYDZIELONO • HISTORIA: ZAPISANA",16,CYAN,True)
def tracking(d):
    d.arc((900,340,1710,850),195,340,fill=(57,133,155,180),width=8); pts=[(960,680),(1180,520),(1390,650),(1630,430)]
    for a,b in zip(pts,pts[1:]): d.line((*a,*b),fill=(*CYAN,230),width=7)
    for i,(x,y) in enumerate(pts):
        d.ellipse((x-20,y-20,x+20,y+20),fill=(*CYAN,255),outline=(235,250,250,255),width=4); label(d,(x-30,y+35),["NADANIE","SORTOWNIA","MAGAZYN","DORĘCZENIE"][i],15,WHITE,True)
    rr(d,(1040,790,1580,865),(11,34,51,245),(47,133,155,190),14,2); label(d,(1090,813),"STATUS PRZESYŁKI • RAPORT",19,CYAN,True)
def sync(d):
    for x,a,b in [(880,"URZĄDZENIE","DANE LOKALNE"),(1450,"SERWER","SYNCHRONIZACJA")]:
        rr(d,(x,430,x+295,680),(13,42,58,255),(44,150,170,220),24,3); label(d,(x+60,475),a,20,WHITE,True); label(d,(x+60,535),b,18,CYAN,True)
    d.line((1200,520,1430,520),fill=(*CYAN,255),width=8); d.polygon([(1410,500),(1445,520),(1410,540)],fill=(*CYAN,255))
    d.line((1440,590,1210,590),fill=(94,164,183,255),width=5); d.polygon([(1230,572),(1195,590),(1230,608)],fill=(94,164,183,255))
    label(d,(1210,455),"POŁĄCZENIE",18,MUTED,True); label(d,(1195,720),"DOSTĘPNOŚĆ ZALEŻY OD ŁĄCZNOŚCI",15,MUTED)
def dashboard(d):
    rr(d,(860,330,1740,815),(11,28,44,255),(51,143,164,220),22,3); label(d,(910,370),"PODGLĄD OPERACJI",23,WHITE,True)
    for i,h in enumerate([130,205,160,270,225,320,285]):
        x=930+i*95; rr(d,(x,735-h,x+54,735),(17,77,92,255),(45,191,194,230),8,2)
    label(d,(930,760),"PODSUMOWANIE DANYCH",15,MUTED,True)
    for i,t in enumerate(["STATUSY","UŻYTKOWNICY","HISTORIA"]):
        rr(d,(1510,430+i*105,1685,505+i*105),(18,52,68,255),(42,122,145,180),12,2); label(d,(1530,453+i*105),t,15,CYAN,True)
def flow(d):
    for i,(t,x) in enumerate([("SKAN",900),("WERYFIKACJA",1160),("SEKTOR",1420),("RAPORT",1660)]):
        rr(d,(x-100,500,x+100,640),(13,53,69,255),(45,175,190,230),18,3); label(d,(x-70,552),t,17,WHITE,True)
        if i<3: d.line((x+105,570,x+155,570),fill=(*CYAN,255),width=5); d.polygon([(x+145,557),(x+168,570),(x+145,583)],fill=(*CYAN,255))
    label(d,(900,720),"JEDEN PRZEPŁYW INFORMACJI",24,CYAN,True)
def value(d):
    for i,(big,small) in enumerate([("MNIEJ","ręcznego przepisywania"),("SZYBCIEJ","wykrywane niezgodności"),("LEPIEJ","uporządkowane operacje")]):
        y=360+i*165; rr(d,(900,y,1710,y+125),(13,42,58,255),(43,132,153,210),18,2); label(d,(945,y+20),big,31,CYAN,True); label(d,(945,y+69),small,21,WHITE)
def end(d):
    rr(d,(1080,330,1530,780),(10,36,53,255),(47,188,198,255),50,4); d.arc((1160,410,1450,700),25,325,fill=(*CYAN,255),width=22); d.arc((1215,465,1395,645),205,145,fill=(241,247,250,255),width=14)
    label(d,(900,810),"JEDEN SYSTEM. WIELE KANAŁÓW DANYCH.",24,CYAN,True)
\ndef charts(d):\n    label(d,(875,345),"PRZEPŁYW OPERACYJNY",22,CYAN,True)\n    stages=[("IMPORT",0.86),("WALIDACJA",0.72),("ROUTING",0.57),("HISTORIA",0.42)]\n    for i,(name,ratio) in enumerate(stages):\n        y=410+i*105; rr(d,(900,y,1700,y+65),(13,42,59,255),(39,126,150,190),16,2)\n        rr(d,(920,y+12,920+int(730*ratio),y+53),(22,116,132,255),(45,190,197,200),10,1)\n        label(d,(940,y+18),name,19,WHITE,True)\n    label(d,(930,860),"SCHEMAT PRZEPŁYWU • BEZ DANYCH WYNIKOWYCH",16,MUTED,True)\ndef metrics(d):\n    cards=[("CZAS","obsługi"),("BŁĘDY","i korekty"),("DUPLIKATY","wykryte"),("KOMPLETNOŚĆ","danych")]\n    for i,(a,b) in enumerate(cards):\n        x=880+(i%2)*410; y=390+(i//2)*210\n        rr(d,(x,y,x+350,y+155),(13,43,59,255),(44,151,170,210),22,3)\n        label(d,(x+35,y+25),a,28,CYAN,True); label(d,(x+35,y+88),b,21,WHITE)\n        d.line((x+35,y+130,x+305,y+130),fill=(43,128,146,255),width=4)\n    label(d,(900,830),"KPI DO POMIARU W PILOTAŻU",18,MUTED,True)\n\nDRAW={"charts":charts,"metrics":metrics,"warehouse":warehouse,"platform":platform,"inputs":inputs,"validation":validation,"sectors":sectors,"tracking":tracking,"sync":sync,"dashboard":dashboard,"flow":flow,"value":value,"charts":charts,"metrics":metrics,"end":end}
def synthesize_voice(text, wav_path):
    """Prefer natural Polish neural speech; retain Piper as a reliable fallback."""
    edge = shutil.which("edge-tts")
    if edge:
        mp3_path = wav_path.with_suffix(".mp3")
        try:
            subprocess.run([
                edge, "--voice", "pl-PL-MarekNeural", "--rate=-5%",
                "--pitch=-1Hz", "--text", text, "--write-media", str(mp3_path)
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            run(["ffmpeg", "-y", "-i", str(mp3_path), "-ar", "22050", "-ac", "1",
                 "-c:a", "pcm_s16le", str(wav_path)])
            mp3_path.unlink(missing_ok=True)
            return "Microsoft neural pl-PL-MarekNeural"
        except (subprocess.CalledProcessError, FileNotFoundError):
            mp3_path.unlink(missing_ok=True)
    subprocess.run([
        "piper", "--model", str(MODEL), "--config", str(CONFIG),
        "--output_file", str(wav_path), "--length_scale", "1.02",
        "--noise_scale", "0.58", "--noise_w", "0.68"
    ], input=text + "\n", text=True, check=True, stdout=subprocess.DEVNULL)
    return "Piper pl_PL-bass-high fallback"

def duration(path):
    return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(path)],text=True).strip())
def stamp(sec):
    ms=round(sec*1000); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000); return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def main():
    if not MODEL.exists() or not CONFIG.exists(): raise SystemExit("Brak modelu Piper.")
    cues=[]; cursor=0.0; clips=[]
    for i,(title,narration,kicker,kind) in enumerate(SCENES,1):
        im=base(i,title,kicker); DRAW[kind](ImageDraw.Draw(im,"RGBA")); slide=WORK/f"slide_{i:02d}.png"; im.convert("RGB").save(slide,quality=95)
        sentences=[s.strip() for s in narration.split("\n") if s.strip()]; audios=[]; local=0.0
        for j,s in enumerate(sentences,1):
            wav=WORK/f"voice_{i:02d}_{j:02d}.wav"
            voice_engine = synthesize_voice(s, wav)
            dur=duration(wav); audios.append(wav)
            cues.append(f"{len(cues)+1}\n{stamp(cursor+local)} --> {stamp(cursor+local+dur)}\n"+"\n".join(textwrap.wrap(s,width=66))+"\n")
            local+=dur
            if j<len(sentences):
                silence=WORK/f"silence_{i:02d}_{j:02d}.wav"
                run(["ffmpeg","-y","-f","lavfi","-i","anullsrc=r=22050:cl=mono","-t","0.58","-c:a","pcm_s16le",str(silence)])
                audios.append(silence); local+=0.58
        ac=WORK/f"audio_{i:02d}.txt"; ac.write_text("".join(f"file '{a.as_posix()}'\n" for a in audios),encoding="utf-8")
        voice=WORK/f"scene_voice_{i:02d}.wav"; run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(ac),"-c:a","pcm_s16le",str(voice)])
        sec=duration(voice)+1.10; seg=WORK/f"segment_{i:02d}.mp4"
        pan_x = [0.42, 0.58, 0.50, 0.36][(i-1) % 4]
        pan_y = [0.48, 0.44, 0.55, 0.50][(i-1) % 4]
        vf=("scale=2048:1152,zoompan=z='min(zoom+0.00020,1.055)':"
            f"x='(iw-iw/zoom)*{pan_x}':y='(ih-ih/zoom)*{pan_y}':d=1:s=1920x1080:fps=30,"
            f"eq=contrast=1.045:saturation=1.06:brightness=-0.006,"
            f"vignette=PI/5,fade=t=in:st=0:d=0.45,fade=t=out:st={max(0,sec-0.5):.3f}:d=0.45,format=yuv420p")
        run(["ffmpeg","-y","-loop","1","-i",str(slide),"-i",str(voice),"-t",f"{sec:.3f}","-vf",vf,"-r","30","-c:v","libx264","-preset","slow","-crf","17","-af","highpass=f=65,lowpass=f=13500,equalizer=f=140:t=q:w=1:g=-1.0,equalizer=f=320:t=q:w=1:g=0.8,equalizer=f=2400:t=q:w=1:g=1.4,equalizer=f=4800:t=q:w=1:g=0.7,acompressor=threshold=-22dB:ratio=2.5:attack=12:release=220:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=8","-c:a","aac","-b:a","192k","-shortest",str(seg)])
        clips.append(seg); cursor+=sec
    cc=WORK/"video_concat.txt"; cc.write_text("".join(f"file '{p.as_posix()}'\n" for p in clips),encoding="utf-8")
    raw=WORK/"film_bez_napisow.mp4"; final=OUT/"KapiKluska_Prezentacja.mp4"
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(cc),"-c","copy","-movflags","+faststart",str(raw)])
    # Autorska, dyskretna ścieżka ambientowa zbudowana proceduralnie w FFmpeg.
    music=WORK/"score.wav"; mixed=WORK/"film_z_muzyka.mp4"
    score_filter=("[0:a]volume=0.025,lowpass=f=900,afade=t=in:st=0:d=3,afade=t=out:st="+f"{max(0,cursor-5):.2f}"+":d=5[a0];"
                  "[1:a]volume=0.014,lowpass=f=260,afade=t=in:st=0:d=4,afade=t=out:st="+f"{max(0,cursor-5):.2f}"+":d=5[a1];"
                  "[2:a]volume=0.006,lowpass=f=1600,afade=t=in:st=0:d=5,afade=t=out:st="+f"{max(0,cursor-5):.2f}"+":d=5[a2];"
                  "[a0][a1][a2]amix=inputs=3:normalize=0,alimiter=limit=0.8[out]")
    run(["ffmpeg","-y","-f","lavfi","-i",f"sine=frequency=110:sample_rate=48000:duration={cursor:.2f}","-f","lavfi","-i",f"sine=frequency=164.81:sample_rate=48000:duration={cursor:.2f}","-f","lavfi","-i",f"anoisesrc=color=pink:amplitude=0.04:sample_rate=48000:duration={cursor:.2f}","-filter_complex",score_filter,"-map","[out]","-c:a","pcm_s16le",str(music)])
    # Kompresor sidechain ścisza muzykę w czasie wypowiedzi lektora.
    run(["ffmpeg","-y","-i",str(raw),"-i",str(music),"-filter_complex","[1:a][0:a]sidechaincompress=threshold=0.025:ratio=8:attack=25:release=650[duck];[0:a][duck]amix=inputs=2:duration=first:dropout_transition=2,alimiter=limit=0.95[a]","-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",str(mixed)])
    srt=OUT/"KapiKluska_Napisy_PL.srt"; srt.write_text("\n".join(cues),encoding="utf-8")
    run(["ffmpeg","-y","-i",str(mixed),"-vf",f"subtitles={srt.as_posix()}:force_style='FontName=DejaVu Sans,FontSize=24,PrimaryColour=&H00FFFFFF,OutlineColour=&H00101B28,BorderStyle=1,Outline=3,Shadow=1,Alignment=2,MarginV=54'","-c:v","libx264","-preset","slow","-crf","16","-profile:v","high","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart",str(final)])
    print(f"Rendered: {final} ({final.stat().st_size} bytes)")
    print(f"Duration: {duration(final):.1f}s; scenes: {len(SCENES)}; subtitle cues: {len(cues)}; voice: {voice_engine}")
if __name__=="__main__": main()
