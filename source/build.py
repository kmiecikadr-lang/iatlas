#!/usr/bin/env python3
"""Generuje statyczną stronę iatlas.pl (PL + EN) do katalogu dist/."""
import os, shutil, html, re
import config as C
from legal import PRIVACY, TERMS, COOKIES

DIST = os.path.join(os.path.dirname(__file__), "dist")
LANGS = ["pl", "en"]
TODO = {"pl": "[DO UZUPEŁNIENIA]", "en": "[TO BE COMPLETED]"}
missing = set()

# --- adresy stron -------------------------------------------------
URL = {
 "pl": {"home": "/", "privacy": "/prywatnosc.html", "terms": "/regulamin.html", "cookies": "/cookies.html"},
 "en": {"home": "/en/", "privacy": "/en/privacy.html", "terms": "/en/terms.html", "cookies": "/en/cookies.html"},
}
LABEL = {
 "pl": {"privacy": "Polityka prywatności", "terms": "Regulamin", "cookies": "Cookies"},
 "en": {"privacy": "Privacy", "terms": "Terms", "cookies": "Cookies"},
}

def todo(val, lang, name):
    if val.strip():
        return html.escape(val)
    missing.add(name)
    return f'<mark class="todo">{TODO[lang]}</mark>'

def mail_href(lang):
    return f"mailto:{C.CONTACT_EMAIL}" if C.CONTACT_EMAIL.strip() else "#contact"

def fill(text, lang, page=None):
    nip = ""
    if C.OPERATOR_TAX_ID.strip():
        nip = (", NIP: " if lang == "pl" else ", Tax ID (NIP): ") + html.escape(C.OPERATOR_TAX_ID)
    mail = (f'<a href="mailto:{html.escape(C.CONTACT_EMAIL)}">{html.escape(C.CONTACT_EMAIL)}</a>'
            if C.CONTACT_EMAIL.strip() else todo("", lang, "CONTACT_EMAIL"))
    return (text.replace("{OP}", todo(C.OPERATOR_NAME, lang, "OPERATOR_NAME"))
                .replace("{ADDR}", todo(C.OPERATOR_ADDRESS, lang, "OPERATOR_ADDRESS"))
                .replace("{NIP_PL}", nip).replace("{NIP_EN}", nip)
                .replace("{MAIL}", mail)
                .replace("{DATE}", C.UPDATED[lang])
                .replace("{COOKIES_URL}", URL[lang]["cookies"])
                .replace("{PRIVACY_URL}", URL[lang]["privacy"]))

