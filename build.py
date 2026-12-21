"""THE APPS' PAGES (lesyhau.github.io): a page for each of Truc Ca and Truc Tune, in English and Vietnamese, laid out as Proxyma's
site is - a header, a hero with its download, a picture of the app, what it does, three facts - in the apps' own look:
VS Code's plain dark gray, white words, amber for what is set, Chakra Petch for words and Space Grotesk for figures.
Truc Ca's terms and privacy policy are converted from its private repository's approved texts, never written here.

    python build.py trucca=<Truc Ca's legal/> [tructune=<Truc Tune's legal/>]   e.g. trucca=D:/Work/trucca_workspace/trucca/legal

Writes every .html; the pictures, icons and fonts are files of this repository. Needs the `markdown` package.
"""
import html
import os
import sys

import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
CONTACT = "electronic.dog@outlook.com"
YEAR = 2026

# Lucide's outlines (ISC), drawn at 18 px in amber.
ICONS = {
    "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>',
    "timer": '<line x1="10" x2="14" y1="2" y2="2"/><line x1="12" x2="15" y1="14" y2="11"/><circle cx="12" cy="14" r="8"/>',
    "layers": '<path d="m12 2 9 5-9 5-9-5 9-5Z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>',
    "music": '<path d="M9 18V5l12-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="18" cy="16" r="3"/>',
    "image": '<rect width="18" height="18" x="3" y="3" rx="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.1-3.1a2 2 0 0 0-2.8 0L6 21"/>',
    "edit": '<path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/>',
    "upload": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" x2="12" y1="3" y2="15"/>',
    "tuner": '<path d="M12 3v3"/><path d="M5.6 5.6l2.1 2.1"/><path d="M18.4 5.6l-2.1 2.1"/><path d="M12 13l3-4"/><circle cx="12" cy="14" r="2"/><path d="M4 17a8 8 0 0 1 16 0"/>',
    "sliders": '<line x1="4" x2="4" y1="21" y2="14"/><line x1="4" x2="4" y1="10" y2="3"/><line x1="12" x2="12" y1="21" y2="12"/><line x1="12" x2="12" y1="8" y2="3"/><line x1="20" x2="20" y1="21" y2="16"/><line x1="20" x2="20" y1="12" y2="3"/><line x1="1" x2="7" y1="14" y2="14"/><line x1="9" x2="15" y1="8" y2="8"/><line x1="17" x2="23" y1="16" y2="16"/>',
    "align": '<path d="M3 6h12"/><path d="M9 12h12"/><path d="M3 18h12"/>',
    "files": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
}

