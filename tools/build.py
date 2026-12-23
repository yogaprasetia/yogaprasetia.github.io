#!/usr/bin/env python3
"""Membangun index.html dari data di bawah. Jalankan: python3 tools/build.py
Ubah isi (proyek, pengalaman, kontak) di berkas ini, lalu bangun ulang. Ikon: tools/icons/*.svg (Tabler, MIT)."""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
GH = "https://github.com/yogaprasetia/"
CV = "https://docs.google.com/document/d/1dNmYxlTg-g4rdAADw9cgrmo4KBPkX_4NyYnZt5_p1X0/edit?usp=sharing"
EMAIL = "yogapraseetia@gmail.com"
SITE = "https://yogaprasetia.github.io/"
e = html.escape


def ico(name, cls="ico"):
    s = (ROOT / "tools/icons" / f"{name}.svg").read_text()
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r'\s(class|width|height)="[^"]*"', "", s, count=3)
    s = s.replace("<svg", f'<svg class="{cls}" aria-hidden="true" focusable="false"', 1)
    return re.sub(r"\s*\n\s*", "", s).strip()


MARK = ('<svg viewBox="0 0 32 32" aria-hidden="true" focusable="false"><rect width="32" height="32" rx="9" fill="#f28a2e"/>'
        '<path d="M9.5 9l6.5 8.2L22.5 9M16 17.2V24" fill="none" stroke="#1b1917" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def mascot(pose, cls="mascot"):
    """Maskot robot buatan sendiri (vektor). Pose: kerja, sukses, halo; diatur lewat data-pose dan css/site.css."""
    return ('<svg class="' + cls + '" data-pose="' + pose + '" viewBox="-8 0 256 216" aria-hidden="true" focusable="false">'
            '<ellipse cx="120" cy="207" rx="80" ry="7" fill="#1b1917" opacity=".08"/>'
            '<g class="m-bot">'
            '<g class="m-head">'
            '<g class="m-ant"><path d="M120 40V18" stroke="#1b1917" stroke-width="4" stroke-linecap="round"/><circle cx="120" cy="14" r="7.5" fill="#f28a2e"/></g>'
            '<rect x="42" y="74" width="16" height="30" rx="8" fill="#d8641c"/><rect x="182" y="74" width="16" height="30" rx="8" fill="#d8641c"/>'
            '<rect x="54" y="36" width="132" height="102" rx="36" fill="#f28a2e"/>'
            '<rect x="70" y="45" width="46" height="9" rx="4.5" fill="#fff" opacity=".28"/>'
            '<rect x="70" y="60" width="100" height="58" rx="25" fill="#1b1917"/>'
            '<g class="m-eyes pose on-kerja on-halo" fill="#fff"><circle cx="100" cy="88" r="7.5"/><circle cx="140" cy="88" r="7.5"/></g>'
            '<g class="pose on-sukses" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round"><path d="M91 91q9-11 18 0"/><path d="M131 91q9-11 18 0"/></g>'
            '<circle cx="84" cy="103" r="4.5" fill="#f28a2e"/><circle cx="156" cy="103" r="4.5" fill="#f28a2e"/>'
            '<path d="M113 102q7 6 14 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
            '</g>'
            '<rect x="106" y="132" width="28" height="12" fill="#9a4312"/>'
            '<rect x="76" y="138" width="88" height="60" rx="24" fill="#d8641c"/>'
            '<g class="m-hand-l"><path d="M84 154L66 176" stroke="#f28a2e" stroke-width="15" stroke-linecap="round"/><circle cx="65" cy="179" r="9.5" fill="#ffe1bf"/></g>'
            '<g class="m-hand-r pose on-kerja"><path d="M156 154L174 176" stroke="#f28a2e" stroke-width="15" stroke-linecap="round"/><circle cx="175" cy="179" r="9.5" fill="#ffe1bf"/></g>'
            '<rect x="68" y="162" width="104" height="38" rx="7" fill="#2a2725"/>'
            '<path d="M112 173l8 8 8-8M120 181v9" fill="none" stroke="#f28a2e" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
            '<rect x="54" y="198" width="132" height="8" rx="4" fill="#45403c"/>'
            '<g class="m-arm-up pose on-sukses on-halo"><path d="M158 152L190 124" stroke="#f28a2e" stroke-width="15" stroke-linecap="round"/><circle cx="193" cy="120" r="9.5" fill="#ffe1bf"/></g>'
            '<g class="m-badge pose on-sukses"><circle cx="202" cy="108" r="21" fill="#2f9e5b" stroke="#fffefe" stroke-width="4"/><path d="M193 108l6 7 12-13" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>'
            '</g>'
            '<g class="m-spark pose on-sukses" fill="none" stroke="#f5b301" stroke-width="4" stroke-linecap="round"><path d="M216 76l-1-10"/><path d="M226 80l6-8"/><path d="M233 92l9-3"/></g>'
            '<g class="pose on-kerja" fill="none" stroke="#f5b301" stroke-width="4" stroke-linecap="round"><g class="m-tap-l"><path d="M48 168l-8-4"/><path d="M49 180l-9 2"/></g><g class="m-tap-r"><path d="M192 168l8-4"/><path d="M191 180l9 2"/></g></g>'
            '<g class="m-spark pose on-halo" fill="none" stroke="#f5b301" stroke-width="4" stroke-linecap="round"><path d="M208 98l-1-10"/><path d="M218 104l7-7"/><path d="M222 116l9-2"/></g>'
            '</svg>')



def scene(n):
    """Adegan banner (vektor buatan sendiri, berbayang gradien): robot naik roket membawa karung berisi jumlah proyek."""
    star = lambda x, y, r, c="s-star": (f'<path class="{c}" style="transform-origin:{x}px {y}px" fill="#f5b301" d="M{x} {y - r}Q{x} {y} {x + r} {y}Q{x} {y} {x} {y + r}Q{x} {y} {x - r} {y}Q{x} {y} {x} {y - r}Z"/>')
    return ('<svg class="scene" viewBox="0 0 320 210" aria-hidden="true" focusable="false"><defs>'
            '<linearGradient id="sc-blue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6aaeff"/><stop offset=".5" stop-color="#2f6fed"/><stop offset="1" stop-color="#1b3fa8"/></linearGradient>'
            '<linearGradient id="sc-belly" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#cfdcf5"/></linearGradient>'
            '<radialGradient id="sc-or" cx=".35" cy=".25" r=".9"><stop offset="0" stop-color="#ffc083"/><stop offset=".5" stop-color="#f28a2e"/><stop offset="1" stop-color="#cf5c18"/></radialGradient>'
            '<linearGradient id="sc-body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ee7d2a"/><stop offset="1" stop-color="#b94c12"/></linearGradient>'
            '<linearGradient id="sc-dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a4541"/><stop offset="1" stop-color="#141210"/></linearGradient>'
            '<radialGradient id="sc-sack" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#e6bb8c"/><stop offset=".55" stop-color="#bd8650"/><stop offset="1" stop-color="#8a5a30"/></radialGradient>'
            '<linearGradient id="sc-flame" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff3b0"/><stop offset=".45" stop-color="#f5b301"/><stop offset="1" stop-color="#f2622e"/></linearGradient>'
            '<radialGradient id="sc-hand" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff5e6"/><stop offset="1" stop-color="#f3c896"/></radialGradient>'
            '</defs>'
            '<path class="s-trail" d="M2 96C26 60 58 176 100 146" fill="none" stroke="#e3a968" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 9"/>'
            '<path class="s-trail" d="M288 122C304 104 306 78 296 58" fill="none" stroke="#e3a968" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 9"/>'
            '<ellipse class="s-shadow" cx="192" cy="198" rx="78" ry="6" fill="#9a4312" opacity=".16"/>'
            + star(296, 40, 11) + star(66, 52, 8, "s-star s-late") + star(268, 178, 6, "s-star s-late") +
            '<g class="s-ship">'
            '<g class="s-puff" fill="#e9cfa9"><circle cx="46" cy="152" r="7"/><circle cx="30" cy="160" r="4.5"/><circle cx="56" cy="128" r="4"/></g>'
            '<g class="s-flame"><path d="M104 128Q70 130 54 140Q70 150 104 152Z" fill="url(#sc-flame)"/><path d="M104 134Q86 135 76 140Q86 145 104 146Z" fill="#fff8d6"/></g>'
            '<path d="M130 118L106 90Q101 112 116 128Z" fill="url(#sc-body)"/><path d="M130 162L104 190Q101 168 116 152Z" fill="url(#sc-body)"/>'
            '<rect x="99" y="127" width="16" height="26" rx="6" fill="url(#sc-dark)"/>'
            '<path d="M110 140C110 112 160 108 215 110C247 112 274 128 282 140C274 152 247 168 215 170C160 172 110 168 110 140Z" fill="url(#sc-blue)"/>'
            '<path d="M116 152C150 173 236 173 270 149C240 160 160 162 116 152Z" fill="url(#sc-belly)"/>'
            '<path d="M134 121C164 113 214 113 242 121" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".4"/>'
            '<circle cx="244" cy="139" r="11.5" fill="url(#sc-dark)" stroke="#fff" stroke-width="3.5"/><path d="M238 135q4-5 9-3" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" opacity=".7"/>'
            '<g class="s-sack"><path d="M114 104C100 80 118 58 138 56C158 58 176 80 162 104C156 116 120 116 114 104Z" fill="url(#sc-sack)"/>'
            '<path d="M129 58C124 46 132 41 138 46C144 41 152 46 147 58Z" fill="url(#sc-sack)"/><rect x="127" y="54" width="22" height="6" rx="3" fill="#6f4520"/>'
            '<path d="M121 76q5-10 13-13" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".35"/>'
            '<text x="138" y="89" text-anchor="middle" font-size="19" font-weight="760" letter-spacing="-.8" fill="#3d2610">' + str(n) + '</text>'
            '<text x="138" y="102" text-anchor="middle" font-size="10" font-weight="650" letter-spacing="-.2" fill="#3d2610">proyek</text></g>'
            '<path d="M158 110Q153 140 158 171" fill="none" stroke="#c9965f" stroke-width="4.5" stroke-linecap="round"/><path d="M122 112Q117 140 122 169" fill="none" stroke="#c9965f" stroke-width="4.5" stroke-linecap="round"/>'
            '<g class="s-rider">'
            '<path class="s-scarf" d="M190 84Q172 76 158 84Q168 88 164 98Q178 92 192 94Z" fill="#2f6fed"/>'
            '<path d="M208 108Q204 124 210 134" fill="none" stroke="url(#sc-body)" stroke-width="11" stroke-linecap="round"/><ellipse cx="212" cy="137" rx="8" ry="6" fill="url(#sc-hand)"/>'
            '<rect x="188" y="78" width="38" height="36" rx="14" fill="url(#sc-body)"/>'
            '<rect x="186" y="80" width="42" height="8" rx="4" fill="#2f6fed"/>'
            '<g class="s-head"><g class="s-ant"><path d="M206 34V22" stroke="#1b1917" stroke-width="3" stroke-linecap="round"/><circle cx="206" cy="19" r="5" fill="url(#sc-or)"/></g>'
            '<rect x="168" y="50" width="9" height="18" rx="4.5" fill="#cf5c18"/><rect x="235" y="50" width="9" height="18" rx="4.5" fill="#cf5c18"/>'
            '<rect x="174" y="32" width="64" height="52" rx="19" fill="url(#sc-or)"/>'
            '<rect x="183" y="37" width="24" height="5" rx="2.5" fill="#fff" opacity=".4"/>'
            '<rect x="182" y="45" width="48" height="29" rx="12.5" fill="url(#sc-dark)"/>'
            '<g class="s-eyes" fill="#fff"><circle cx="197" cy="58" r="3.8"/><circle cx="216" cy="58" r="3.8"/></g>'
            '<circle cx="189" cy="66" r="2.4" fill="#f28a2e"/><circle cx="224" cy="66" r="2.4" fill="#f28a2e"/>'
            '<path d="M203 65q3.5 3 7 0" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/></g>'
            '<path d="M218 92L240 106" fill="none" stroke="url(#sc-or)" stroke-width="10" stroke-linecap="round"/><circle cx="242" cy="107" r="6.5" fill="url(#sc-hand)"/>'
            '</g></g></svg>')


# Proyek unggulan di bagian atas: (repo, nama, ikon, keterangan kecil, versi, platform, uraian, [butir], tautan rilis)
FEATURED = [
    ("mixer-pc", "Mixer PC", "device-desktop", "JavaScript · Electron", "v0.13.0", "Windows",
     "Mixer video ala OBS untuk Windows.", ["Streaming RTMP dan rekam", "Kamera virtual", "Kamera HP lewat Wi-Fi", "Papan skor"]),
    ("mixer-live-android", "Mixer Live", "broadcast", "Kotlin · Android", "v1.5.0", "Android",
     "Aplikasi Android untuk siaran langsung.", ["Siaran ke YouTube, RTMP, dan SRT", "Pengaturan scene", "Sumber dari URL dan VDO.Ninja"]),
    ("simrs-go", "SIMRS Go", "building-hospital", "Go", "v0.5.0", "Linux · Windows",
     "SIMRS dan rekam medis elektronik berbasis Go.", ["SIMRS dan ERM dalam satu aplikasi", "Proses bisnis mirip SIMKES Khanza", "Biner untuk Linux dan Windows"]),
    ("layar-hp", "Layar HP", "screen-share", "JavaScript", "v0.1.0", "Windows",
     "Tampilkan dan kendalikan layar Android di PC.", ["Terhubung lewat Wi-Fi", "Antarmuka grafis untuk scrcpy", "Versi portabel tanpa pemasangan"]),
    ("baca-pdf-android", "Baca PDF", "file-text", "JavaScript · PDF.js", "v1.1.1", "Android",
     "Pembaca PDF untuk Android.", ["Highlight dan catatan", "Mode slide", "Menyimpan halaman terakhir"]),
    ("fokus-cpns-android", "Fokus CPNS", "clock", "Kotlin · Android", "v1.1.0", "Android",
     "Teman belajar persiapan SKD CPNS.", ["Jadwal belajar dan alarm", "Pomodoro", "Widget streak"]),
]

CATS = [("semua", "Semua proyek", "layout-grid"), ("rs", "Rumah sakit", "building-hospital"), ("android", "Android", "brand-android"),
        ("desktop", "Desktop", "device-desktop"), ("web", "Web dan alat", "world")]

RS = "RSUD dr. Darsono Pacitan"
# (kategori, ikon, nama, jenis, uraian, [tag], {aksi}); aksi: gh=repo, url=(label, href), shots=(awalan berkas, jumlah), prize=teks
PROJECTS = [
    ("rs", "stethoscope", "AGIZ Anak Pinter", RS, "Aplikasi gizi rumah sakit.", ["Android"],
     {"url": ("Buka di Play Store", "https://play.google.com/store/apps/details?id=com.rsud.agiz"), "prize": "Juara 2 Pacitan Innovation Award 2024"}),
    ("rs", "building-hospital", "SIMRS RSUD dr. Darsono Pacitan", RS,
     "Memelihara sistem informasi dan manajemen rumah sakit, salah satunya memperbaiki manajemen pengguna.", ["SIMRS"], {"shots": ("simrs", 1)}),
    ("rs", "building-hospital", "Display Tempat Tidur Realtime", RS,
     "Layar informasi ketersediaan tempat tidur rumah sakit secara realtime untuk pasien.", ["Realtime"], {"shots": ("tempat-tidur", 1)}),
    ("rs", "building-hospital", "Display Panggilan Poli Realtime", RS,
     "Layar panggilan antrean poli rumah sakit secara realtime untuk pasien.", ["Realtime"], {"shots": ("panggilan-poli", 2)}),
    ("rs", "building-hospital", "Sistem Informasi Inventaris Gudang IT", RS,
     "Sistem informasi inventaris gudang di unit IT.", ["PHP", "Laravel 8"], {"shots": ("inventaris", 6)}),
    ("rs", "building-hospital", "Aplikasi Pendapatan Rumah Sakit", RS,
     "Aplikasi pendapatan rumah sakit yang dipakai sejak 2015. Saya menambahkan fitur baru dan memperbaiki bug.", ["Pemeliharaan"], {}),
    ("rs", "building-hospital", "Sistem Informasi Umum dan Regulasi", RS,
     "Informasi perjalanan dinas, diklat, surat SK, MoU, dan dokumen lain.", ["Web"], {"shots": ("umum-regulasi", 1)}),
    ("desktop", "device-desktop", "Mixer PC", "Windows · v0.13.0",
     "Mixer video ala OBS: streaming RTMP, rekam, kamera virtual, kamera HP lewat Wi-Fi, dan papan skor.", ["JavaScript", "Electron"], {"gh": "mixer-pc", "rel": True}),
    ("android", "broadcast", "Mixer Live", "Android · v1.5.0",
     "Siaran langsung ke YouTube, RTMP, atau SRT dengan scene, sumber URL, dan VDO.Ninja.", ["Kotlin"], {"gh": "mixer-live-android", "rel": True}),
    ("web", "building-hospital", "SIMRS Go", "Linux dan Windows · v0.5.0",
     "SIMRS dan rekam medis elektronik berbasis Go dengan proses bisnis mirip SIMKES Khanza.", ["Go"], {"gh": "simrs-go", "rel": True}),
    ("desktop", "screen-share", "Layar HP", "Windows · v0.1.0",
     "Menampilkan dan mengendalikan layar Android di PC lewat Wi-Fi. Antarmuka grafis untuk scrcpy.", ["JavaScript"], {"gh": "layar-hp", "rel": True}),
    ("android", "file-text", "Baca PDF", "Android · v1.1.1",
     "Pembaca PDF dengan highlight, catatan, mode slide, dan penyimpanan halaman terakhir.", ["JavaScript", "PDF.js"], {"gh": "baca-pdf-android", "rel": True}),
    ("android", "clock", "Fokus CPNS", "Android · v1.1.0",
     "Jadwal belajar, Pomodoro, alarm, dan widget streak untuk persiapan SKD CPNS 2027.", ["Kotlin"], {"gh": "fokus-cpns-android", "rel": True}),
    ("web", "world", "SKD Ekstraktor", "Berjalan di browser",
     "Mengekstrak nilai SKD CPNS dari PDF BKN ke Excel atau CSV.", ["JavaScript"], {"gh": "skd-ekstraktor", "url": ("Buka aplikasi", SITE + "skd-ekstraktor/")}),
    ("web", "world", "Aduan Warga", "Contoh web layanan publik",
     "Web layanan publik sederhana yang mengikuti INA Digital Design System (IDDS).", ["JavaScript", "IDDS"], {"gh": "aduan-warga-idds", "url": ("Buka aplikasi", SITE + "aduan-warga-idds/")}),
    ("web", "tool", "Prakom Quiz", "Bot Telegram",
     "Kuis Telegram untuk latihan Pranata Komputer Ahli.", ["Python"], {"gh": "prakom-quiz"}),
    ("web", "tool", "QR Drive", "Alat",
     "Generator lembar QR cara penggunaan.", ["Python"], {"gh": "qr-drive"}),
    ("web", "world", "Lirik TV", "Web",
     "Tampilan lirik atau teks besar untuk TV.", ["HTML"], {"gh": "lirik-tv"}),
]

EXPERIENCE = [
    ("RSUD dr. Darsono Pacitan", "Staf IT", "November 2021 – sekarang",
     ["Mengembangkan aplikasi web dan mobile internal", "Memelihara dan mengembangkan Sistem Informasi Rumah Sakit", "Menangani dan memperbaiki masalah TI"]),
    ("Neurabot", "Magang mahasiswa", "Januari 2020 – Februari 2020",
     ["Mempelajari Python dan framework Django", "Membuat proyek akhir dengan Python dan Django"]),
]
EDUCATION = [("Universitas Muhammadiyah Ponorogo", "S1 Teknik Informatika", "Januari 2017 – Oktober 2021",
              ["Dasar PHP dan Java OOP", "Internet of Things dengan C++", "Jaringan dengan Cisco Packet Tracer"])]
SKILLS = ["PHP", "MySQL", "JavaScript", "jQuery", "Node.js", "Laravel", "CodeIgniter", "Flutter"]
SOCIAL = [("brand-github", "GitHub", "https://github.com/yogaprasetia"), ("brand-linkedin", "LinkedIn", "https://linkedin.com/in/yogaprasetia"),
          ("brand-stackoverflow", "Stack Overflow", "https://stackoverflow.com/users/13885277/yoga-prasetia"),
          ("brand-facebook", "Facebook", "https://www.facebook.com/yogaxx"), ("brand-x", "X (Twitter)", "https://twitter.com/yogaprz")]
NAV = [("#proyek", "Proyek"), ("#pengalaman", "Pengalaman"), ("#pendidikan", "Pendidikan"), ("#keahlian", "Keahlian"), ("#kontak", "Kontak")]


def ext(href, label, cls="link"):
    return f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener">{e(label)}{ico("arrow-up-right")}</a>'


def panel(i, f):
    repo, name, icon, sub, ver, plat, desc, pts = f
    rows = "".join(f"<li>{ico('check')}{e(p)}</li>" for p in pts)
    return f'''<div class="panel" id="panel-{i}" role="tabpanel" aria-labelledby="tab-{i}"{"" if i == 0 else " hidden"}>
          <div class="ask">
            <div class="repo">{ico("brand-github")}yogaprasetia/{e(repo)}</div>
            <p><b>{e(name)}</b>{e(desc)}</p>
            {ext(GH + repo, "Lihat di GitHub")}
          </div>
          <div class="wire" aria-hidden="true"><code><b>RILIS</b> {e(ver)}</code><div class="seat"></div><code>{e(plat)}</code></div>
          <div class="sheet">
            <div class="head">{ico(icon)}<div><h3>{e(name)}</h3><small>{e(sub)}</small></div><span class="ok">✓ {e(ver)}</span></div>
            <ul>{rows}</ul>
            <div class="foot"><span>Rilis terbaru · {e(plat)}</span><a href="{GH}{repo}/releases/latest" target="_blank" rel="noopener">Unduh{ico("arrow-right")}</a></div>
          </div>
        </div>'''


def card(p):
    cat, icon, name, kind, desc, tags, act = p
    acts = []
    if "shots" in act:
        pre, n = act["shots"]
        files = ",".join(f"images/proyek/{pre}-{k}.webp" for k in range(1, n + 1))
        acts.append(f'<button type="button" class="link" data-shots="{files}" data-name="{e(name)}">{ico("photo")}Lihat tangkapan layar</button>')
    if "url" in act:
        acts.append(ext(act["url"][1], act["url"][0]))
    if act.get("rel"):
        acts.append(ext(GH + act["gh"] + "/releases/latest", "Unduh"))
    if "gh" in act:
        acts.append(ext(GH + act["gh"], "GitHub"))
    prize = f'<span class="prize">{ico("award")}{e(act["prize"])}</span>' if "prize" in act else ""
    chips = "".join(f"<li>{e(t)}</li>" for t in tags)
    return f'''<article class="card" data-cat="{cat}">
            <div class="hd">{ico(icon)}<div><h3>{e(name)}</h3><span class="kind">{e(kind)}</span></div></div>
            <p>{e(desc)}</p>{prize}
            <div class="ft"><ul class="chips">{chips}</ul><div class="act">{"".join(acts)}</div></div>
          </article>'''


def rows(items):
    out = []
    for org, role, when, pts in items:
        li = "".join(f"<li>{e(p)}</li>" for p in pts)
        out.append(f'<div><h3>{e(org)}</h3><div class="meta"><b>{e(role)}</b><span>{e(when)}</span></div><ul class="pts">{li}</ul></div>')
    return "\n          ".join(out)


n_open = sum(1 for p in PROJECTS if "gh" in p[6])
n_rel = sum(1 for p in PROJECTS if p[6].get("rel"))
count = {c: sum(1 for p in PROJECTS if c == "semua" or p[0] == c) for c, _, _ in CATS}
tabs = "".join(f'<button type="button" role="tab" id="tab-{i}" aria-controls="panel-{i}" aria-selected="{str(i == 0).lower()}" data-repo="yogaprasetia/{f[0]}"'
               f'{"" if i == 0 else " tabindex=\"-1\""}>{ico(f[2])}<span>{e(f[1])}</span></button>' for i, f in enumerate(FEATURED))
cats = "".join(f'<button type="button" data-cat="{c}" aria-pressed="{str(c == "semua").lower()}">{ico(i)}{e(l)}<span class="n">{count[c]}</span></button>' for c, l, i in CATS)
nav = "".join(f'<a href="{h}">{l}</a>' for h, l in NAV)
social = "".join(f'<a href="{e(h)}" target="_blank" rel="noopener">{ico(i)}{e(l)}{ico("arrow-up-right")}</a>' for i, l, h in SOCIAL)
desc = "Portofolio Yoga Prasetia, staf IT di RSUD dr. Darsono Pacitan. Proyek aplikasi web, Android, dan desktop."

page = f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Yoga Prasetia · Pengembang aplikasi web, Android, dan desktop</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="Yoga Prasetia · Pengembang aplikasi">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}">
<meta name="theme-color" content="#fdfcfb">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<a class="skip" href="#isi">Lewati ke konten</a>
<a class="ribbon" href="https://play.google.com/store/apps/details?id=com.rsud.agiz" target="_blank" rel="noopener">
  <b>{ico("award")}AGIZ Anak Pinter</b><span class="sep" aria-hidden="true"></span><span class="go">Juara 2 Pacitan Innovation Award 2024{ico("arrow-right")}</span>
