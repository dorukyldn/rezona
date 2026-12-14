#!/usr/bin/env python3
"""Rezona sitesi üreteci: proje detay sayfaları, araçlar ve blog.

Ana sayfa (index.html) elle düzenlenir; bu betik alt sayfaları üretir.
Çalıştır: python3 _araclar/build.py  (repo kökünden)
"""
import html
import os

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_V = "4"
EMAIL = "dorukyldn@gmail.com"
LI = "https://www.linkedin.com/company/rezonai/"


def L(tr, en):
    return f'<span lang="tr">{tr}</span><span lang="en">{en}</span>'


def LT(p):
    return L(*p)


MARK = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
 <symbol id="mark" viewBox="0 0 100 100">
  <circle cx="50" cy="50" r="45" fill="none" stroke="currentColor" stroke-width="7"/>
  <g fill="none" stroke="currentColor" stroke-opacity=".35" stroke-width="1.6">
   <circle cx="70" cy="50" r="22"/><circle cx="60" cy="50" r="32"/><line x1="5" y1="50" x2="92" y2="50"/>
   <path d="M92 50A45 45 0 0 0 50 8"/><path d="M92 50A45 45 0 0 1 50 92"/>
  </g>
  <path d="M33 78V24h18a15 15 0 0 1 0 30H33M49 54l16 24" fill="none" stroke="#00a99d" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="92" cy="50" r="5" fill="#00a99d"/>
 </symbol>
</svg>'''

NAV = [("index.html#hizmetler", ("Hizmetler", "Services"), None),
       ("index.html#portfoy", ("Portföy", "Portfolio"), "projeler"),
       ("araclar/index.html", ("Araçlar", "Tools"), "araclar"),
       ("blog/index.html", ("Blog", "Blog"), "blog"),
       ("index.html#iletisim", ("İletişim", "Contact"), None)]


def sayfa(yol, baslik, aciklama, govde, bolum=None, ek_js=""):
    derin = yol.count("/")
    r = "../" * derin
    nav = "".join(
        f'<a href="{r}{h}"{" aria-current=page" if b == bolum else ""}>{LT(t)}</a>' for h, t, b in NAV)
    doc = f'''<!DOCTYPE html>
<html lang="tr" data-lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(baslik)} · Rezona</title>
<meta name="description" content="{html.escape(aciklama)}">
<link rel="icon" href="{r}img/favicon.png">
<meta property="og:title" content="{html.escape(baslik)} · Rezona">
<meta property="og:description" content="{html.escape(aciklama)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}css/site.css?v={CSS_V}">
</head>
<body>
{MARK}
<header>
 <div class="in">
  <a class="brand" href="{r}index.html"><svg aria-hidden="true"><use href="#mark"/></svg>Rezona</a>
  <nav>{nav}</nav>
  <div class="lang" role="group" aria-label="Dil / Language">
   <button id="l-tr" type="button" aria-pressed="true">TR</button>
   <button id="l-en" type="button" aria-pressed="false">EN</button>
  </div>
 </div>
</header>
<main>
{govde}
</main>
<footer>
 <div class="in">
  <a class="brand" href="{r}index.html"><svg aria-hidden="true"><use href="#mark"/></svg>Rezona</a>
  <span><a href="{LI}" target="_blank" rel="noopener">LinkedIn</a> · {EMAIL} · Perfectly matched RF. · © 2026 Rezona</span>
 </div>