APPS = {
    "trucca": {
        "name": "Trúc Ca",
        "releases": "https://github.com/lesyhau/trucca-releases/releases/latest",
        "issues": "https://github.com/lesyhau/trucca-releases/issues",
        "legal": True,
        "shot": ("screenshot.png", 1440, 342),
        "en": {
            "title": ["Your songs,", "as karaoke videos."],
            "lead": ("Give it a song's recording and its lyrics, with a flute sheet or the notes if you have them. Trúc Ca times every "
                     "word to the singing, lays the lines out on a template, and makes the video in five tones."),
            "needs": "Windows 10 and 11, 64-bit. No account.",
            "shot": "The editor: the singing, its notes, and every word timed to it.",
            "features": [("timer", "Every word timed to the singing"), ("layers", "Five tones from one song"),
                         ("music", "Flute notes over the lyrics, when you have them"), ("edit", "An editor to check and fix the timing"),
                         ("image", "Templates you edit on the picture"), ("upload", "Export the videos, or upload them to YouTube")],
            "facts": [("5 tones", "From one recording"), ("Yours", "Made on your own computer"), ("Free", "During early access")],
        },
        "vi": {
            "title": ["Bài hát của bạn,", "thành video karaoke."],
            "lead": ("Đưa vào bản thu của bài hát và lời bài hát, cùng bản cảm âm hoặc nốt nhạc nếu bạn có. Trúc Ca căn từng chữ theo "
                     "tiếng hát, xếp các dòng lên một mẫu video và làm video ở năm tông."),
            "needs": "Windows 10 và 11, 64-bit. Không cần tài khoản.",
            "shot": "Trình chỉnh sửa: tiếng hát, nốt nhạc của nó, và từng chữ được căn theo.",
            "features": [("timer", "Từng chữ được căn theo tiếng hát"), ("layers", "Năm tông từ một bài hát"),
                         ("music", "Nốt sáo trên lời, khi bạn có"), ("edit", "Trình chỉnh sửa để kiểm tra và sửa thời gian"),
                         ("image", "Mẫu video chỉnh ngay trên hình"), ("upload", "Xuất video, hoặc tải lên YouTube")],
            "facts": [("5 tông", "Từ một bản thu"), ("Của bạn", "Làm ngay trên máy của bạn"), ("Miễn phí", "Trong giai đoạn dùng sớm")],
        },
    },
    "tructune": {
        "name": "Trúc Tune",
        "releases": "https://github.com/lesyhau/tructune-releases/releases/latest",
        "issues": "https://github.com/lesyhau/tructune-releases/issues",
        "legal": False,
        "shot": ("screenshot.png", 1440, 810),
        "en": {
            "title": ["Record your flute.", "Sound like a record."],
            "lead": ("Trúc Tune records your flute and the music your computer plays, at the same time, with the sound of the flute "
                     "set on one panel."),
            "needs": "Windows 10 and 11, 64-bit. A microphone and headphones.",
            "shot": "The front panel: the sound of the flute, set while you play.",
            "features": [("mic", "Your flute and the backing track, recorded together"), ("music", "Presets for sáo trúc, dizi and xiao"),
                         ("tuner", "A tuner, and pitch correction"), ("sliders", "EQ, two compressors, reverb and delay"),
                         ("align", "The two tracks lined up, measured by your microphone"), ("files", "Every take kept; export WAV")],
            "facts": [("3 flutes", "Sáo trúc, dizi, xiao"), ("Yours", "Recorded on your own computer"), ("Free", "During early access")],
        },
        "vi": {
            "title": ["Thu tiếng sáo.", "Hay như trong đĩa."],
            "lead": "Trúc Tune thu tiếng sáo cùng lúc với nhạc đang phát trên máy tính, và chỉnh tiếng sáo trên một bảng điều khiển.",
            "needs": "Windows 10 và 11, 64-bit. Một micro và tai nghe.",
            "shot": "Bảng điều khiển: chỉnh tiếng sáo ngay khi bạn thổi.",
            "features": [("mic", "Tiếng sáo và nhạc nền, thu cùng lúc"), ("music", "Âm sắc sẵn cho sáo trúc, sáo dizi và tiêu"),
                         ("tuner", "Đo cao độ và chỉnh cao độ"), ("sliders", "Cân bằng tần số, hai bộ nén, tiếng vang và tiếng vọng"),
                         ("align", "Hai bản thu khớp nhau, đo bằng micro của bạn"), ("files", "Giữ lại mọi bản thu; xuất WAV")],
            "facts": [("3 loại sáo", "Sáo trúc, dizi, tiêu"), ("Của bạn", "Thu ngay trên máy của bạn"), ("Miễn phí", "Trong giai đoạn dùng sớm")],
        },
    },
}