# --- CSS (zewnętrzny plik, bo CSP zabrania inline) ---------------------
CSS = """
:root{--bg:#0a0a0a;--bg2:#111412;--card:#141816;--line:#242a26;--text:#f4f5f4;--mute:#9aa39d;--accent:#22c55e;--accent2:#16a34a;--warn:#facc15}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--bg);color:var(--text);font:400 17px/1.65 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;min-height:100vh;display:flex;flex-direction:column}
a{color:var(--accent);text-underline-offset:3px}
a:hover{color:#4ade80}
:focus-visible{outline:3px solid var(--accent);outline-offset:3px;border-radius:4px}
.skip{position:absolute;left:-999px;top:8px;background:var(--accent);color:#04130a;padding:10px 16px;border-radius:8px;z-index:20;font-weight:700}
.skip:focus{left:12px}
.wrap{width:100%;max-width:1080px;margin:0 auto;padding:0 20px}
header.top{position:sticky;top:0;z-index:10;background:rgba(10,10,10,.88);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;height:64px}
.logo{font-weight:900;font-size:26px;letter-spacing:-.5px;color:var(--text);text-decoration:none;text-transform:none}
.logo b{color:var(--accent)}
nav.main{display:flex;align-items:center;gap:6px}
nav.main a{color:var(--text);text-decoration:none;font-size:15px;padding:8px 12px;border-radius:8px}
nav.main a:hover{background:var(--card)}
nav.main a.lang{border:1px solid var(--line);font-weight:700;font-size:13px;letter-spacing:.5px}
.hide-m{display:inline-block}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;background:var(--accent);color:#04130a;font-weight:800;font-size:17px;padding:15px 26px;border-radius:12px;text-decoration:none;border:0;min-height:48px}
.btn:hover{background:#4ade80;color:#04130a}
.btn.ghost{background:transparent;color:var(--text);border:1px solid #39413c}
.btn.ghost:hover{background:var(--card);color:var(--text)}
.pill{display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:700;letter-spacing:1.2px;text-transform:uppercase;color:var(--accent)}
.pill::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--accent)}
.hero{position:relative;overflow:hidden;padding:72px 0 56px}
.hero::before{content:"";position:absolute;right:-180px;top:-120px;width:620px;height:620px;background:radial-gradient(circle,rgba(34,197,94,.22),transparent 65%);pointer-events:none}
.hero .grid{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center;position:relative}
h1{font-size:clamp(44px,8vw,84px);line-height:.98;font-weight:900;letter-spacing:-2px;margin:18px 0 22px}
h1 em{font-style:normal;color:var(--accent)}
.sub{font-size:19px;color:var(--mute);max-width:34em;margin-bottom:30px}
.cta{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.soon{display:inline-flex;align-items:center;gap:8px;padding:13px 18px;border:1px dashed #39413c;border-radius:12px;color:var(--mute);font-size:15px}
.stores{display:flex;flex-wrap:wrap;gap:10px}
.phone{justify-self:center;width:290px;border-radius:38px;padding:12px;background:#1b201d;border:1px solid #2c332f;box-shadow:0 30px 80px rgba(0,0,0,.6),0 0 0 1px rgba(34,197,94,.08)}
.screen{background:var(--bg);border-radius:28px;padding:20px 16px 18px;min-height:480px}
.screen small{color:var(--mute);font-size:12px;letter-spacing:1px;text-transform:uppercase}
.screen h3{font-size:24px;line-height:1.1;margin:4px 0 16px;letter-spacing:-.5px}
.row{display:flex;justify-content:space-between;align-items:center;gap:10px;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:13px 14px;margin-bottom:10px;font-size:15px}
.row span{color:var(--mute);font-size:13px;display:block}
.tick{flex:none;width:24px;height:24px;border-radius:50%;border:2px solid #39413c}
.tick.on{background:var(--accent);border-color:var(--accent);position:relative}
.tick.on::after{content:"";position:absolute;left:7px;top:3px;width:6px;height:11px;border:solid #04130a;border-width:0 3px 3px 0;transform:rotate(45deg)}
.bars{display:flex;align-items:flex-end;gap:6px;height:70px;margin-top:14px}
.bars i{flex:1;background:linear-gradient(var(--accent),var(--accent2));border-radius:4px 4px 0 0;opacity:.85}
.b1{height:30%}.b2{height:45%}.b3{height:38%}.b4{height:62%}.b5{height:55%}.b6{height:78%}.b7{height:92%}
.cap{text-align:center;color:var(--mute);font-size:12px;margin-top:12px}
section{padding:64px 0}
section.alt{background:var(--bg2);border-block:1px solid var(--line)}
h2{font-size:clamp(30px,5vw,46px);line-height:1.05;letter-spacing:-1px;font-weight:900;margin-bottom:12px}
.kicker{color:var(--mute);max-width:36em;margin-bottom:34px}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:26px}
.card .ic{width:46px;height:46px;border-radius:12px;background:rgba(34,197,94,.12);display:grid;place-items:center;margin-bottom:16px}
.card .ic svg{width:24px;height:24px;stroke:var(--accent);fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.card h3{font-size:21px;margin-bottom:6px}
.card p{color:var(--mute);font-size:16px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;counter-reset:s}
.step{border-top:2px solid var(--accent);padding-top:16px}
.step::before{counter-increment:s;content:"0" counter(s);display:block;font-size:14px;font-weight:800;color:var(--accent);letter-spacing:1px;margin-bottom:6px}
.step h3{font-size:21px;margin-bottom:4px}
.step p{color:var(--mute);font-size:16px}
details{border-bottom:1px solid var(--line);padding:18px 0}
summary{cursor:pointer;font-weight:700;font-size:18px;list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::after{content:"+";color:var(--accent);font-size:24px;line-height:1}
details[open] summary::after{content:"–"}
details p{color:var(--mute);margin-top:10px;max-width:46em}
.contact{text-align:center}
.contact p{color:var(--mute);margin:0 auto 22px;max-width:30em}
footer{margin-top:auto;border-top:1px solid var(--line);padding:34px 0;color:var(--mute);font-size:14px}
footer .cols{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px}
footer nav{display:flex;flex-wrap:wrap;gap:6px 20px}
footer a{color:var(--mute)}footer a:hover{color:var(--text)}
.disc{margin-top:16px;font-size:13px;max-width:60em}
.doc{padding:56px 0 72px}
.doc .wrap{max-width:820px}
.doc h1{font-size:clamp(36px,6vw,56px);letter-spacing:-1.5px;margin:0 0 14px}
.doc .lead{color:var(--mute);margin-bottom:28px;font-size:16px}
.doc h2{font-size:24px;letter-spacing:-.3px;margin:34px 0 10px}
.doc p,.doc li{color:#d3d8d5;font-size:16px;margin-bottom:10px}
.doc ul,.doc ol{padding-left:22px;margin-bottom:10px}
.doc table{width:100%;border-collapse:collapse;margin:14px 0;font-size:14.5px;display:block;overflow-x:auto}
.doc th,.doc td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
.doc th{background:var(--card)}
mark.todo{background:var(--warn);color:#111;padding:1px 6px;border-radius:4px;font-weight:700;font-size:.9em}
.nf{padding:120px 0;text-align:center}
@media(max-width:860px){
 .hero{padding:44px 0 36px}
 .hero .grid{grid-template-columns:1fr;gap:36px}
 .cards,.steps{grid-template-columns:1fr}
 .hide-m{display:none}
 section{padding:48px 0}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

ICONS = {
 "plan": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="17" rx="3"/><path d="M8 2v4M16 2v4M3 10h18M8 15h3"/></svg>',
 "atlas": '<svg viewBox="0 0 24 24"><path d="M6.5 6.5v11M17.5 6.5v11M3 9v6M21 9v6M6.5 12h11"/></svg>',
 "log": '<svg viewBox="0 0 24 24"><path d="M3 20h18M6 16V10M11 16V6M16 16v-4M21 16V8"/></svg>',
 "coach": '<svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/></svg>',
}

HOME = {
"pl": dict(
 title="iAtlas – Twój trening. Twój progres.",
 desc="iAtlas to aplikacja do planowania i zapisywania treningów: własny plan, atlas ćwiczeń z techniką, dziennik, wykresy i rekordy. Wkrótce na iOS i Android.",
 eyebrow="iAtlas · wersja testowa",
 h1="Twój trening.<br><em>Twój progres.</em>",
 sub="Zaplanuj trening, zapisuj każdą serię i bieg, patrz jak rosną Twoje wyniki. Wszystko w jednej aplikacji na telefon.",
 soon="Aplikacja już wkrótce w App Store i Google Play",
 write="Napisz do nas", login="Zaloguj się", signup="Zarejestruj się", trial="14 dni PREMIUM za darmo, bez karty",
 appstore="Pobierz z App Store", play="Pobierz z Google Play",
 phone_day="Dzisiaj", phone_title="Trening A – nogi", ex=[("Przysiad ze sztangą","4 × 8 · 80 kg",1),("Martwy ciąg rumuński","3 × 10 · 70 kg",1),("Wykroki z hantlami","3 × 12 · 20 kg",0)],
 sample="Przykładowy widok",
 f_h="Wszystko, czego potrzebujesz do treningu", f_k="Prosto, szybko, bez zbędnych kroków – tak, żeby więcej czasu zostawało na ćwiczenia.",
 feats=[("plan","Własny plan treningowy","Ułóż plan dzień po dniu: ćwiczenia, serie i powtórzenia. Trenuj według planu albo improwizuj."),
        ("atlas","Atlas ćwiczeń","Technika krok po kroku, najczęstsze błędy i filmy. Dodasz ćwiczenie do treningu jednym kliknięciem."),
        ("log","Dziennik i postępy","Kalendarz treningów, wykresy objętości, rekordy i pełna historia serii oraz biegów."),
        ("coach","Wsparcie trenera","Trener może zobaczyć Twoje postępy i pomóc, gdy utkniesz – to Ty decydujesz, z kim współpracujesz.")],
 s_h="Jak to działa", steps=[("Załóż konto","Wystarczy e-mail i hasło."),("Ułóż plan","Dodaj ćwiczenia, serie i powtórzenia."),("Trenuj i zapisuj","Notuj wyniki i obserwuj postępy tydzień po tygodniu.")],
 q_h="Najczęstsze pytania",
 faq=[("Ile to kosztuje?","Zaczynasz od 14 dni PREMIUM za darmo, bez podawania karty. Potem zostaje darmowe konto z atlasem ćwiczeń, a pełne plany, dziennik i AI są w płatnych pakietach. Ceny podamy przed startem sprzedaży i niczego nie pobierzemy bez Twojej wyraźnej zgody."),
      ("Na jakich urządzeniach działa?","Dziś w przeglądarce na telefonie i komputerze – możesz dodać ją do ekranu głównego jak aplikację. Wersje do App Store i Google Play są w przygotowaniu."),
      ("Czy moje dane są bezpieczne?","Połączenia są szyfrowane, hasła przechowujemy wyłącznie w postaci zaszyfrowanej, a dostęp do danych jest ograniczony. Nie sprzedajemy danych. Szczegóły w polityce prywatności."),
      ("Czy iAtlas zastępuje lekarza lub trenera?","Nie. To narzędzie do planowania i zapisywania treningów. Przed rozpoczęciem aktywności, zwłaszcza po kontuzji, skonsultuj się z lekarzem.")],
 c_h="Masz pytanie?", c_p="Napisz do nas – odpowiemy najszybciej, jak to możliwe.",
 disc="iAtlas nie jest wyrobem medycznym i nie zastępuje porady lekarza. Ćwiczysz na własną odpowiedzialność.",
 menu=[("#funkcje","Funkcje"),("#jak","Jak to działa"),("#faq","FAQ")], lang_btn="EN", skip="Przejdź do treści"),
"en": dict(
 title="iAtlas – Your training. Your progress.",
 desc="iAtlas is an app for planning and logging workouts: your own plan, an exercise atlas with technique, a training log, charts and records. Coming soon to iOS and Android.",
 eyebrow="iAtlas · early access",
 h1="Your training.<br><em>Your progress.</em>",
 sub="Plan your workouts, log every set and run, and watch your results grow. All in one mobile app.",
 soon="App coming soon to the App Store and Google Play",
 write="Contact us", login="Sign in", signup="Sign up", trial="14 days of PREMIUM free, no card",
 appstore="Download on the App Store", play="Get it on Google Play",
 phone_day="Today", phone_title="Workout A – legs", ex=[("Barbell squat","4 × 8 · 80 kg",1),("Romanian deadlift","3 × 10 · 70 kg",1),("Dumbbell lunges","3 × 12 · 20 kg",0)],
 sample="Sample view",
 f_h="Everything you need to train", f_k="Simple and fast, with no unnecessary steps – so more time goes into training.",
 feats=[("plan","Your own training plan","Build a plan day by day: exercises, sets and reps. Follow it or improvise."),
        ("atlas","Exercise atlas","Step-by-step technique, common mistakes and videos. Add an exercise to your workout in one tap."),
        ("log","Log and progress","Workout calendar, volume charts, records and the full history of every set and run."),
        ("coach","Trainer support","A trainer can see your progress and help when you get stuck – you decide who you work with.")],
 s_h="How it works", steps=[("Create an account","Just an email and a password."),("Build your plan","Add exercises, sets and reps."),("Train and log","Record results and watch progress week after week.")],
 q_h="Frequently asked questions",
 faq=[("How much does it cost?","You start with 14 days of PREMIUM for free, no card needed. After that you keep a free account with the exercise atlas, while full plans, the log and AI are in paid packages. We will publish prices before sales start and never charge you without your explicit consent."),
      ("Which devices does it run on?","Today in the browser on your phone and computer – you can add it to your home screen like an app. App Store and Google Play versions are in the works."),
      ("Is my data safe?","Connections are encrypted, passwords are stored only in hashed form, and data access is restricted. We do not sell your data. See the privacy policy for details."),
      ("Does iAtlas replace a doctor or a trainer?","No. It is a tool for planning and logging workouts. Before starting physical activity, especially after an injury, consult a doctor.")],
 c_h="Got a question?", c_p="Write to us – we will reply as soon as we can.",
 disc="iAtlas is not a medical device and does not replace medical advice. You exercise at your own risk.",
 menu=[("#features","Features"),("#how","How it works"),("#faq","FAQ")], lang_btn="PL", skip="Skip to content"),
}

def head(lang, key, title, desc, path_by_lang):
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{C.BASE}{path_by_lang[l]}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{C.BASE}{path_by_lang["pl"]}">'
    return (f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">'
            '<meta name="theme-color" content="#0a0a0a"><meta name="color-scheme" content="dark">'
            f'<link rel="canonical" href="{C.BASE}{path_by_lang[lang]}">{alts}'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
            f'<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">'
            f'<meta property="og:type" content="website"><meta property="og:url" content="{C.BASE}{path_by_lang[lang]}">'
            f'<meta property="og:locale" content="{"pl_PL" if lang=="pl" else "en_GB"}">'
            '<meta name="referrer" content="no-referrer">'
            '<link rel="stylesheet" href="/style.css"></head>')

def header(lang, key, other_url):
    h = HOME[lang]
    home = URL[lang]["home"]
    menu = "".join(f'<a class="hide-m" href="{home}{href}">{t}</a>' for href, t in h["menu"])
    if C.APP_URL.strip():
        right = f'<a class="btn hide-m" href="{html.escape(C.APP_URL)}/auth">{h["login"]}</a>'
    else:
        right = ""
    return (f'<body><a class="skip" href="#main">{h["skip"]}</a><header class="top"><div class="wrap bar">'
            f'<a class="logo" href="{home}" aria-label="iAtlas">i<b>ATLAS</b></a>'
            f'<nav class="main" aria-label="Menu">{menu}<a class="lang" href="{other_url}" hreflang="{"en" if lang=="pl" else "pl"}" '
            f'lang="{"en" if lang=="pl" else "pl"}">{h["lang_btn"]}</a>{right}</nav></div></header>')

def footer(lang):
    u = URL[lang]; l = LABEL[lang]
    links = "".join(f'<a href="{u[k]}">{l[k]}</a>' for k in ("privacy", "terms", "cookies"))
    contact = (f'<a href="{mail_href(lang)}">{html.escape(C.CONTACT_EMAIL) if C.CONTACT_EMAIL.strip() else ("Kontakt" if lang=="pl" else "Contact")}</a>')
    return (f'<footer><div class="wrap"><div class="cols"><div>© 2026 iAtlas · {contact}</div>'
            f'<nav aria-label="Legal">{links}</nav><div>Powered by <a href="https://akmiecik.pl" rel="noopener">akmiecik.pl</a></div></div>'
            f'<p class="disc">{HOME[lang]["disc"]}</p></div></footer></body></html>')

def home_page(lang):
    h = HOME[lang]
    ids = ("funkcje", "jak") if lang == "pl" else ("features", "how")
    if C.APP_URL.strip():
        cta = (f'<a class="btn" href="{html.escape(C.APP_URL)}/auth?mode=signup">{h["signup"]}</a>'
               f'<a class="btn ghost" href="{html.escape(C.APP_URL)}/auth">{h["login"]}</a>'
               f'<span class="soon">{h["trial"]}</span>')
    else:
        cta = f'<span class="soon">{h["soon"]}</span><a class="btn ghost" href="{mail_href(lang)}">{h["write"]}</a>'
    stores = ""
    if C.APP_STORE_URL.strip(): stores += f'<a class="btn ghost" href="{html.escape(C.APP_STORE_URL)}">{h["appstore"]}</a>'
    if C.PLAY_STORE_URL.strip(): stores += f'<a class="btn ghost" href="{html.escape(C.PLAY_STORE_URL)}">{h["play"]}</a>'
    if stores: cta += f'<div class="stores">{stores}</div>'
    rows = "".join(f'<div class="row"><div>{n}<span>{d}</span></div><i class="tick{" on" if on else ""}"></i></div>' for n, d, on in h["ex"])
    phone = (f'<div class="phone" aria-hidden="true"><div class="screen"><small>{h["phone_day"]}</small><h3>{h["phone_title"]}</h3>{rows}'
             '<div class="bars"><i class="b1"></i><i class="b2"></i><i class="b3"></i><i class="b4"></i><i class="b5"></i><i class="b6"></i><i class="b7"></i></div></div></div>')
    cards = "".join(f'<div class="card"><div class="ic">{ICONS[i]}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in h["feats"])
    steps = "".join(f'<div class="step"><h3>{t}</h3><p>{p}</p></div>' for t, p in h["steps"])
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in h["faq"])
    c_btn = (f'<a class="btn" href="{mail_href(lang)}">{html.escape(C.CONTACT_EMAIL) if C.CONTACT_EMAIL.strip() else todo("", lang, "CONTACT_EMAIL")}</a>')
    body = (f'<main id="main"><div class="hero"><div class="wrap grid"><div><span class="pill">{h["eyebrow"]}</span>'
            f'<h1>{h["h1"]}</h1><p class="sub">{h["sub"]}</p><div class="cta">{cta}</div></div>'
            f'<div>{phone}<p class="cap">{h["sample"]}</p></div></div></div>'
            f'<section class="alt" id="{ids[0]}"><div class="wrap"><h2>{h["f_h"]}</h2><p class="kicker">{h["f_k"]}</p><div class="cards">{cards}</div></div></section>'
            f'<section id="{ids[1]}"><div class="wrap"><h2>{h["s_h"]}</h2><div class="steps">{steps}</div></div></section>'
            f'<section class="alt" id="faq"><div class="wrap"><h2>{h["q_h"]}</h2>{faq}</div></section>'
            f'<section class="contact" id="contact"><div class="wrap"><h2>{h["c_h"]}</h2><p>{h["c_p"]}</p>{c_btn}</div></section></main>')
    return body

def doc_page(lang, kind):
    data = {"privacy": PRIVACY, "terms": TERMS, "cookies": COOKIES}[kind][lang]
    title, body = data
    return f'<main id="main" class="doc"><div class="wrap"><h1>{title}</h1>{fill(body, lang)}</div></main>'

def write(path, content):
    full = os.path.join(DIST, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    if os.path.isdir(DIST): shutil.rmtree(DIST)
    os.makedirs(DIST)
    write("style.css", re.sub(r"\n\s*", "", CSS.strip()))
    write("favicon.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0a0a0a"/><path d="M12 32h40M18 20v24M46 20v24M10 26v12M54 26v12" stroke="#22c55e" stroke-width="5" stroke-linecap="round" fill="none"/></svg>')
    pages = []
    for lang in LANGS:
        other = "en" if lang == "pl" else "pl"
        # strona główna
        h = HOME[lang]
        paths = {l: URL[l]["home"] for l in LANGS}
        write(URL[lang]["home"].rstrip("/") + "/index.html" if lang == "en" else "index.html",
              head(lang, "home", h["title"], h["desc"], paths) + header(lang, "home", URL[other]["home"]) + home_page(lang) + footer(lang))
        pages.append(URL[lang]["home"])
        for kind in ("privacy", "terms", "cookies"):
            paths = {l: URL[l][kind] for l in LANGS}
            t = {"privacy": PRIVACY, "terms": TERMS, "cookies": COOKIES}[kind][lang][0]
            write(URL[lang][kind], head(lang, kind, f"{t} – iAtlas", t + " – iAtlas", paths) + header(lang, kind, URL[other][kind]) + doc_page(lang, kind) + footer(lang))
            pages.append(URL[lang][kind])
    # 404 dwujęzyczna
    nf = ('<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
          '<title>404 – iAtlas</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/style.css"></head><body>'
          '<main class="nf wrap"><h1>404</h1><p class="sub" style="margin:0 auto 24px">Nie znaleziono strony. / Page not found.</p>'
          '<a class="btn" href="/">iAtlas</a> <a class="btn ghost" href="/en/">English</a></main></body></html>').replace(' style="margin:0 auto 24px"', '')
    write("404.html", nf)
    # robots, sitemap, security.txt
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {C.BASE}/sitemap.xml\n")
    pair = {"/": "/en/", "/prywatnosc.html": "/en/privacy.html", "/regulamin.html": "/en/terms.html", "/cookies.html": "/en/cookies.html"}
    sm = ['<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for pl, en in pair.items():
        for u in (pl, en):
            sm.append(f'<url><loc>{C.BASE}{u}</loc><xhtml:link rel="alternate" hreflang="pl" href="{C.BASE}{pl}"/><xhtml:link rel="alternate" hreflang="en" href="{C.BASE}{en}"/></url>')
    sm.append("</urlset>")
    write("sitemap.xml", "".join(sm))
    contact = f"mailto:{C.CONTACT_EMAIL}" if C.CONTACT_EMAIL.strip() else "mailto:UZUPELNIJ-W-config.py"
    if not C.CONTACT_EMAIL.strip(): missing.add("CONTACT_EMAIL")
    write(".well-known/security.txt", f"Contact: {contact}\nExpires: 2027-11-22T00:00:00.000Z\nPreferred-Languages: pl, en\nCanonical: {C.BASE}/.well-known/security.txt\n")
    shutil.copy(os.path.join(os.path.dirname(__file__), "htaccess.txt"), os.path.join(DIST, ".htaccess"))
    print("Zbudowano", len(pages), "stron.")
    if missing:
        print("DO UZUPEŁNIENIA w config.py:", ", ".join(sorted(missing)))

if __name__ == "__main__":
    main()