</footer>
<script src="{r}js/site.js?v={CSS_V}"></script>
{ek_js}
</body>
</html>
'''
    p = os.path.join(KOK, yol)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(doc)
    print("yazıldı", yol)


# ---------------------------------------------------------------- blok şema
def diyagram(kolonlar, did):
    """kolonlar: [[(tr,en,koyu?), ...], ...] -> SVG. Ardışık kolonlar 1:1, yayılma ya da toplanma ile bağlanır."""
    bw, bh, gx, gy = 150, 46, 46, 16
    nmax = max(len(k) for k in kolonlar)
    H = nmax * bh + (nmax - 1) * gy + 20
    W = len(kolonlar) * bw + (len(kolonlar) - 1) * gx + 10
    poz = []
    for i, k in enumerate(kolonlar):
        n = len(k)
        top = (H - (n * bh + (n - 1) * gy)) / 2
        poz.append([(5 + i * (bw + gx), top + j * (bh + gy)) for j in range(n)])
    s = [f'<svg class="dia" viewBox="0 0 {W} {H}" role="img" style="min-width:{min(W, 640)}px" aria-label="Blok şema">',
         f'<defs><marker id="ar{did}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="currentColor" style="stroke:none;marker-end:none"/></marker></defs>']
    for i in range(len(kolonlar) - 1):
        a, b = poz[i], poz[i + 1]
        for jb, (xb, yb) in enumerate(b):
            if len(a) == len(b):
                srcs = [jb]
            elif len(a) < len(b):
                srcs = [min(len(a) - 1, jb * len(a) // len(b))]
            else:
                srcs = [ja for ja in range(len(a)) if ja * len(b) // len(a) == jb]
            for ja in srcs:
                xa, ya = a[ja]
                x1, y1, x2, y2 = xa + bw, ya + bh / 2, xb - 3, yb + bh / 2
                mx = (x1 + x2) / 2
                s.append(f'<path style="color:var(--mut);marker-end:url(#ar{did})" d="M{x1} {y1}C{mx} {y1} {mx} {y2} {x2} {y2}"/>')
    for i, k in enumerate(kolonlar):
        for j, kut in enumerate(k):
            x, y = poz[i][j]
            tr, en = kut[0], kut[1]
            kc = len(kut) > 2 and kut[2]
            cls = ' class="k"' if kc else ""
            tcl = ' class="w"' if kc else ""
            s.append(f'<rect{cls} x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10"/>')
            s.append(f'<text{tcl} x="{x + bw / 2}" y="{y + bh / 2 + 4.5}" text-anchor="middle"><tspan lang="tr">{tr}</tspan><tspan lang="en">{en}</tspan></text>')
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------- projeler
VIDEO = {
    "xpa3": "urn:li:activity:7537820424592777216",
    "gas4": "urn:li:activity:7536696106894782464",
    "hspa24": "urn:li:activity:7536326031067017216",
}

P = []

P.append(dict(
    id="xpa3", img="pcb-xpa3.webp", tag="X-band · GaN PA",
    h=("XPA3: aynı transistör, üç topoloji", "XPA3: one transistor, three topologies"),
    sub=("9–10 GHz'te balanced, push-pull ve Wilkinson birleştirmeli üç GaN güç yükselteci, bir günde gereksinimden üretim paketine.",
         "Three 9–10 GHz GaN power amplifiers, balanced, push-pull and Wilkinson, taken from requirements to fab packages in one day."),
    k=[("&gt; 47 dBm", ("çıkış gücü, üç kartta da", "output power, all three boards")),
       (("%36–42", "36–42%"), ("PAE aralığı; en iyisi Wilkinson", "PAE range; Wilkinson leads")),
       ("−19.7 dB", ("giriş S11, balanced", "input S11, balanced")),
       ("1 gün", ("F0'dan üretim paketine", "from F0 to fab packages"))],
    k_en_override={3: "1 day"},
    dia=[[("RF giriş", "RF in", 1)], [("Bölücü", "Splitter")], [("GaN kol A", "GaN arm A"), ("GaN kol B", "GaN arm B")],
         [("Birleştirici", "Combiner")], [("RF çıkış", "RF out", 1)]],
    dia_not=("Bölücü/birleştirici üç kartta farklı: 90° hibrit (balanced), 180° rat-race balun (push-pull), eş fazlı Wilkinson.",
             "The splitter/combiner differs per board: 90° hybrid (balanced), 180° rat-race balun (push-pull), in-phase Wilkinson."),
    ozet=[("Projenin amacı, topolojiyi tek değişken olarak ele alan kontrollü bir karşılaştırma yapmaktı. Üç kartta da aynı GaN HEMT, aynı bias ağı, aynı RO4350B 0.254 mm stackup ve aynı konnektörler kullanıldı; alt yüz metal taşıyıcıya oturuyor, çalışma darbeli.",
           "The objective was a controlled comparison with topology as the only variable. All three boards share the same GaN HEMT, bias network, RO4350B 0.254 mm stackup and connectors; the bottom side sits on a metal carrier and operation is pulsed."),
          ("Benzetim kalibre edilmiş bir GaN vekil modeliyle Xyce harmonik dengede yapıldı. Üçü de 47 dBm'in üzerinde çıkış veriyor; verimde Wilkinson önde. Giriş eşleşmesini temiz tutan tek tasarım balanced: 90° hibrit yansımaları yük yerine sonlandırmaya gönderiyor. Push-pull ve Wilkinson'da giriş S11 ≈ −5 dB'de kalıyor; −10 dB'ye çekmek yaklaşık 5 dB kazanç kaybına mal olduğu için bilinçli olarak bırakıldı ve karar kayda geçti.",
           "Simulation used a calibrated GaN surrogate model in Xyce harmonic balance. All three exceed 47 dBm; Wilkinson leads on efficiency. Only the balanced design keeps a clean input match, because the 90° hybrids send reflections into the termination rather than back to the source. Push-pull and Wilkinson stay near −5 dB input S11; pulling it to −10 dB would cost about 5 dB of gain, so it was left there on purpose and the decision is on record."),
          ("openEMS ile gerçek bakır üzerinden yapılan EM doğrulaması iki sorunu fabrikaya gitmeden yakaladı: bir alt yüz geçidinde zayıf eşleşme (S11 −12.4 dB) ve dren tarafında zayıf bir eşleme. İkisi de karta işlendi, ikinci göz incelemesindeki 3 kritik ve 7 önemli bulgu kapatıldı.",
           "EM verification with openEMS on the real copper caught two problems before fab: a weak match at a bottom-side crossover (S11 −12.4 dB) and a weak drain match. Both were fixed on the boards, and the 3 critical and 7 important findings of the second-eye review were closed.")],
    bars=dict(t=("Giriş S11 (dB, benzetim)", "Input S11 (dB, simulation)"), max=20,
              r=[("Balanced", 19.7, "−19.7"), ("Push-pull", 5, "≈ −5"), ("Wilkinson", 5, "≈ −5")]),
    tl=[("F0", ("Gereksinimler ve frekans planı", "Requirements and frequency plan"), ("9–10 GHz bandı seçildi; gereksinim ve soru listesi, ön hesaplar.", "9–10 GHz band chosen; requirement and question lists, first estimates.")),
        ("F1", ("Pasif sentez", "Passive synthesis"), ("Branch-line, Wilkinson ve rat-race Qucs-S ile doğrulandı; düz Marchand balun elendi.", "Branch-line, Wilkinson and rat-race verified in Qucs-S; a planar Marchand balun was ruled out.")),
        ("F3", ("Eşleme ve büyük sinyal", "Matching and large signal"), ("Vekil load-pull ile çıkış ağı yeni yüklere taşındı: ηD %46–50, PAE %36–42.", "Surrogate load-pull moved the output network to new loads: ηD 46–50 %, PAE 36–42 %.")),
        ("F4", ("Şematik", "Schematic"), ("PA başına 6 sayfa, ERC 0 / 0, netlist beklenenle birebir.", "Six pages per PA, ERC 0 / 0, netlist matches the expected one.")),
        ("F5–F6", ("Yerleşim ve yönlendirme", "Placement and routing"), ("Üç kart betikle yerleştirildi ve yönlendirildi; DRC 0, bağlanmamış 0, parite 0.", "Three boards placed and routed by script; DRC 0, unrouted 0, parity 0.")),
        ("F7", ("EM doğrulama", "EM verification"), ("openEMS geçit ve dren sorunlarını yakaladı; düzeltmeler karta işlendi.", "openEMS caught the crossover and drain issues; fixes went onto the boards.")),
        ("F8–F9", ("İkinci göz ve üretim paketi", "Second eye and fab package"), ("Bağımsız inceleme, onay PDF'i; Gerber, BOM, PnP ve kilometre taşı raporu.", "Independent review, approval PDF; Gerber, BOM, PnP and milestone report."))],
    vt=[(("Gereksinim", "Requirements"), "53"), (("Kayıtlı karar", "Decisions on record"), "33"),
        (("ERC / DRC hatası", "ERC / DRC errors"), "0 / 0"), (("Üretim paketi", "Fab packages"), "3"),
        (("Kart ölçüleri", "Board sizes"), "≈ 65–82 × 64 mm")],
    durum=("Üretim paketi hazır", "Fab packages ready"),
))

P.append(dict(
    id="gas4", img="gas4-izo.webp", tag="PCB · GNSS",
    h=("GAS-4: aktif 1×4 GNSS bölücü", "GAS-4: active 1×4 GNSS splitter"),
    sub=("Tek anteni dört alıcıya dağıtan 1.1–1.7 GHz aktif bölücü. Şematikten üretime hazır karta iki günde.",
         "An active 1.1–1.7 GHz splitter feeding four receivers from one antenna. Schematic to fab-ready board in two days."),
    k=[("1.4 dB", ("gürültü faktörü", "noise figure")), ("38.8 dB", ("en düşük port izolasyonu", "minimum port isolation")),
       ("0.015°", ("faz dengesi, EM'li kaskad", "phase balance, EM cascade")), ("8 µm", ("dört RF yolunun boy farkı", "length mismatch of the four RF paths"))],
    dia=[[("Anten", "Antenna", 1)], [("Bias-T", "Bias-T")], [("LNA", "LNA")], [("Wilkinson 1:2", "Wilkinson 1:2")],
         [("Wilkinson 1:2", "Wilkinson 1:2"), ("Wilkinson 1:2", "Wilkinson 1:2")],
         [("J1", "J1", 1), ("J2", "J2", 1), ("J3", "J3", 1), ("J4", "J4", 1)]],
    dia_not=("DC yolu: anteni besleyen gerilim, DC gelen çıkışlardan öncelik mantığıyla seçilir; eFuse akımı sınırlar, her portta TVS ve ters akım koruması var.",
             "DC path: antenna bias is taken from whichever outputs carry DC, with priority logic; an eFuse limits current, and every port has TVS and reverse-current protection."),
    ozet=[("GPS, GLONASS ve Galileo bantlarını kapsayan bu kart, bir LNA ve iki kademeli Wilkinson ağacıyla tek anteni dört alıcıya dağıtıyor. Kart 57 × 54 mm, 4 katman FR-4, 50 Ω GCPW hatlarla; RF ağacı ayna simetrik ve betikle yönlendirildi.",
           "Covering GPS, GLONASS and Galileo, this board splits one antenna into four receivers with an LNA and a two-stage Wilkinson tree. It is 57 × 54 mm, 4-layer FR-4 with 50 Ω GCPW; the RF tree is mirror-symmetric and routed by script."),
          ("Doğrulama sürecinin değerini en iyi EM aşaması gösterdi: ilk geometrinin EM'li kaskad analizinde faz dengesi 3.45° ölçüldü ve hedefin dışında kaldı. Kök neden analizi, kavşak beslemelerindeki asimetriyi ortaya koydu. Beslemeler eksen boyunca hizalanıp toprak via'ları aynalanınca faz dengesi 0.011°'ye, son geometride 0.015°'ye indi. Sorun üretimden önce, benzetim aşamasında tespit edilip giderildi.",
           "The EM stage best demonstrated the value of the verification process: the EM cascade of the first geometry showed 3.45° phase imbalance, outside the target. Root-cause analysis identified asymmetric junction feeds. With the feeds aligned along the axis and ground vias mirrored, phase balance dropped to 0.011°, and 0.015° in the final geometry. The issue was identified and resolved in simulation, before manufacturing."),
          ("Akım sınırlamada ayrık çözüm ngspice'ta kısa devre kaybı nedeniyle elendi ve entegre bir eFuse seçildi. İkinci göz incelemesinden sonra her DC porta seri P-MOS ve TVS eklendi.",
           "For current limiting, a discrete design was dropped after ngspice showed its short-circuit loss, and an integrated eFuse was chosen. After the second-eye review a series P-MOS and TVS were added on every DC port.")],
    bars=dict(t=("Faz dengesi, EM'li kaskad (°)", "Phase balance, EM cascade (°)"), max=3.45,
              r=[(("İlk geometri", "First geometry"), 3.45, "3.45°", 1), (("Düzeltilmiş", "Fixed"), 0.011, "0.011°"), (("Son kart", "Final board"), 0.015, "0.015°")]),
    tl=[("5 Ara", ("Gereksinim ve mimari", "Requirements and architecture"), ("30 izlenebilir gereksinim, blok diyagram, iki LNA mimarisi, kaskad ön tahmini.", "30 traced requirements, block diagram, two LNA architectures, first cascade estimate.")),
        ("5 Ara", ("Parçalar ve benzetim", "Parts and simulation"), ("13 parça kartı ve footprint; 5 portlu RF kaskadı iki sürümde tüm kapılardan geçti.", "13 part cards and footprints; the 5-port RF cascade passed all gates in two versions.")),
        ("7 Ara", ("Şematik ve kart", "Schematic and board"), ("Betikle hiyerarşik şematik (ERC 0/0), 4 katman stackup, ayna simetrik RF ağacı.", "Script-generated hierarchical schematic (ERC 0/0), 4-layer stackup, mirror-symmetric RF tree.")),
        ("7 Ara", ("EM: 3.45° → 0.015°", "EM: 3.45° → 0.015°"), ("Kavşak asimetrisi bulundu ve düzeltildi; tüm kaskad kapıları geçti.", "Junction asymmetry found and fixed; every cascade gate passes.")),
        ("8 Ara", ("Üretim paketi Rev A", "Fab package Rev A"), ("Gerber X2, delik, IPC-D-356, BOM, PnP, fab ve montaj PDF'i, DFM notları.", "Gerber X2, drill, IPC-D-356, BOM, PnP, fab and assembly PDF, DFM notes."))],
    vt=[(("Gereksinim", "Requirements"), "30"), (("Kayıtlı karar", "Decisions on record"), "47"),
        (("ERC / DRC hatası", "ERC / DRC errors"), "0 / 0"), (("Bağlanmamış / parite", "Unrouted / parity"), "0 / 0"),
        (("Kart", "Board"), L("57 × 54 mm, 4 katman", "57 × 54 mm, 4 layers"))],
    durum=("Üretim paketi hazır (Rev A)", "Fab package ready (Rev A)"),
))

P.append(dict(
    id="hspa24", img="hspa24-izo.webp", tag="PCB · GaN PA",
    h=("HSPA24: harmonik enjeksiyonlu GaN PA", "HSPA24: harmonic-injection GaN PA"),
    sub=("2.4 GHz, 10 W sınıfı GaN güç yükselteci. Üç sayfalık bir şartnameden üretim dosyalarına.",
         "A 2.4 GHz, 10 W class GaN power amplifier, from a three-page specification to production files."),
    k=[("40–41 dBm", ("çıkış gücü", "output power")), ("14 dB", ("küçük sinyal kazancı", "small-signal gain")),
       ("≤ −53 dBc", ("yükte harmonikler", "harmonics at the load")), (("%71.8", "71.8%"), ("PAE, enjeksiyonlu (benzetim)", "PAE with injection (simulation)"))],
    dia=[[("RF giriş", "RF in", 1)], [("Kuplör", "Coupler")], [("GaN ana kol", "GaN main arm"), ("Katlayıcı 2f0", "Doubler 2f0")],
         [("Diplexer", "Diplexer")], [("RF çıkış", "RF out", 1)]],
    dia_not=("Yardımcı kol isteğe bağlı: kartta yeri var, ilk montajda takılmıyor. Ana kolda reaktif sonlandırılmış 2f0 ve 3f0 tuzağı var.",
             "The auxiliary arm is optional: it is placed on the board but not fitted in the first build. The main arm has a reactively terminated 2f0 and a 3f0 trap."),
    ozet=[("Ana GaN kolunun dren gerilim dalga biçimini ikinci harmonikle düzleştirerek verimi artırma fikri üzerine kurulu. Mimari aşamasında iki seçenek ideal dalga biçimleriyle karşılaştırıldı; enjeksiyonlu mimari seçildi, pasif reaktif sonlandırma ise yedek olarak kartta kaldı.",
           "Built on the idea of flattening the main GaN arm's drain voltage waveform with a second harmonic to lift efficiency. Two options were compared with ideal waveforms at the architecture stage; the injection architecture was chosen, and passive reactive termination stays on the board as a fallback."),
          ("Benzetimde açık bir GaN modeli (ASM-HEMT, ngspice) ve openEMS kullanıldı. Model, üretici S-parametrelerine göre kontrol edildi ve iyimser bulunduğu yerlerde verime düzeltme payı uygulandı. Diplexer f0'da 0.24 dB kayıpla tam dalga EM'den geçti; kart 10 MHz–18 GHz arasında koşulsuz kararlı.",
           "Simulation used an open GaN model (ASM-HEMT in ngspice) and openEMS. The model was checked against vendor S-parameters, and an efficiency correction was applied where it was optimistic. The diplexer passed full-wave EM with 0.24 dB loss at f0; the board is unconditionally stable from 10 MHz to 18 GHz."),
          ("Yardımcı kol yeniden tasarlanınca benzetimde toplam PAE %71.8'e çıktı. Bu değer bir benzetim sonucudur ve ölçümle doğrulanana kadar ön tahmin olarak değerlendirilmelidir.",
           "After the auxiliary arm was redesigned, total PAE reached 71.8 % in simulation. This is a simulation result and should be treated as an estimate until confirmed by measurement.")],
    bars=None,
    tl=[("21 Kas", ("Şartname ve gereksinimler", "Specification and requirements"), ("42 izlenebilir gereksinim, soru listesi ve faz planı.", "42 traceable requirements, question list and phase plan.")),
        ("21 Kas", ("Mimari ve parçalar", "Architecture and parts"), ("Enjeksiyon mimarisi seçildi; GaN transistörden konnektöre 11 parça kartı.", "Injection architecture chosen; 11 part cards from GaN transistor to connectors.")),
        ("21 Kas", ("Benzetim", "Simulation"), ("Açık GaN modeliyle büyük sinyal; diplexer, harmonik tuzağı ve geçişlerin EM'i.", "Large signal with an open GaN model; EM of diplexer, harmonic trap and transitions.")),
        ("21 Kas", ("Şematik ve kart", "Schematic and board"), ("6 sayfa, 138 sembol; 120 × 80 mm iki katman Rogers, via çitli.", "Six pages, 138 symbols; 120 × 80 mm two-layer Rogers with via fencing.")),
        ("22–23 Kas", ("Yardımcı kol", "Auxiliary arm"), ("Gerçek hat ve pasiflerle yeniden tasarım; PAE %71.8 (benzetim).", "Redesign with real lines and passives; PAE 71.8 % (simulation).")),
        ("26 Kas", ("Üretim paketi", "Fab package"), ("Gerber X2, delik, BOM, PnP ve STEP; kart onaylanan sürümle bayt bayt aynı.", "Gerber X2, drill, BOM, PnP and STEP; board byte-identical to the approved version."))],
    vt=[(("Gereksinim", "Requirements"), "42"), (("ERC / DRC hatası", "ERC / DRC errors"), "0 / 0"),
        (("Diplexer kaybı, f0", "Diplexer loss, f0"), "0.24 dB"), (("Kararlılık", "Stability"), L("10 MHz–18 GHz koşulsuz", "Unconditional, 10 MHz–18 GHz")),
        (("Kart", "Board"), "120 × 80 mm, RO4350B")],
    durum=("Üretim dosyaları hazır", "Production files ready"),
))

P.append(dict(
    id="wpd2", img="pcb-wpd2.webp", tag="PCB · EM",
    h=("WPD-2: 10–40 GHz Wilkinson bölücü", "WPD-2: 10–40 GHz Wilkinson divider"),
    sub=("4:1 bant genişliğini dört kademeyle kapsayan, ince film izolasyon dirençli eş fazlı güç bölücü.",
         "A four-section, in-phase power divider covering a 4:1 band with thin-film isolation resistors."),
    k=[("≤ 1.58", ("giriş VSWR, tüm bant", "input VSWR, full band")), ("≥ 23.3 dB", ("çıkışlar arası izolasyon", "isolation between outputs")),
       ("≤ 1.20 dB", ("fazla kayıp", "excess loss")), ("0°", ("faz dengesi, simetrik yerleşim", "phase balance, symmetric layout"))],
    dia=[[("Giriş 50 Ω", "Input 50 Ω", 1)], [("Kademe 1", "Section 1")], [("Kademe 2", "Section 2")], [("Kademe 3", "Section 3")], [("Kademe 4", "Section 4")],
         [("Çıkış 1", "Output 1", 1), ("Çıkış 2", "Output 2", 1)]],
    dia_not=("Her kademede bir izolasyon direnci; kademe uzunluğu ilk EM koşusundan sonra 25 GHz çeyrek dalganın 0.88'ine ayarlandı.",
             "Each section has an isolation resistor; section length was tuned to 0.88 of a quarter wave at 25 GHz after the first EM run."),
    ozet=[("RO3003, 0.254 mm üzerinde kontrollü empedanslı hatlar ve via çitli topraklı yerleşim. Tüm kapılar nominalde, ince ağda ve ±0.04 εr köşelerinde openEMS tam dalga benzetimiyle geçti.",
           "Controlled-impedance lines on RO3003, 0.254 mm, with a via-fenced grounded layout. Every gate passes at nominal, on a fine mesh and at ±0.04 εr corners in openEMS full-wave simulation.")],
    tl=None, bars=None,
    vt=[(("Bant", "Band"), "10–40 GHz"), (("Alt taş", "Substrate"), "RO3003, 0.254 mm"), (("Durum", "Status"), L("Onay paketi hazır", "Approval package ready"))],
    durum=("Onay paketi hazır", "Approval package ready"),
))

P.append(dict(
    id="rfm3i2o", img="pcb-rfm3i2o.webp", tag="PCB · RF",
    h=("RFM-3I2O: alıcı dağıtım modülü", "RFM-3I2O: receive distribution module"),
    sub=("3 GHz'e kadar 3 giriş / 2 çıkışlı, anahtarlı alt bant filtre bankalı alıcı dağıtım kartı.",
         "A 3-input / 2-output receive distribution board up to 3 GHz with switched sub-band filter banks."),
    k=[("8", ("anahtarlı bant geçiren filtre, EM kontrollü", "switched band-pass filters, EM-checked")), ("14 dB", ("aktif kazanç hedefi", "active gain target")),
       ("≥ −8 dB", ("bypass kazanç hedefi", "bypass gain target")), ("200", ("yerleşik parça, 107 BOM satırı", "placed parts, 107 BOM lines"))],
    dia=[[("Giriş 1", "Input 1", 1), ("Giriş 2", "Input 2", 1), ("Giriş 3", "Input 3", 1)],
         [("Koruma", "Protection"), ("Koruma", "Protection"), ("Koruma", "Protection")],
         [("Filtre bankası", "Filter bank")], [("LNA / bypass", "LNA / bypass")],
         [("Çıkış 1", "Output 1", 1), ("Çıkış 2", "Output 2", 1)]],
    dia_not=("Her girişte darbe koruması ve sınırlayıcı; anten / kalibrasyon / 50 Ω seçimi, RF karartma ve dahili test.",
             "Surge protection and a limiter on every input; antenna / calibration / 50 Ω select, RF blanking and built-in test."),
    ozet=[("210 × 90 mm, 4 katman, üç ekranlı kanal. Kör geçmeli koaksiyel RF portlar. Üretim paketi (Gerber X2, BOM, PnP, DFM) üretildi; kazanç değerleri modül tasarım hedefleridir.",
           "210 × 90 mm, 4 layers, three shielded channels and blind-mate coax RF ports. The production package (Gerber X2, BOM, PnP, DFM) is generated; gain figures are module design targets.")],
    tl=None, bars=None,
    vt=[(("Bant", "Band"), L("3 GHz'e kadar", "up to 3 GHz")), (("Kart", "Board"), L("210 × 90 mm, 4 katman", "210 × 90 mm, 4 layers")), (("Durum", "Status"), L("Üretim dosyaları hazır", "Production files ready"))],
    durum=("Üretim dosyaları hazır", "Production files ready"),
))

P.append(dict(
    id="vuhf-csf", img="pcb-vuhf-csf.webp", tag="PCB · V/UHF",
    h=("VUHF-CSF: ayarlı cosite filtresi", "VUHF-CSF: tunable cosite filter"),
    sub=("Bir telsizin başka vericilerin yanında gönderip alabilmesi için her iki yolda hızlı ayarlanan filtre ve 50 W verici yükselteci.",
         "Lets a radio transmit and receive next to other emitters: a fast-tuned filter on both paths and a 50 W transmit amplifier."),
    k=[("&lt; 100 µs", ("ayar süresi hedefi (50 µs amaç)", "tuning time target (50 µs goal)")), ("≥ 55 dB", ("±%5 açıklıkta seçicilik", "selectivity at ±5 % offset")),
       ("50 W", ("verici gücü (100 W sürümü planlı)", "transmit power (100 W variant planned)")), ("≤ −60 dBc", ("harmonikler", "harmonics"))],
    dia=[[("Verici", "Transmitter", 1), ("Alıcı", "Receiver", 1)], [("PA 50 W", "PA 50 W"), ("Ayarlı filtre", "Tuned filter")],
         [("Ayarlı filtre", "Tuned filter"), ("RF arayüz", "RF interface")], [("Anten", "Antenna", 1)]],
    dia_not=("Dört kartlık set: PA, RF arayüz, filtre/alıcı ve güç/kontrol.", "Four-board set: PA, RF interface, filter/receive and power/control."),
    ozet=[("Filtre, bileşen saçılımıyla Monte Carlo benzetiminden geçti; geçiş bandını tutmak için LUT kalibrasyonu eklendi. Tüm sayılar gereksinim ya da benzetim hedefidir.",
           "The filter went through Monte Carlo simulation with component spread; LUT calibration was added to hold the passband. All numbers are requirements or simulation targets.")],
    tl=None, bars=None,
    vt=[(("Bant", "Band"), "30–512 MHz"), (("Kart seti", "Board set"), L("4 kart", "4 boards")), (("Durum", "Status"), L("Layout yönlendirildi", "Layout routed"))],
    durum=("Layout yönlendirildi", "Layout routed"), w=1,
))

P.append(dict(
    id="vuhf-ics", img="pcb-vuhf-ics-kutu.webp", tag="PCB · V/UHF",
    h=("VUHF-ICS: uyarlamalı girişim giderici", "VUHF-ICS: adaptive interference canceller"),
    sub=("İki antenli uyarlamalı girişim giderme: filtreli RF ön uç, geniş bantlı alıcı-verici ve gömülü işlemcili taşıyıcı kart.",
         "Two-antenna adaptive interference cancellation: a filtered RF front end, a wideband transceiver and a carrier board with an embedded processor."),
    k=[("92–106 dB", ("bastırma, tek girişimci (algoritma benzetimi)", "cancellation, single interferer (algorithm sim.)")), ("5.9 dB", ("alıcı NF, preselektörle", "receive NF with preselector")),
       ("≤ 0.76 dB", ("preselektör kaybı, 5 bant", "preselector loss, 5 bands")), ("≈ 4 ps", ("14 LVDS çiftinde en büyük kayma", "worst skew over 14 LVDS pairs"))],
    dia=[[("Anten 1", "Antenna 1", 1), ("Anten 2", "Antenna 2", 1)], [("Preselektör", "Preselector"), ("Preselektör", "Preselector")],
         [("Alıcı-verici", "Transceiver")], [("İşlemci (RLS)", "Processor (RLS)")], [("Temiz çıkış", "Clean output", 1)]],
    dia_not=("7 kademeli RLS uyarlamalı filtre. RF ve dijital bölmeler kutu içinde ayrı ekranlı odalarda, 3B olarak kontrol edildi.",
             "7-tap RLS adaptive filter. RF and digital sections sit in separately shielded compartments, checked in 3D inside the enclosure."),
    ozet=[("RF kartı 104 × 130 mm, taşıyıcı kart 110 × 152 mm. DRC 0, parite 0; LVDS çiftlerinde kayma ≤ 0.63 mm. Bastırma ve NF benzetimdir, bastırma derinliği tek girişimci varsayar.",
           "RF board 104 × 130 mm, carrier 110 × 152 mm. DRC 0, parity 0; LVDS skew ≤ 0.63 mm. Cancellation and NF are simulation; cancellation depth assumes one interferer.")],
    tl=None, bars=None,
    vt=[(("Bant", "Band"), "V/UHF"), (("Kartlar", "Boards"), L("RF ön uç + taşıyıcı", "RF front end + carrier")), (("Durum", "Status"), L("Yönlendirildi, SI kontrollü", "Routed, SI checked"))],
    durum=("Yönlendirildi, SI kontrollü", "Routed, SI checked"), w=1,
))

P.append(dict(
    id="preselektor", img="pcb-preselektor.webp", tag="PCB · V/UHF",
    h=("V/UHF preselektör", "V/UHF preselector"),
    sub=("Bypass edilebilir LNA ve adımlı zayıflatıcılı, dijital ayarlı bant geçiren ön seçici; ana kart ve üst üste UHF alt kartı.",
         "A digitally tuned band-pass preselector with a bypassable LNA and step attenuator; a main board and a stacked UHF sub-board."),
    k=[("3", ("alt bant: 30–88, 88–220, 220–512 MHz", "sub-bands: 30–88, 88–220, 220–512 MHz")), ("0–16 dB", ("kazanç aralığı, 0.5 dB adım", "gain range, 0.5 dB steps")),
       ("SPI", ("doğrudan kontrol, kartta MCU yok", "direct control, no on-board MCU")), (("Sürekli", "Continuous"), ("her bantta merkez frekans ayarı", "centre-frequency tuning in each band"))],
    dia=[[("RF giriş", "RF in", 1)], [("Anahtarlı LNA", "Switched LNA")], [("DSA", "DSA")], [("Ayarlı BPF", "Tuned BPF")], [("RF çıkış", "RF out", 1)]],
    dia_not=("Ayar elemanı hibrit: PIN anahtarlı bankalarla varaktörler. UHF doğrusallığı açık konu ve üst üste alt kartı belirliyor.",
             "Hybrid tuning element: varactors with PIN-switched banks. UHF linearity is the open item and drives the stacked sub-board."),
    ozet=[("Değerler tasarım hedefidir; layout sürüyor.", "Values are design targets; layout is in progress.")],
    tl=None, bars=None,
    vt=[(("Bant", "Band"), "30–512 MHz"), (("Kartlar", "Boards"), L("Ana kart + UHF alt kartı", "Main + UHF sub-board")), (("Durum", "Status"), L("Layout sürüyor", "Layout in progress"))],
    durum=("Layout sürüyor", "Layout in progress"), w=1,
))


def proje_sayfasi(p, i):
    def kf(x):
        v, lab = x
        if isinstance(v, tuple):
            v = L(*v)
        return f'<div><b>{v}</b><span>{LT(lab)}</span></div>'
    ks = list(p["k"])
    if p.get("k_en_override"):
        for j, en in p["k_en_override"].items():
            ks[j] = ((ks[j][0], en), ks[j][1])
    figs = "".join(kf(x) for x in ks)
    ozet = "".join(f"<p>{LT(o)}</p>" for o in p["ozet"])
    bars = ""
    if p.get("bars"):
        b = p["bars"]
        rows = ""
        for r in b["r"]:
            ad = LT(r[0]) if isinstance(r[0], tuple) else r[0]
            pct = max(2, 100 * r[1] / b["max"])
            d = ' class="d"' if len(r) > 3 else ""
            rows += f'<div class="bar"><span>{ad}</span><i{d} style="width:{pct:.1f}%"></i><b>{r[2]}</b></div>'
        bars = f'<h3 style="margin-top:26px">{LT(b["t"])}</h3><div class="bars">{rows}</div>'
    vt = "".join(f'<tr><td>{LT(a)}</td><td>{b}</td></tr>' for a, b in p["vt"])
    tl = ""
    if p.get("tl"):
        li = "".join(f'<li><small>{L(d, d.replace("Ara", "Dec").replace("Kas", "Nov"))}</small><b>{LT(h)}</b><p>{LT(t)}</p></li>' for d, h, t in p["tl"])
        tl = f'''<section class="band proc"><div class="in"><h2>{L("Gereksinim analizinden üretim paketine", "From requirements analysis to production package")}</h2>