WORDS = {
    "en": {"other": "vi", "other_name": "Tiếng Việt", "download": "Download for Windows", "notes": "Release notes",
           "privacy": "Privacy Policy", "terms": "Terms of Use", "problem": "Report a problem", "contact": "Contact",
           "apps": "Apps", "home_title": "Trúc", "home_lead": "Windows apps for making music: karaoke videos from your songs, and your flute recorded well. Free during early access.",
           "open": "See more", "overview": "Overview", "support": "Support",
           "made": "Trúc apps are made by Le Sy Hau, an individual software developer in Vietnam."},
    "vi": {"other": "en", "other_name": "English", "download": "Tải cho Windows", "notes": "Ghi chú phát hành",
           "privacy": "Chính sách quyền riêng tư", "terms": "Điều khoản sử dụng", "problem": "Báo lỗi", "contact": "Liên hệ",
           "apps": "Ứng dụng", "home_title": "Trúc", "home_lead": "Ứng dụng Windows để làm nhạc: video karaoke từ bài hát của bạn, và tiếng sáo được thu thật hay. Miễn phí trong giai đoạn dùng sớm.",
           "open": "Xem thêm", "overview": "Giới thiệu", "support": "Hỗ trợ",
           "made": "Các ứng dụng Trúc do Le Sy Hau, nhà phát triển phần mềm cá nhân tại Việt Nam, thực hiện."},
}


def root(lang):
    return "/" if lang == "en" else "/vi/"


def app_root(app, lang):
    return f"/{app}/" if lang == "en" else f"/{app}/vi/"


def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


def frame(lang, title, body, here_en, here_vi, brand=None, download=None, description=""):
    """`here_en`/`here_vi`: this page's address in each language, for the language switch."""
    w = WORDS[lang]
    other_href = here_vi if lang == "en" else here_en
    if brand:
        key, app = brand
        mark = f'<a class="brand" href="{app_root(key, lang)}"><img src="/{key}/icon.png" alt="" width="28" height="28">{app["name"]}</a>'
    else:
        mark = f'<a class="brand" href="{root(lang)}">Trúc</a>'
    action = f'<a class="button" href="{download}">{w["download"]}</a>' if download else ""
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(description)}">
<link rel="icon" href="{f'/{brand[0]}/icon.png' if brand else '/trucca/icon.png'}"><link rel="stylesheet" href="/assets/site.css">
<link rel="alternate" hreflang="{w['other']}" href="{other_href}"></head>
<body><header class="bar"><div class="wrap">{mark}<nav><a href="{other_href}" hreflang="{w['other']}">{w['other_name']}</a>{action}</nav></div></header>
<main class="wrap">{body}</main>
<footer class="wrap">{footer(lang, other_href)}</footer></body></html>
"""


def footer(lang, here_other):
    """Proxyma's footer, for these apps: the name at the left, a column of links for each app and one for support at the
    right; under a line, who makes them at the left and the language at the right. The same on every page."""
    w = WORDS[lang]
    cols = []
    for k, a in APPS.items():
        links = [(app_root(k, lang), w["overview"]), (a["releases"], w["download"]), (a["releases"], w["notes"]), (a["issues"], w["problem"])]
        if a["legal"]:
            links += [(f"{app_root(k, lang)}privacy/", w["privacy"]), (f"{app_root(k, lang)}terms/", w["terms"])]
        cols.append((a["name"], links))
    cols.append((w["support"], [(f"mailto:{CONTACT}", CONTACT)]))
    columns = "".join(f'<div><h2>{html.escape(t)}</h2><ul>{"".join(f"<li><a href={chr(34)}{h}{chr(34)}>{html.escape(x)}</a></li>" for h, x in links)}</ul></div>'
                      for t, links in cols)
    return (f'<div class="foot-top"><a class="brand" href="{root(lang)}">Trúc</a><div class="cols">{columns}</div></div>'
            f'<div class="foot-bottom"><p>{w["made"]}<br>&copy; {YEAR} Le Sy Hau</p>'
            f'<a href="{here_other}" hreflang="{w["other"]}">{w["other_name"]}</a></div>')


def app_page(key, lang):
    app, t, w = APPS[key], APPS[key][lang], WORDS[lang]
    file, width, height = app["shot"]
    features = "".join(f"<li>{icon(i)}<span>{html.escape(s)}</span></li>" for i, s in t["features"])
    facts = "".join(f'<div><b>{html.escape(n)}</b><span>{html.escape(s)}</span></div>' for n, s in t["facts"])
    body = f"""<section class="hero"><div class="copy">
