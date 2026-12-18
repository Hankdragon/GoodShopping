#!/usr/bin/env python3
"""改完 links.json 後執行：python3 build.py
產生每個商品的獨立網頁 item/<id>/、分享卡片 images/og/、sitemap.xml。"""
import json, hashlib, html, os, re, shutil, datetime, pathlib

SITE = "https://hankdragon.github.io/GoodShopping/"
SITE_NAME = "小電鋪 Good Shopping"
ROOT = pathlib.Path(__file__).resolve().parent
data = json.loads((ROOT / "links.json").read_text(encoding="utf-8"))
items = [dict(i, id=str(i.get("id") or n + 1)) for n, i in enumerate(data.get("items", []))]
template = (ROOT / "index.html").read_text(encoding="utf-8")
STORE = {"shopee": ("蝦皮", "#ee4d2d"), "seven": ("7-11 賣貨便", "#00824b"), "web": ("介紹頁", "#3b4a6b")}
e = lambda s: html.escape(str(s), quote=True)

def desc_of(i):
    lines = [str(t).lstrip("!").strip() for t in (i.get("details") or [])]
    base = i.get("note") or next((t for t in lines if t), "") or i["name"]
    pre = "即將推出｜" if i.get("status") == "coming" else (f"{i['price']}｜" if i.get("price") else "")
    if i.get("soldout"): pre += "目前售完｜"
    d = pre + base
    return d if len(d) <= 150 else d[:149] + "…"

def links_of(i):
    return [{"store": i["store"], "url": i["url"]}] + [l for l in (i.get("also") or []) if l.get("store") and l.get("url")]