<p class="lead">{L("Her aşama resmi bir onay kapısıyla tamamlandı. Aşağıdaki adımlar proje kayıtlarından derlenmiştir.", "Each phase was completed through a formal approval gate. The steps below are compiled from the project records.")}</p><ol class="tl2">{li}</ol></div></section>'''
    vid = ""
    if p["id"] in VIDEO:
        u = VIDEO[p["id"]]
        vid = f'''<div><h2>{L("Proje videosu", "Project video")}</h2><div class="vid"><iframe src="https://www.linkedin.com/embed/feed/update/{u}" title="LinkedIn video" loading="lazy" allowfullscreen></iframe>
<a href="https://www.linkedin.com/feed/update/{u}/" target="_blank" rel="noopener">{L("LinkedIn'de aç →", "Open on LinkedIn →")}</a></div></div>'''
    onceki = P[i - 1]
    sonraki = P[(i + 1) % len(P)]
    govde = f'''<section class="band ph"><div class="in">
 <div><a class="crumb" href="../index.html#portfoy">← {L("Portföy", "Portfolio")}</a><span class="tag">{p["tag"]}</span>
 <h1>{LT(p["h"])}</h1><p class="sub">{LT(p["sub"])}</p>
 <p class="st{' w' if p.get('w') else ''}" style="margin-top:20px;color:#fff">{LT(p["durum"])}</p></div>
 <img src="../img/{p["img"]}" alt="{html.escape(p["h"][0])}">
