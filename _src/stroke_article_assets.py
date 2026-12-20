#!/usr/bin/env python3
"""Create text-free, bilingual-ready Stroke Health Tips artwork from editable SVG sources."""
from pathlib import Path
import io
import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SLUG = "stroke-warning-signs-be-fast-bangladesh"
OUT = ROOT / "assets" / "img" / "health" / SLUG
OUT.mkdir(parents=True, exist_ok=True)

COVER = r"""<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<defs>
 <linearGradient id="sky" x2="0" y2="1"><stop stop-color="#DCEBE7"/><stop offset="1" stop-color="#F7F1E6"/></linearGradient>
 <linearGradient id="shirt" x2="0" y2="1"><stop stop-color="#DCE8E8"/><stop offset="1" stop-color="#9EB8B7"/></linearGradient>
 <linearGradient id="teal" x2="0" y2="1"><stop stop-color="#236A68"/><stop offset="1" stop-color="#174F52"/></linearGradient>
 <linearGradient id="coral" x2="0" y2="1"><stop stop-color="#F2A17D"/><stop offset="1" stop-color="#E98250"/></linearGradient>
 <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="16"/></filter>
</defs>
<rect width="1600" height="900" fill="#F7F1E6"/>
<path d="M700 0H1600V900H700Q820 700 760 520Q700 300 700 0Z" fill="url(#sky)"/>
<g opacity=".48" fill="#8AAE9B">
 <path d="M760 540V300h90v240zM865 540V240h65v300zM940 540V340h90v200zM1050 540V280h85v260zM1145 540V365h90v175zM1260 540V250h100v290zM1380 540V320h80v220z"/>
</g>
<g fill="#5C9072" opacity=".65">
 <circle cx="815" cy="250" r="74"/><circle cx="900" cy="205" r="60"/><circle cx="1490" cy="205" r="95"/><circle cx="1400" cy="250" r="66"/>
</g>
<path d="M720 625Q940 560 1180 610T1600 590V900H720Z" fill="#DCEBE7"/>
<path d="M720 755Q1080 695 1600 735V900H720Z" fill="#E8E0D1"/>
<ellipse cx="1190" cy="810" rx="410" ry="45" fill="#526D82" opacity=".13" filter="url(#shadow)"/>
<!-- distant ambulance -->
<g transform="translate(1370 545)">
 <rect x="0" y="36" width="190" height="104" rx="18" fill="#FFFDF8" stroke="#526D82" stroke-width="5"/>
 <path d="M25 40V0h105l40 40" fill="#F8FBF8" stroke="#526D82" stroke-width="5"/>
 <rect x="47" y="10" width="65" height="28" rx="5" fill="#A9D1D8"/>
 <rect x="75" y="63" width="18" height="55" rx="3" fill="#E98250"/><rect x="57" y="81" width="54" height="18" rx="3" fill="#E98250"/>
 <circle cx="42" cy="144" r="22" fill="#253238"/><circle cx="42" cy="144" r="9" fill="#DCEBE7"/>
 <circle cx="150" cy="144" r="22" fill="#253238"/><circle cx="150" cy="144" r="9" fill="#DCEBE7"/>
 <rect x="60" y="25" width="48" height="10" rx="5" fill="#E98250"/>
</g>
<!-- supporter behind patient -->
<g>
 <ellipse cx="930" cy="760" rx="165" ry="35" fill="#526D82" opacity=".12"/>
 <path d="M830 510Q840 420 930 410Q1020 420 1050 535L1065 760H795Z" fill="url(#teal)"/>
 <path d="M860 530Q910 575 1000 545" fill="none" stroke="#8DB5A9" stroke-width="10" opacity=".55"/>
 <path d="M835 545Q770 590 760 680" fill="none" stroke="#E5A16F" stroke-width="42" stroke-linecap="round"/>
 <circle cx="915" cy="345" r="92" fill="#C98D68"/>
 <path d="M826 346Q810 250 905 236Q1000 236 1007 335Q967 293 927 294Q875 290 826 346Z" fill="#253238"/>
 <path d="M874 356q16 -8 31 0M934 356q16 -8 31 0" stroke="#253238" stroke-width="9" stroke-linecap="round"/>
 <path d="M899 405q25 15 52 0" fill="none" stroke="#8E5546" stroke-width="7" stroke-linecap="round"/>
</g>
<!-- patient chair -->
<path d="M1035 670Q1060 635 1100 650L1210 710V830H1030Z" fill="#A9B5B2"/>
<path d="M1080 700V850M1210 700V850" stroke="#526D82" stroke-width="20" stroke-linecap="round"/>
<!-- patient torso -->
<path d="M1030 485Q1090 445 1175 475Q1255 510 1270 650L1300 770H1010L995 620Q995 530 1030 485Z" fill="url(#shirt)"/>
<path d="M1060 500Q1120 550 1200 500" fill="none" stroke="#FFFFFF" stroke-width="12" opacity=".6"/>
<!-- patient head -->
<ellipse cx="1110" cy="350" rx="105" ry="122" fill="#C98B68"/>
<path d="M1008 342Q986 230 1080 214Q1204 198 1210 320Q1170 285 1130 278Q1065 265 1008 342Z" fill="#253238"/>
<path d="M1026 348Q1000 390 1025 430" fill="none" stroke="#9B654F" stroke-width="12" stroke-linecap="round"/>
<!-- asymmetrical face -->
<path d="M1050 348q20 -12 39 0" fill="none" stroke="#253238" stroke-width="9" stroke-linecap="round"/>
<path d="M1132 348q18 -2 31 10" fill="none" stroke="#253238" stroke-width="9" stroke-linecap="round"/>
<ellipse cx="1072" cy="366" rx="8" ry="12" fill="#253238"/><ellipse cx="1150" cy="369" rx="8" ry="12" fill="#253238"/>
<path d="M1092 416Q1120 400 1147 426" fill="none" stroke="#8E5546" stroke-width="9" stroke-linecap="round"/>
<path d="M1105 405Q1124 410 1145 426" fill="none" stroke="#8E5546" stroke-width="5"/>
<!-- weak arm hanging -->
<path d="M1020 545Q980 625 1010 700L1030 788" fill="none" stroke="#C98B68" stroke-width="54" stroke-linecap="round"/>
<path d="M1030 780q-18 28 -10 52" fill="none" stroke="#C98B68" stroke-width="36" stroke-linecap="round"/>
<!-- helper hand -->
<path d="M975 530Q1010 510 1035 545" fill="none" stroke="#D99B73" stroke-width="38" stroke-linecap="round"/>
<!-- woman calling -->
<g>
 <ellipse cx="1365" cy="790" rx="155" ry="28" fill="#526D82" opacity=".12"/>
 <path d="M1285 500Q1360 445 1440 505Q1490 555 1500 785H1250Q1245 615 1285 500Z" fill="url(#coral)"/>
 <path d="M1295 510Q1360 560 1440 510L1500 785H1245Z" fill="#E98250"/>
 <path d="M1300 535Q1360 585 1425 540" fill="none" stroke="#F7C3A3" stroke-width="12"/>
 <ellipse cx="1370" cy="365" rx="87" ry="105" fill="#D9A078"/>
 <path d="M1287 365Q1270 250 1360 238Q1465 230 1460 355Q1420 315 1380 312Q1320 310 1287 365Z" fill="#253238"/>
 <path d="M1310 365q17 -8 31 0M1385 365q17 -8 31 0" fill="none" stroke="#253238" stroke-width="8" stroke-linecap="round"/>
 <ellipse cx="1328" cy="383" rx="7" ry="10" fill="#253238"/><ellipse cx="1404" cy="383" rx="7" ry="10" fill="#253238"/>
 <path d="M1342 430q25 -18 49 0" fill="none" stroke="#8E5546" stroke-width="8" stroke-linecap="round"/>
 <path d="M1435 400Q1470 430 1450 495" fill="none" stroke="#D9A078" stroke-width="32" stroke-linecap="round"/>
 <rect x="1436" y="365" width="38" height="78" rx="9" fill="#253238" transform="rotate(-12 1436 365)"/>
 <rect x="1444" y="374" width="23" height="48" rx="4" fill="#8CC6D1" transform="rotate(-12 1444 374)"/>
</g>
<!-- subtle brain/alert symbol above the group -->
<g transform="translate(1185 100)">
 <circle cx="0" cy="0" r="66" fill="#FFFDF8" stroke="#E98250" stroke-width="8"/>
 <path d="M-3 -37C-28 -55 -45 -31 -36 -12C-56 9 -37 35 -14 30C-3 51 20 39 18 21C43 16 43 -10 26 -19C31 -42 7 -53 -3 -37Z" fill="#DCEBE7" stroke="#174F52" stroke-width="6" stroke-linejoin="round"/>
 <path d="M-2 -35V29M-27 -15q16 -2 18 14M8 -14q17 -7 21 8M-20 19q9 -10 18 -4M9 18q10 -8 17 -4" fill="none" stroke="#174F52" stroke-width="5" stroke-linecap="round"/>
</g>
<!-- foreground leaf accents -->
<g fill="#5C9072" opacity=".7"><path d="M760 110q-70 -75 -120 -20q40 75 120 20Z"/><path d="M785 150q-10 -90 55 -95q15 70 -55 95Z"/><path d="M1510 480q-10 -65 45 -80q20 50 -45 80Z"/></g>
</svg>"""