</a>
<header class="top">
  <div class="in">
    <a class="brand" href="#" aria-label="Yoga Prasetia, ke atas halaman">{MARK}Yoga Prasetia</a>
    <nav class="menu" id="menu" aria-label="Utama">{nav}</nav>
    <div class="side">
      <a class="plain" href="https://github.com/yogaprasetia" target="_blank" rel="noopener" aria-label="GitHub Yoga Prasetia">{ico("brand-github")}<span>GitHub</span></a>
      <a class="btn dark sm" href="{CV}" target="_blank" rel="noopener">Unduh CV</a>
      <button type="button" class="burger" aria-label="Menu" aria-controls="menu" aria-expanded="false">{ico("menu-2")}</button>
    </div>
  </div>
</header>

<main id="isi">
  <section class="promo" aria-label="Ringkasan portofolio">
    <div class="in">
      {scene(len(PROJECTS))}
      <div class="txt">
        <p class="kick">{ico("brand-github")}<b>github.com/yogaprasetia</b><span>· portofolio</span></p>
        <p class="big">Sudah membuat <span class="accent">{len(PROJECTS)} proyek</span><br><span class="blue">{n_rel} aplikasi</span> siap diunduh</p>
        <p class="sub"><b>{count["rs"]}</b> untuk rumah sakit + <b>{n_open}</b> kode terbuka</p>
      </div>
      <div class="box">
        <b>Kode terbuka di GitHub</b>
        <div class="segs" aria-hidden="true">{"".join('<i class="on"></i>' if k < n_open else "<i></i>" for k in range(len(PROJECTS)))}</div>
        <div class="lbl"><b>{n_open}/{len(PROJECTS)} proyek terbuka</b><span>{n_rel} siap unduh</span></div>
        <a class="btn dark" href="#proyek">Lihat proyek</a>
      </div>
    </div>
  </section>
  <section class="frame hero">
    <h1>Yoga Prasetia, <span class="accent">pengembang aplikasi</span></h1>
    <p class="summary">Staf IT di RSUD dr. Darsono Pacitan. Membuat aplikasi web, Android, dan desktop.</p>
    <div class="actions">
      <a class="btn dark" href="#proyek">Lihat proyek{ico("arrow-right")}</a>
      <a class="btn soft" href="#kontak">Hubungi saya</a>
    </div>
    <p class="note">{ico("device-desktop")}Mixer PC v0.13.0 <span class="badge">Windows</span> <a href="{GH}mixer-pc/releases/latest" target="_blank" rel="noopener">Unduh rilis terbaru{ico("arrow-right")}</a></p>

    <div class="sim">
      <div class="bar">
        <div class="tabs" role="tablist" aria-label="Proyek unggulan">{tabs}</div>
        <button type="button" class="pause" hidden aria-label="Jeda pergantian otomatis">
          <svg class="ring" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15.9155" pathLength="100"/></svg>
          {ico("player-pause", "ico i-pause")}{ico("player-play", "ico i-play").replace("<svg", "<svg hidden", 1)}
        </button>
      </div>
      <div class="stage">
        {mascot("kerja", "mascot main")}
        {"".join(panel(i, f) for i, f in enumerate(FEATURED))}
      </div>
    </div>
  </section>

  <div class="frame quick">
    <div class="cmd">
      <div class="line"><code class="mono" id="cmd-text">gh repo clone yogaprasetia/{FEATURED[0][0]}</code></div>
      <div class="row"><span>Kode sumber ada di GitHub</span><button type="button" class="btn hot sm" id="copy">{ico("copy")}<span>Salin</span></button></div>
    </div>
  </div>

  <section class="frame columns" id="proyek">
    <div class="lead stick">
      <h2>Jelajahi proyek</h2>
      <p>{count["rs"]} aplikasi untuk RSUD dr. Darsono Pacitan dan {count["semua"] - count["rs"]} proyek terbuka di GitHub. Pilih kategori untuk menyaring.</p>
      <a class="btn hot" href="https://github.com/yogaprasetia?tab=repositories" target="_blank" rel="noopener">Lihat semua di GitHub{ico("arrow-right")}</a>
      <div class="cats" role="group" aria-label="Kategori proyek">{cats}</div>
    </div>
    <div class="cards">
          {"\n          ".join(card(p) for p in PROJECTS)}
      <p class="empty" hidden>Belum ada proyek di kategori ini.</p>
    </div>
  </section>

  <section class="frame columns" id="pengalaman">
    <div class="lead"><h2>Pengalaman</h2><p>Sejak 2021 bekerja di unit IT rumah sakit daerah.</p></div>
    <div class="rows">
          {rows(EXPERIENCE)}
    </div>
  </section>

  <section class="frame columns" id="pendidikan">
    <div class="lead"><h2>Pendidikan</h2></div>
    <div class="rows">
          {rows(EDUCATION)}
    </div>
  </section>

  <section class="frame columns" id="keahlian">
    <div class="lead"><h2>Keahlian</h2></div>
    <div class="rows"><div><ul class="chips big">{"".join(f"<li>{e(s)}</li>" for s in SKILLS)}</ul></div></div>
  </section>

  <section class="frame columns" id="kontak">
    <div class="lead"><h2>Kontak</h2><p>Kirim email untuk pertanyaan atau tawaran kerja sama.</p>
      <a class="btn dark" href="mailto:{EMAIL}">{ico("mail")}Kirim email</a>
      {mascot("halo", "mascot wave")}</div>
    <div class="rows">
      <div><h3>Email</h3><p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a></p></div>
      <div><h3>Media sosial</h3><div class="social">{social}</div></div>
      <div><h3>CV</h3><p>Riwayat lengkap tersedia di Google Docs.</p>{ext(CV, "Buka CV")}</div>
    </div>
  </section>
</main>

<footer class="end">
  <div class="in">
    <a class="brand" href="#">{MARK}Yoga Prasetia</a>
    <span>© 2026 Yoga Prasetia</span>
    <nav aria-label="Kaki halaman">{nav}</nav>
  </div>
</footer>

<dialog class="shots" aria-label="Tangkapan layar proyek">
  <div class="hd"><h3></h3><span class="count"></span><button type="button" class="round close" aria-label="Tutup">{ico("x")}</button></div>
  <div class="view"><img alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" width="1600" height="900"></div>
  <div class="nav"><button type="button" class="round prev" aria-label="Gambar sebelumnya">{ico("chevron-left")}</button><button type="button" class="round next" aria-label="Gambar berikutnya">{ico("chevron-right")}</button></div>
</dialog>
<script src="js/site.js" defer></script>
</body>
</html>
'''
(ROOT / "index.html").write_text(page)
(ROOT / "favicon.svg").write_text(MARK.replace(' aria-hidden="true" focusable="false"', ' xmlns="http://www.w3.org/2000/svg"') + "\n")
print("index.html", len(page), "byte;", len(PROJECTS), "proyek;", count)