</div></section>
<section class="band"><div class="in">
 <div class="kfig">{figs}</div>
 <p class="note2">{L("Aksi belirtilmedikçe değerler benzetim sonuçları veya tasarım hedefleridir; ölçüm sonuçları ilk numunelerle birlikte yayımlanacaktır.", "Unless stated otherwise, figures are simulation results or design targets; measured results will be published with first articles.")}</p>
 <h2 style="margin-top:44px">{L("Blok şema", "Block diagram")}</h2>
 <div class="diabox">{diyagram(p["dia"], p["id"])}</div>
 <p class="note2">{LT(p["dia_not"])}</p>
 <div class="two" style="margin-top:44px">
  <div class="prose"><h2 style="margin-top:0">{L("Teknik değerlendirme", "Technical assessment")}</h2>{ozet}{bars}</div>
  <div><h2>{L("Doğrulama", "Verification")}</h2><table class="vt"><tbody>{vt}</tbody></table>
  <div class="bench"><b>●</b><span>{L("Ölçüm doğrulaması: ilk numuneler bekleniyor. Ölçüm sonuçları, benzetim sonuçlarıyla karşılaştırmalı olarak bu sayfada yayımlanacaktır.", "Measurement validation: awaiting first articles. Measured results will be published on this page in comparison with simulation.")}</span></div></div>
 </div>
