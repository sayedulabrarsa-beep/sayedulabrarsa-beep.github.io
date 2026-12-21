#!/usr/bin/env python3
"""Create original text-free 16:9 flat-vector menstrual-health artwork."""
from pathlib import Path
import io
import cairosvg
from PIL import Image
ROOT=Path(__file__).resolve().parent.parent
SLUG="menstrual-health-reusable-products-hygiene-bangladesh"
OUT=ROOT/"assets"/"img"/"health"/SLUG
OUT.mkdir(parents=True,exist_ok=True)
COVER=r"""<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs>
 <linearGradient id="bg" x2="1" y2="1"><stop stop-color="#F7F1E6"/><stop offset="1" stop-color="#DCEBE7"/></linearGradient>
 <linearGradient id="teal" x2="0" y2="1"><stop stop-color="#2A7772"/><stop offset="1" stop-color="#174F52"/></linearGradient>
 <linearGradient id="coral" x2="0" y2="1"><stop stop-color="#F3AE8A"/><stop offset="1" stop-color="#E98250"/></linearGradient>
 <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="18"/></filter>
</defs>
<rect width="1600" height="900" fill="url(#bg)"/>
<circle cx="1320" cy="160" r="230" fill="#D8A84E" opacity=".16"/>
<path d="M750 0H1600V900H720Q840 700 760 470Q700 250 750 0Z" fill="#DCEBE7"/>
<path d="M750 710Q1100 650 1600 700V900H750Z" fill="#E9E0D2"/>
<ellipse cx="1190" cy="805" rx="370" ry="38" fill="#253238" opacity=".12" filter="url(#shadow)"/>
<!-- private wash area -->
<rect x="1190" y="150" width="320" height="360" rx="34" fill="#FFFDF8" stroke="#A7C5BD" stroke-width="10"/>
<path d="M1235 215H1465M1235 260H1465" stroke="#DCEBE7" stroke-width="12" stroke-linecap="round"/>
<path d="M1260 175v70m90-70v70m90-70v70" stroke="#A7C5BD" stroke-width="8" stroke-linecap="round"/>
<path d="M1235 490h230" stroke="#174F52" stroke-width="12" stroke-linecap="round"/>
<!-- folded clean reusable pads -->
<g transform="translate(1020 620)">
 <ellipse cx="150" cy="155" rx="200" ry="25" fill="#253238" opacity=".10"/>
 <rect x="0" y="0" width="300" height="150" rx="34" fill="#FFFDF8" stroke="#174F52" stroke-width="7"/>
 <path d="M40 35Q150 5 260 35L235 115Q150 140 65 115Z" fill="#E98250" opacity=".8"/>
 <path d="M70 55Q150 30 230 55L210 100Q150 120 90 100Z" fill="#F7F1E6"/>
 <path d="M38 25Q150 -5 262 25" fill="none" stroke="#D8A84E" stroke-width="8" stroke-linecap="round"/>
</g>
<g transform="translate(1330 610)">
 <rect x="0" y="0" width="165" height="140" rx="26" fill="#174F52"/>
 <path d="M35 0v-28q48-34 95 0V0" fill="none" stroke="#174F52" stroke-width="13"/>
 <path d="M32 44h100M32 70h100" stroke="#DCEBE7" stroke-width="7" opacity=".7"/>
</g>
<!-- soap and water -->
<g transform="translate(890 650)">
 <rect x="0" y="42" width="105" height="95" rx="20" fill="#D8A84E"/>
 <rect x="12" y="25" width="82" height="28" rx="10" fill="#F7F1E6"/>
 <rect x="25" y="5" width="55" height="25" rx="8" fill="#E98250"/>
 <path d="M52 4V-15h55" fill="none" stroke="#526D82" stroke-width="9" stroke-linecap="round"/>
 <path d="M107 -15q18 0 18 18" fill="none" stroke="#526D82" stroke-width="9" stroke-linecap="round"/>
 <path d="M125 10q-18 25 0 35q18-10 0-35Z" fill="#7BBBC4"/>
</g>
<!-- adult Bangladeshi woman in modest clothing -->
<g>
 <ellipse cx="1110" cy="775" rx="195" ry="30" fill="#253238" opacity=".10"/>
 <path d="M1005 480Q1075 425 1170 475Q1245 525 1270 790H930Q945 565 1005 480Z" fill="url(#teal)"/>
 <path d="M1010 500Q1080 555 1180 500" fill="none" stroke="#77A99B" stroke-width="13" opacity=".7"/>
 <path d="M1000 515Q940 600 960 705" fill="none" stroke="#D8A17C" stroke-width="48" stroke-linecap="round"/>
 <path d="M1175 520Q1230 575 1250 655" fill="none" stroke="#D8A17C" stroke-width="48" stroke-linecap="round"/>
 <ellipse cx="1090" cy="340" rx="105" ry="120" fill="#C98B68"/>
 <path d="M985 345Q965 205 1080 190Q1200 195 1195 340Q1150 285 1090 280Q1025 280 985 345Z" fill="#253238"/>
 <path d="M1005 340Q1000 450 1090 475Q1185 455 1180 340" fill="#174F52"/>
 <path d="M1008 340Q1025 420 1090 430Q1155 420 1175 340" fill="none" stroke="#DCEBE7" stroke-width="12"/>
 <path d="M1045 350q18 -10 34 0M1110 350q18 -10 34 0" stroke="#253238" stroke-width="8" fill="none" stroke-linecap="round"/>
 <path d="M1065 400q26 15 52 0" stroke="#8E5546" stroke-width="7" fill="none" stroke-linecap="round"/>
 <path d="M1000 530Q930 565 895 620" fill="none" stroke="#D8A17C" stroke-width="42" stroke-linecap="round"/>
 <path d="M1240 650Q1285 680 1300 710" fill="none" stroke="#D8A17C" stroke-width="42" stroke-linecap="round"/>
</g>
<!-- simple clean leaf motif -->
<g fill="#5C9072" opacity=".65"><path d="M820 160q-85 -80 -135 -12q52 78 135 12Z"/><path d="M840 200q-6 -92 66 -98q12 70 -66 98Z"/><path d="M1490 530q-10 -68 50 -85q20 55 -50 85Z"/></g>
</svg>"""
TAKE=r"""<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<rect width="1600" height="900" rx="36" fill="#F7F1E6"/>
<path d="M0 0H1600V900H0Z" fill="#DCEBE7" opacity=".5"/>
<g fill="#FFFDF8" stroke="#174F52" stroke-width="9">
 <circle cx="300" cy="245" r="150"/><circle cx="800" cy="245" r="150"/><circle cx="1300" cy="245" r="150"/>
 <circle cx="550" cy="680" r="150"/><circle cx="1050" cy="680" r="150"/>
</g>
<!-- clean pad -->
<g transform="translate(300 245)"><path d="M-58 -90Q0 -125 58 -90L80 70Q0 118 -80 70Z" fill="#E98250" stroke="#174F52" stroke-width="13"/><path d="M-35 -65Q0 -85 35 -65L50 55Q0 82 -50 55Z" fill="#FFFDF8"/></g>
<!-- handwashing -->
<g transform="translate(800 245)" fill="none" stroke="#174F52" stroke-width="15" stroke-linecap="round"><path d="M-90 35q30-55 72-18l25 24q20 18 43 0l38-38"/><path d="M-68 70q60 38 120 0"/><path d="M-5 -105q-30 40 0 62q30-22 0-62Z" fill="#7BBBC4" stroke="none"/><path d="M70 -65q-22 28 0 45q22-17 0-45Z" fill="#7BBBC4" stroke="none"/></g>
<!-- drying line -->
<g transform="translate(1300 245)" fill="none" stroke="#174F52" stroke-width="13" stroke-linecap="round"><path d="M-105 -72H105M-90 -72v140M90 -72v140"/><path d="M-65 -60v55q0 18 18 18h94q18 0 18-18v-55" fill="#DCEBE7"/><path d="M-40 -45v35M0 -45v35M40 -45v35" stroke="#E98250"/></g>
<!-- storage pouch -->
<g transform="translate(550 680)"><rect x="-95" y="-85" width="190" height="175" rx="28" fill="#174F52"/><path d="M-58 -85v-30q58-42 116 0v30" fill="none" stroke="#174F52" stroke-width="13"/><path d="M-55 -25H55M-55 15H55" stroke="#DCEBE7" stroke-width="10" opacity=".8"/></g>
<!-- soap -->
<g transform="translate(1050 680)"><rect x="-85" y="-35" width="170" height="115" rx="26" fill="#D8A84E"/><rect x="-62" y="-70" width="124" height="45" rx="14" fill="#F7F1E6"/><path d="M-30 -70v-30h60v30" fill="#E98250" stroke="#174F52" stroke-width="8"/></g>
<g fill="#5C9072" opacity=".55"><path d="M40 780q-50-70-95-30q35 70 95 30Z"/><path d="M1530 100q-10-70 50-85q18 50-50 85Z"/></g>
</svg>"""
def render(svg):
    png=cairosvg.svg2png(bytestring=svg.encode(),output_width=1600,output_height=900)
    im=Image.open(io.BytesIO(png)).convert("RGB")
    return im
cover=render(COVER); take=render(TAKE)
for suffix in ("","-bn"):
    cover.save(OUT/f"menstrual-health-bangladesh-cover{suffix}.webp","WEBP",quality=88,method=6)
    take.save(OUT/f"menstrual-health-bangladesh-key-takeaways{suffix}.webp","WEBP",quality=88,method=6)
    social=cover.resize((1200,675),Image.Resampling.LANCZOS).crop((0,22,1200,652))
    social.save(OUT/f"{SLUG}-social{suffix}.jpg","JPEG",quality=88,optimize=True,progressive=True)
print("Created bilingual cover, takeaways and social assets:",OUT)