TAKEAWAYS = r"""<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 1600 900">
<rect width="1600" height="900" rx="36" fill="#F7F1E6"/>
<path d="M0 0H1600V900H0Z" fill="#DCEBE7" opacity=".42"/>
<g fill="#FFFDF8" stroke="#174F52" stroke-width="8">
 <circle cx="270" cy="245" r="150"/><circle cx="800" cy="245" r="150"/><circle cx="1330" cy="245" r="150"/>
 <circle cx="535" cy="680" r="150"/><circle cx="1065" cy="680" r="150"/>
</g>
<!-- balance -->
<g transform="translate(270 245)" fill="none" stroke="#174F52" stroke-width="16" stroke-linecap="round" stroke-linejoin="round">
 <circle cx="0" cy="-62" r="31" fill="#E98250" stroke="none"/><path d="M0 -28L-18 35L-76 74M-18 35L48 42L80 95M-18 0L-72 20M-18 0L45 -30"/>
 <path d="M-90 106q-20 12 -5 28h62q15 -16 -5 -28M48 106q-20 12 -5 28h62q15 -16 -5 -28"/>
</g>
<!-- eyes -->
<g transform="translate(800 245)" fill="none" stroke="#174F52" stroke-width="15" stroke-linecap="round" stroke-linejoin="round">
 <path d="M-105 0Q0 -105 105 0Q0 105 -105 0Z" fill="#DCEBE7"/>
 <circle cx="0" cy="0" r="42" fill="#E98250" stroke="none"/><circle cx="0" cy="0" r="18" fill="#253238" stroke="none"/>
</g>
<!-- face asymmetry -->
<g transform="translate(1330 245)" fill="none" stroke="#174F52" stroke-width="14" stroke-linecap="round">
 <circle cx="0" cy="0" r="92" fill="#F1D0B6"/>
 <path d="M-42 -22q18 -13 36 0M15 -18q18 -3 34 11" />
 <path d="M-28 43Q4 19 38 52" stroke="#E98250" stroke-width="17"/>
 <path d="M0 -90V90" stroke="#174F52" opacity=".15" stroke-dasharray="9 14"/>
</g>
<!-- phone/emergency call -->
<g transform="translate(535 680)" stroke="#174F52" stroke-width="17" stroke-linejoin="round">
 <rect x="-67" y="-110" width="134" height="220" rx="24" fill="#DCEBE7"/>
 <rect x="-42" y="-78" width="84" height="125" rx="8" fill="#FFFDF8" stroke-width="8"/>
 <path d="M-23 8q30 -45 58 0M-18 28q18 17 36 0" fill="none" stroke="#E98250" stroke-width="12" stroke-linecap="round"/>
 <circle cx="0" cy="80" r="9" fill="#174F52" stroke="none"/>
</g>
<!-- clock/last-known-well -->
<g transform="translate(1065 680)" fill="none" stroke="#174F52" stroke-width="16" stroke-linecap="round">
 <circle cx="0" cy="0" r="100" fill="#DCEBE7"/>
 <path d="M0 -65V5L54 38" stroke="#E98250" stroke-width="22"/>
 <path d="M0 -132V-111M0 111V132M-132 0H-111M111 0H132" stroke-width="10"/>
 <circle cx="0" cy="0" r="12" fill="#174F52" stroke="none"/>
</g>
</svg>"""