</div></section>
{tl}
{f'<section class="band"><div class="in two">{vid}<div class="prose"><h2>{L("Benzer bir ihtiyacınız mı var?", "Do you have a similar requirement?")}</h2><p>{L("Başlamak için kısa bir şartname yeterlidir. Gereksinimlerinizi birlikte netleştirir, mimari seçenekleri ve takvimi içeren bir teklif sunarız.", "A short specification is enough to begin. We clarify your requirements together and submit a proposal covering architecture options and a schedule.")}</p><a class="btn p" href="../index.html#iletisim">{L("Teklif talep edin", "Request a proposal")}</a></div></div></section>' if vid else f'<section class="band" style="padding-top:0"><div class="in"><a class="btn p" href="../index.html#iletisim">{L("Benzer bir tasarım için teklif talep edin", "Request a proposal for a similar design")}</a></div></section>'}
<section class="band proc" style="padding-block:28px"><div class="in" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px">
 <a class="more" href="{onceki["id"]}.html">← {LT(onceki["h"])}</a><a class="more" href="{sonraki["id"]}.html">{LT(sonraki["h"])} →</a>
</div></section>'''
    sayfa(f"projeler/{p['id']}.html", p["h"][0], p["sub"][0], govde, "projeler")


for i, p in enumerate(P):
    proje_sayfasi(p, i)

# ---------------------------------------------------------------- araçlar
ARAC = f'''<section class="band ph" style="padding-block:clamp(40px,5vw,64px)"><div class="in" style="grid-template-columns:1fr">
<div><h1>{L("RF hesap araçları", "RF calculators")}</h1>
<p class="sub">{L("Tasarım ön hesapları için üç pratik araç. Sonuçlar ön tahmin niteliğindedir; nihai doğrulama benzetim ve ölçümle yapılmalıdır.", "Three practical tools for first-pass design calculations. Results are estimates; final verification should be done by simulation and measurement.")}</p>
<div class="btns" style="margin-top:22px"><a class="btn s" href="#eslestirme">{L("L-ağı eşleştirme", "L-network matching")}</a><a class="btn s" href="#kaskad">{L("Kaskad bütçesi", "Cascade budget")}</a><a class="btn s" href="#mikroserit">{L("Mikroşerit hat", "Microstrip line")}</a></div></div>
</div></section>
<section class="band"><div class="in">

