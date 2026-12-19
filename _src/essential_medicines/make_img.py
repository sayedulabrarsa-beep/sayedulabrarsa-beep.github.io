"""Cover + social images for the Essential Medicines article (code-drawn, Universal Medical Editorial Palette)."""
import asyncio, pathlib
from playwright.async_api import async_playwright
OUT = pathlib.Path(__file__).resolve().parents[2] / "assets/img/blog/essential-medicines"
def html(lang):
    en = lang == "en"
    kicker = "PHARMA BLOG · REGULATION & POLICY" if en else "PHARMA BLOG · নীতি ও নিয়ন্ত্রণ"
    head1 = "Essential" if en else "অত্যাবশ্যকীয়"
    head2 = "Medicines" if en else "ওষুধ"
    sub = "The WHO Model List and how Bangladesh uses essential drug lists" if en else "WHO Model List ও বাংলাদেশে essential drug list-এর ব্যবহার"
    by = "Sayedul Abrar" if en else "সাইয়্যেদুল আবরার"
    chips = ["WHO 24th list · 2025", "National Drug Policy 2016"] if en else ["WHO ২৪তম তালিকা · ২০২৫", "National Drug Policy ২০১৬"]
    ff = "Poppins, 'Inter', sans-serif" if en else "'FreeSans','Noto Sans Bengali',sans-serif"
    return f"""<html><body style="margin:0"><div style="width:1200px;height:630px;background:#F7F1E6;position:relative;overflow:hidden;font-family:{ff}">
<div style="position:absolute;right:-90px;top:-90px;width:560px;height:560px;border-radius:50%;background:#DCEBE7"></div>
<div style="position:absolute;right:70px;top:110px;width:230px;height:430px;transform:rotate(24deg);border-radius:115px;background:linear-gradient(90deg,#174F52 50%,#E98250 50%);box-shadow:0 18px 40px rgba(23,79,82,.25)"></div>
<div style="position:absolute;right:360px;top:330px;width:150px;height:150px;border-radius:50%;background:#fff;border:10px solid #D8A84E;box-shadow:0 12px 30px rgba(0,0,0,.12)"></div>
<div style="position:absolute;left:70px;top:70px;color:#526D82;font-size:24px;font-weight:700;letter-spacing:2px">{kicker}</div>
<div style="position:absolute;left:70px;top:130px;width:640px;color:#174F52;font-size:{86 if en else 78}px;font-weight:800;line-height:1.1">{head1}<br><span style="color:#E98250">{head2}</span></div>
<div style="position:absolute;left:70px;top:380px;width:600px;color:#253238;font-size:{32 if en else 30}px;line-height:1.4">{sub}</div>
<div style="position:absolute;left:70px;bottom:60px;display:flex;gap:14px;align-items:center">
<span style="background:#174F52;color:#fff;padding:10px 22px;border-radius:999px;font-size:24px">{by}</span>
<span style="background:#DCEBE7;color:#174F52;padding:10px 20px;border-radius:999px;font-size:22px">{chips[0]}</span>
<span style="background:#fff;color:#526D82;padding:10px 20px;border-radius:999px;font-size:22px;border:2px solid #DCEBE7">{chips[1]}</span></div>
</div></body></html>"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang in ("en", "bn"):
            pg = await b.new_page(viewport={"width":1200,"height":630}, device_scale_factor=1)
            await pg.set_content(html(lang)); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT/f"em-social-{lang}.jpg"), type="jpeg", quality=88)
            pg2 = await b.new_page(viewport={"width":1200,"height":630}, device_scale_factor=1.3333)
            await pg2.set_content(html(lang)); await pg2.wait_for_timeout(400)
            await pg2.screenshot(path=str(OUT/f"em-cover-{lang}.png"))
        await b.close()
asyncio.run(main())
from PIL import Image
for lang in ("en","bn"):
    im = Image.open(OUT/f"em-cover-{lang}.png").convert("RGB").resize((1600,840))
    c = Image.new("RGB",(1600,900),"#F7F1E6"); c.paste(im,(0,30)); c.save(OUT/f"em-cover-{lang}.webp","WEBP",quality=82)
    (OUT/f"em-cover-{lang}.png").unlink()
    im.resize((750,394)).save(OUT/f"em-card-{lang}-w750.webp","WEBP",quality=82)
print("ok")