def render(svg: str, path: Path, fmt: str):
    png = cairosvg.svg2png(bytestring=svg.encode("utf-8"), output_width=1600, output_height=900)
    image = Image.open(io.BytesIO(png)).convert("RGB")
    if fmt == "webp":
        image.save(path, "WEBP", quality=88, method=6)
    else:
        image = image.resize((1200, 630), Image.Resampling.LANCZOS)
        image.save(path, "JPEG", quality=88, optimize=True, progressive=True)

def update_sitemap():
    sitemap = ROOT / "sitemap.xml"
    source = sitemap.read_text(encoding="utf-8")
    entries = [
        (f"{SLUG}", f"{SLUG}-social.jpg", "Stroke warning signs and B.E. F.A.S.T. emergency response in Bangladesh"),
        (f"{SLUG}-bangla", f"{SLUG}-social-bn.jpg", "স্ট্রোকের লক্ষণ ও বাংলাদেশে জরুরি করণীয়"),
    ]
    for suffix, image, title in entries:
        url = f"https://sayedulabrar.site/health-tips/{suffix}/"
        if f"<loc>{url}</loc>" in source:
            continue
        block = (
            f"  <url><loc>{url}</loc><lastmod>2026-12-20</lastmod>"
            f"<image:image><image:loc>https://sayedulabrar.site/assets/img/health/{SLUG}/{image}</image:loc>"
            f"<image:title>{title}</image:title></image:image></url>"
        )
        source = source.replace("</urlset>", block + "\\n</urlset>")
    sitemap.write_text(source, encoding="utf-8")

def main():
    render(COVER, OUT / "stroke-warning-signs-cover.webp", "webp")
    render(COVER, OUT / "stroke-warning-signs-cover-bn.webp", "webp")
    render(TAKEAWAYS, OUT / "stroke-warning-signs-key-takeaways.webp", "webp")
    render(TAKEAWAYS, OUT / "stroke-warning-signs-key-takeaways-bn.webp", "webp")
    render(COVER, OUT / f"{SLUG}-social.jpg", "jpg")
    render(COVER, OUT / f"{SLUG}-social-bn.jpg", "jpg")
    update_sitemap()
    print("Generated six 1600x900 / 1200x630 text-free article image assets and reserved both sitemap URLs.")

if __name__ == "__main__":
    main()