<h1>{html.escape(t['title'][0])}<br>{html.escape(t['title'][1])}</h1>
<p class="lead">{html.escape(t['lead'])}</p>
<p class="actions"><a class="button big" href="{app['releases']}">{w['download']}</a><a class="link" href="{app['releases']}">{w['notes']}</a></p>
<p class="needs">{html.escape(t['needs'])}</p></div>
<ul class="features">{features}</ul></section>
<figure class="shot"><img src="/{key}/{file}" width="{width}" height="{height}" alt="{html.escape(t['shot'])}"><figcaption>{html.escape(t['shot'])}</figcaption></figure>
<section class="facts">{facts}</section>"""
    title = f"{app['name']} - {t['title'][0]} {t['title'][1]}"
    return frame(lang, title, body, app_root(key, "en"), app_root(key, "vi"), brand=(key, app), download=app["releases"], description=t["lead"])


def home_page(lang):
    """Each app as its own column, no card around it (the maintainer, 2026-12-21): its big icon, title, subtitle and
    description, then Download and See more - lined up across the columns whatever each description's length."""
    w = WORDS[lang]
    apps = "".join(
        f'<article class="app"><img src="/{k}/icon.png" alt="" width="96" height="96"><h2>{a["name"]}</h2>'
        f'<p class="sub">{html.escape(a[lang]["title"][0] + " " + a[lang]["title"][1])}</p>'
        f'<p class="what">{html.escape(a[lang]["lead"])}</p>'
        f'<p class="actions"><a class="button big" href="{a["releases"]}">{w["download"]}</a>'
        f'<a class="button big second" href="{app_root(k, lang)}">{w["open"]}</a></p></article>'
        for k, a in APPS.items())
    body = f'<section class="intro"><h1>{w["home_title"]}</h1><p class="lead">{w["home_lead"]}</p></section><section class="apps">{apps}</section>'
    return frame(lang, w["home_title"], body, "/", "/vi/", description=w["home_lead"])


def legal_page(key, lang, name, folder):
    app = APPS[key]
    text = open(os.path.join(folder, f"{name}.{lang}.md"), encoding="utf-8").read()
    # A list straight under its paragraph, as the texts write it: Python-Markdown wants a blank line before it.
    lines = text.split("\n")
    for i in range(len(lines) - 1, 0, -1):
        if lines[i].startswith("- ") and lines[i - 1].strip() and not lines[i - 1].startswith("- "):
            lines.insert(i, "")
    body = f'<article class="doc">{markdown.markdown(chr(10).join(lines))}</article>'
    title = text.splitlines()[0].lstrip("# ").strip()
    return frame(lang, title, body, f"/{key}/{name}/", f"/{key}/vi/{name}/", brand=(key, app), download=app["releases"])


def write(rel, content):
    path = os.path.join(HERE, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)


def main(legal):
    """`legal`: each app's legal/ folder by its key; an app given none has no legal pages and no links to them."""
    for key in APPS:
        APPS[key]["legal"] = key in legal
    for lang in ("en", "vi"):
        write(("" if lang == "en" else "vi/") + "index.html", home_page(lang))
        for key, app in APPS.items():
            base = key + ("/" if lang == "en" else "/vi/")
            write(base + "index.html", app_page(key, lang))
            if app["legal"]:
                for name in ("privacy", "terms"):
                    write(base + f"{name}/index.html", legal_page(key, lang, name, legal[key]))
    print("written")


if __name__ == "__main__":
    # python build.py trucca=<its legal/> [tructune=<its legal/>]
    main(dict(arg.split("=", 1) for arg in sys.argv[1:]))