# ---------- share cards (1200×630) ----------
OG_DIR = ROOT / "images" / "og"; OG_DIR.mkdir(parents=True, exist_ok=True)
ICON = (ROOT / "images" / "logo-icon.svg").as_uri()
CARD = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
html,body{margin:0}body{width:1200px;height:630px;background:#0b1020;position:relative;overflow:hidden;font-family:"Noto Sans CJK TC",sans-serif;color:#fff}
.tr{position:absolute;inset:0}
.pic{position:absolute;left:64px;top:64px;width:502px;height:502px;border-radius:36px;background:#fff;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.pic img{width:100%;height:100%;object-fit:contain}
.pic .sold{position:absolute;inset:0;background:rgba(255,255,255,.35)}
.col{position:absolute;left:622px;right:64px;top:64px;bottom:64px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:14px}.brand img{width:58px;height:58px}
.brand b{display:flex;align-items:center;font-size:30px;font-weight:900;letter-spacing:1px}.brand b svg{width:22px;height:30px;margin:0 2px}
.brand span{display:block;font-family:"DejaVu Sans",sans-serif;font-size:16px;font-weight:700;margin-top:2px}.brand span em{color:#FFD60A;font-style:normal}
.name{margin-top:auto;font-size:44px;font-weight:900;line-height:1.32;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.price{margin-top:22px;white-space:nowrap;font-size:58px;font-weight:900;color:#FFD60A;font-family:"DejaVu Sans","Noto Sans CJK TC",sans-serif;letter-spacing:-1px}
.price.long{font-size:46px}.price.muted{color:#aab1c9;font-size:40px}
.tags{display:flex;gap:10px;margin-top:22px;flex-wrap:wrap}
.tag{padding:8px 18px;border-radius:999px;font-size:24px;font-weight:700}
</style></head><body>
<svg class="tr" viewBox="0 0 1200 630" fill="none" stroke="#FFD60A" stroke-opacity=".18" stroke-width="4"><path d="M1200 40H1120L1085 75H1050"/><circle cx="1036" cy="75" r="13"/></svg>
<div class="pic"><img src="{img}">{soldlayer}</div>
<div class="col">
 <div class="brand"><img src="{icon}"><div><b>小<svg viewBox="0 0 24 24"><path fill="#FFD60A" d="M14.5 1 L4 13.5 H11 L9.5 23 L20.5 9.5 H13.5 Z"/></svg>鋪</b><span><em>Good</em>Shopping</span></div></div>
 <div class="name">{name}</div>
 <div class="price{pmuted}">{price}</div>
 <div class="tags">{tags}</div>
</div></body></html>"""

def card_html(i):
    img = (ROOT / i["image"]).as_uri() if i.get("image") and (ROOT / i["image"]).exists() else ICON
    tags = "".join(f'<span class="tag" style="background:{STORE.get(l["store"], (l["store"], "#3b4a6b"))[1]}">{e(STORE.get(l["store"], (l["store"],))[0])}</span>' for l in links_of(i))
    if i.get("soldout"): tags += '<span class="tag" style="background:#3a4160">目前售完</span>'
    if i.get("status") == "coming": price, muted = "即將推出", ""
    elif i.get("price"): price, muted = i["price"], ""
    else: price, muted = "價格請見平台", " muted"
    if len(price) > 9 and not muted: muted = " long"
    return (CARD.replace("{img}", e(img)).replace("{icon}", ICON).replace("{name}", e(i["name"]))
            .replace("{price}", e(price)).replace("{pmuted}", muted).replace("{tags}", tags)
            .replace("{soldlayer}", '<div class="sold"></div>' if i.get("soldout") else ""))

def card_key(i):
    h = hashlib.sha1(card_html(i).encode())
    if i.get("image") and (ROOT / i["image"]).exists(): h.update((ROOT / i["image"]).read_bytes())
    h.update((ROOT / "images" / "logo-icon.svg").read_bytes())
    return h.hexdigest()[:8]

want = {i["id"]: f'{i["id"]}-{card_key(i)}.jpg' for i in items}
todo = [i for i in items if not (OG_DIR / want[i["id"]]).exists()]
if todo:
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
        for i in todo:
            tmp = ROOT / ".og-tmp.html"; tmp.write_text(card_html(i), encoding="utf-8")
            pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle")
            pg.screenshot(path=str(OG_DIR / want[i["id"]]), type="jpeg", quality=88)
            tmp.unlink(); print("card:", want[i["id"]])
        b.close()
for f in OG_DIR.glob("*.jpg"):
    if f.name not in want.values(): f.unlink(); print("removed old card:", f.name)

# ---------- item pages ----------
def sub(pattern, repl, s):
    out, n = re.subn(pattern, lambda m: repl, s, count=1)
    assert n == 1, pattern
    return out

ITEM_DIR = ROOT / "item"
if ITEM_DIR.exists(): shutil.rmtree(ITEM_DIR)
for i in items:
    url = f'{SITE}item/{i["id"]}/'
    title = f'{i["name"]}｜{SITE_NAME}'
    desc = desc_of(i)
    og = f'{SITE}images/og/{want[i["id"]]}'
    price = (re.search(r"[\d.]+", str(i.get("price") or "")) or [None])[0]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": i["name"], "url": url,
          "description": " ".join(str(t).lstrip("!").strip() for t in (i.get("details") or [i.get("note", "")])),
          "image": SITE + i["image"] if i.get("image") else None, "category": i.get("category")}
    if price and i.get("status") != "coming":
        ld["offers"] = [{"@type": "Offer", "price": price, "priceCurrency": "TWD", "url": l["url"],
                         "availability": "https://schema.org/" + ("OutOfStock" if i.get("soldout") else "InStock")} for l in links_of(i)]
    ld = {k: v for k, v in ld.items() if v}
    s = template
    s = sub(r'<html lang="zh-Hant">', f'<html lang="zh-Hant" data-item="{e(i["id"])}">', s)
    s = sub(r'<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="../../">', s)
    s = sub(r'<title>[^<]*</title>', f'<title>{e(title)}</title>', s)
    s = sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{e(desc)}">', s)
    s = sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{e(url)}">', s)
    s = sub(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="product">', s)
    s = sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{e(i["name"])}">', s)
    s = sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{e(desc)}">', s)
    s = sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{e(url)}">', s)
    s = sub(r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{e(og)}">', s)
    s = sub(r'<meta property="og:image:alt" content="[^"]*">', f'<meta property="og:image:alt" content="{e(i["name"])}">', s)
    s = sub(r'<meta name="twitter:image" content="[^"]*">', f'<meta name="twitter:image" content="{e(og)}">', s)
    s = sub(r'</head>', '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + '</script>\n</head>', s)
    d = ITEM_DIR / i["id"]; d.mkdir(parents=True)
    (d / "index.html").write_text(s, encoding="utf-8")
print(f"item pages: {len(items)}")

# ---------- sitemap ----------
today = datetime.date.today().isoformat()
urls = [SITE] + [f'{SITE}item/{i["id"]}/' for i in items]
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{e(u)}</loc><lastmod>{today}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
print("sitemap:", len(urls), "urls")