<div class="tool" id="eslestirme">
 <h2>{L("L-ağı empedans eşleştirme", "L-network impedance matching")}</h2>
 <p class="lead">{L("Yük empedansını Z0'a iki reaktif elemanla eşleştirir; iki çözümü de eleman değerleriyle verir.", "Matches a load impedance to Z0 with two reactive elements and gives both solutions with component values.")}</p>
 <div class="tsm"><div>
  <div class="grid3">
   <label><span>R<sub>L</sub> (Ω)</span><input id="m-r" type="number" value="12.5" step="any"></label>
   <label><span>X<sub>L</sub> (Ω)</span><input id="m-x" type="number" value="-18" step="any"></label>
   <label><span>Z<sub>0</sub> (Ω)</span><input id="m-z0" type="number" value="50" step="any"></label>
   <label>f (MHz)<input id="m-f" type="number" value="2400" step="any"></label>
  </div>
  <div class="res" id="m-out"></div>
  <p class="note2">{L("Yöntem: Pozar, Microwave Engineering, 5.1. Kayıpsız ideal elemanlar; parazitikler dahil değil.", "Method: Pozar, Microwave Engineering, 5.1. Lossless ideal elements; parasitics not included.")}</p>
 </div>
 <svg id="msm" viewBox="-110 -110 220 220" role="img" aria-label="Smith abağında yük noktası"><g id="msm-g" class="g"></g><circle r="100" fill="none" stroke="currentColor" stroke-width="2"/><circle id="msm-p" r="5" fill="#00a99d"/><circle r="3" fill="currentColor" opacity=".5"/></svg>
 </div>
</div>

<div class="tool" id="kaskad">
 <h2>{L("Kaskad kazanç, NF ve OIP3 bütçesi", "Cascade gain, NF and OIP3 budget")}</h2>
 <p class="lead">{L("Kademeleri sırayla girin. Toplam NF Friis formülüyle, OIP3 kademe kazançlarına göre doğrusal toplamla hesaplanır.", "Enter the stages in order. Total NF uses the Friis formula; OIP3 is combined linearly using the stage gains.")}</p>
 <div class="scroll"><table class="cas"><thead><tr><th>{L("Kademe", "Stage")}</th><th>{L("Kazanç (dB)", "Gain (dB)")}</th><th>NF (dB)</th><th>OIP3 (dBm)</th><th></th></tr></thead><tbody id="c-body"></tbody></table></div>
 <div class="btns"><button class="tbtn" id="c-add" type="button">{L("+ Kademe ekle", "+ Add stage")}</button><button class="tbtn" id="c-ex" type="button">{L("Örnek alıcı zinciri", "Example receive chain")}</button></div>
 <div class="res" id="c-out" style="margin-top:18px"></div>
 <p class="note2">{L("Pasif kayıplı kademe için NF = kayıp, OIP3 boş bırakılabilir (çok yüksek kabul edilir).", "For a lossy passive stage, NF = loss; OIP3 can be left blank (treated as very high).")}</p>
</div>

<div class="tool" id="mikroserit">
 <h2>{L("Mikroşerit hat empedansı", "Microstrip line impedance")}</h2>
 <p class="lead">{L("Hat genişliğinden Z0 ve εeff, ya da hedef Z0'dan genişlik. Çeyrek dalga uzunluğunu da verir.", "Z0 and εeff from line width, or width from a target Z0. Also gives the quarter-wave length.")}</p>
 <div class="grid3">
  <label><span>ε<sub>r</sub></span><input id="s-er" type="number" value="3.66" step="any"></label>
  <label>h (mm)<input id="s-h" type="number" value="0.254" step="any"></label>
  <label>W (mm)<input id="s-w" type="number" value="0.55" step="any"></label>
  <label>f (GHz)<input id="s-f" type="number" value="10" step="any"></label>
  <label>{L("Hedef Z0 (Ω)", "Target Z0 (Ω)")}<input id="s-z" type="number" value="50" step="any"></label>
 </div>
 <div class="res" id="s-out"></div>
 <p class="note2">{L("Hammerstad yaklaşımı, iletken kalınlığı ve dispersiyon ihmal; hata tipik olarak %1–2. GCPW ve kalın bakır için EM çözücü kullanın.", "Hammerstad approximation, conductor thickness and dispersion neglected; typical error 1–2 %. Use an EM solver for GCPW and thick copper.")}</p>
</div>

</div></section>'''
sayfa("araclar/index.html", "RF hesap araçları", "L-ağı eşleştirme, kaskad NF/kazanç/OIP3 bütçesi ve mikroşerit hat hesabı.", ARAC, "araclar",
      '<script src="../js/araclar.js?v=' + CSS_V + '"></script>')

# ---------------------------------------------------------------- blog
BLOG = [
    dict(id="x-bant-pa-topolojisi", img="pcb-xpa3.webp", tarih="2026-12-13",
         h=("X-bant GaN güç yükselteçlerinde topoloji karşılaştırması", "Topology comparison for X-band GaN power amplifiers"),
         o=("Aynı GaN transistörle balanced, push-pull ve Wilkinson: çıkış gücü, verim ve giriş eşleşmesi arasındaki takas.",
            "Balanced, push-pull and Wilkinson with the same GaN transistor: the trade between output power, efficiency and input match."),
         g=[("p", ("İki kollu bir GaN güç katını birleştirmenin üç klasik yolu var ve her biri farklı bir şey vaat ediyor. Kâğıt üzerindeki karşılaştırmalar genelde farklı transistörler, farklı kartlar ve farklı ölçüm düzenleriyle yapılır; bu yüzden sonuç topolojiden çok diğer farkları yansıtır. XPA3'te bunu tersine çevirdik: üç kartta da aynı GaN HEMT, aynı bias, aynı RO4350B stackup ve aynı konnektörler. Tek değişken bölücü ve birleştirici.",
                     "There are three classic ways to combine a two-arm GaN power stage, and each promises something different. Comparisons on paper usually mix different transistors, boards and test setups, so the result reflects those differences more than topology. In XPA3 we turned that around: same GaN HEMT, same bias, same RO4350B stackup and connectors on all three boards. The only variable is the splitter and combiner.")),
            ("h", ("Balanced: eşleşmenin bedeli yok gibi", "Balanced: a match that seems free")),
            ("p", ("90° hibritlerle kurulan balanced yapıda iki koldan yansıyan dalgalar girişte birbirini götürür ve izole porttaki sonlandırmaya gider. Sonuç: kolların kendisi iyi eşleşmemiş olsa bile giriş S11 benzetimde −19.7 dB. Üç tasarımın içinde temiz giriş eşleşmesini koruyan tek yapı bu.",
                     "In the balanced structure built with 90° hybrids, waves reflected from the two arms cancel at the input and go to the termination on the isolated port. The result: input S11 of −19.7 dB in simulation even though the arms themselves are not well matched. Of the three designs, it is the only one that keeps a clean input match.")),
            ("h", ("Push-pull ve Wilkinson: verim önde, eşleşme geride", "Push-pull and Wilkinson: efficiency ahead, match behind")),
            ("p", ("180° rat-race balunlu push-pull ve eş fazlı Wilkinson, kol yansımalarını girişe geri gönderir; giriş S11 yaklaşık −5 dB'de kalıyor. Bunu −10 dB'ye çekmek mümkün, ama kayıplı eşleme taraması yaklaşık 5 dB kazanç kaybı gösterdi. Bu yüzden eşleşmeyi bıraktık ve kararı gerekçesiyle kayda geçirdik. Verimde ise Wilkinson %42 PAE ile önde.",
                     "Push-pull with 180° rat-race baluns and the in-phase Wilkinson send arm reflections back to the input; input S11 stays near −5 dB. Pulling it to −10 dB is possible, but a lossy-matching sweep showed about 5 dB of gain loss. So we left the match where it is and recorded the decision with its reasoning. On efficiency, Wilkinson leads with 42 % PAE.")),
            ("h", ("EM, fabrikadan önce", "EM, before the fab")),
            ("p", ("Devre benzetimi güçlü adayları belirledi; ancak nihai performansı belirleyen, üretilecek bakır geometrisidir. openEMS ile gerçek kart geometrisi üzerinden yaptığımız EM koşusu, bir alt yüz geçidinde zayıf eşleşmeyi (S11 −12.4 dB) ve dren tarafında zayıf bir eşlemeyi yakaladı. İkisi de üretim dosyası çıkmadan düzeltildi. Nihai karşılaştırma ölçümle yapılacak ve sonuçlar bu sayfada yayımlanacaktır.",
                     "Circuit simulation identified the strongest candidates; final performance, however, is set by the copper geometry that will be manufactured. An openEMS run on the real board geometry caught a weak match at a bottom-side crossover (S11 −12.4 dB) and a weak drain match. Both were fixed before production files went out. The final comparison will be made by measurement, and the results will be published on this page.")),
            ("p", ("Tüm değerler benzetimdir (kalibre GaN vekil modeli, Xyce harmonik denge).", "All figures are simulation (calibrated GaN surrogate model, Xyce harmonic balance)."))],
         proje="xpa3"),
    dict(id="iki-gunde-gnss-bolucu", img="gas4-izo.webp", tarih="2026-12-10",
         h=("Aktif GNSS bölücüde faz dengesi: EM doğrulamasının önemi", "Phase balance in an active GNSS splitter: why EM verification matters"),
         o=("Simetrik görünen bir Wilkinson ağacında faz dengesini bozan küçük bir kavşak ayrıntısı ve düzeltmesi.",
            "A small junction detail that broke phase balance in a symmetric-looking Wilkinson tree, and how it was fixed."),
         g=[("p", ("GAS-4, tek bir GNSS antenini dört alıcıya dağıtan aktif bir bölücü: girişte bir LNA, ardından iki kademeli Wilkinson ağacı. Dört çıkışın birbirine fazda ve genlikte çok yakın olması gerekiyor; çünkü bu tür bölücüler çoğu zaman aynı anteni paylaşan alıcılar arasında karşılaştırma yapılan sistemlerde kullanılır.",
                     "GAS-4 is an active splitter that feeds four receivers from one GNSS antenna: an LNA at the input, then a two-stage Wilkinson tree. The four outputs need to be very close in phase and amplitude, because such splitters are often used where receivers sharing one antenna are compared.")),
            ("h", ("Şematikte simetrik, bakırda değil", "Symmetric on paper, not in copper")),
            ("p", ("RF ağacını ayna simetrik çizdik ve dört yolun boyunu betikle eşitledik; şematik ve devre benzetimi kusursuzdu. EM'li kaskad ise faz dengesini 3.45° gösterdi. Tanı koşuları sorunu kavşak beslemelerinde buldu: besleme hattı kavşağa eksenden biraz kayık giriyordu ve bu, iki kola giden akımı hafifçe dengesizleştiriyordu.",
                     "We drew the RF tree mirror-symmetric and equalised the four path lengths by script; schematic and circuit simulation were flawless. The EM cascade, however, showed 3.45° of phase imbalance. Diagnostic runs located the problem at the junction feeds: the feed line entered the junction slightly off-axis, which unbalanced the current into the two arms.")),
            ("h", ("Düzeltme", "The fix")),
            ("p", ("Beslemeleri eksen boyunca hizaladık, toprak via'larını aynaladık ve kolları yeniden boyladık. Faz dengesi 0.011°'ye, son kart geometrisinde 0.015°'ye indi; genlik dengesi 0.002 dB. Dört RF yolu arasındaki boy farkı 8 µm.",
                     "We aligned the feeds along the axis, mirrored the ground vias and re-sized the arms. Phase balance dropped to 0.011°, and 0.015° in the final board geometry; amplitude balance 0.002 dB. The length mismatch between the four RF paths is 8 µm.")),
            ("p", ("Bu hata üretimden dönen bir kartta fark edilseydi, ek bir revizyon ve haftalarca gecikme anlamına gelirdi. Benzetim aşamasında tespit edildiği için proje iki günlük takvim içinde tamamlandı: 30 izlenebilir gereksinim, 47 kayıtlı karar, ERC/DRC 0 ve tam üretim paketi.",
                     "Had it surfaced on a board back from manufacturing, it would have meant an additional revision and weeks of delay. Caught in simulation, the project was completed within a two-day schedule: 30 traced requirements, 47 recorded decisions, ERC/DRC 0 and a full production package.")),
            ("p", ("Değerler benzetimdir (Qucs-S kaskadı, openEMS).", "Figures are simulation (Qucs-S cascade, openEMS)."))],
         proje="gas4"),
]

for b in BLOG:
    g = ""
    for t, x in b["g"]:
        g += f"<h2>{LT(x)}</h2>" if t == "h" else f"<p>{LT(x)}</p>"
    pj = next(p for p in P if p["id"] == b["proje"])
    govde = f'''<section class="band ph" style="padding-block:clamp(40px,5vw,72px)"><div class="in">
<div><a class="crumb" href="index.html">← Blog</a><span class="tag">{b["tarih"]}</span><h1>{LT(b["h"])}</h1><p class="sub">{LT(b["o"])}</p></div>
<img src="../img/{b["img"]}" alt=""></div></section>
<section class="band"><article class="blog">{g}
<p><a class="more" href="../projeler/{pj["id"]}.html">{L("Proje sayfası", "Project page")}: {LT(pj["h"])} →</a></p></article></section>'''
    sayfa(f"blog/{b['id']}.html", b["h"][0], b["o"][0], govde, "blog")

kart = "".join(f'''<a class="post" href="{b["id"]}.html"><img src="../img/{b["img"]}" alt=""><div><small>{b["tarih"]}</small><h3>{LT(b["h"])}</h3><p>{LT(b["o"])}</p></div></a>''' for b in BLOG)
sayfa("blog/index.html", "Blog", "Rezona teknik notları: RF tasarım, benzetim ve doğrulama.",
      f'''<section class="band ph" style="padding-block:clamp(40px,5vw,64px)"><div class="in" style="grid-template-columns:1fr"><div><h1>{L("Teknik yayınlar", "Technical publications")}</h1>
<p class="sub">{L("Projelerimizden teknik değerlendirmeler, tasarım kararlarının gerekçeleri ve doğrulama sürecinden bulgular.", "Technical assessments from our projects, the rationale behind design decisions and findings from our verification process.")}</p></div></div></section>
<section class="band"><div class="in"><div class="posts">{kart}</div></div></section>''', "blog")

# ana sayfa için blog/teaser verisi
open(os.path.join(KOK, "_araclar", "son_yazilar.txt"), "w").write("\n".join(b["id"] for b in BLOG))
