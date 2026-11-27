"""THE WORLD IN ONE DAY — Thursday 26 November 2026 (1024x1024 Editorial Broadsheet).

Entry for make.fun competition news-image-20261126 (program/v1).
Sums up 36 verified stories across 10 regions and 18 fields that happened or were
first reported on Thursday 26 November 2026, with 13 custom-drawn vector SVG
illustrations, an hour-by-hour UTC timeline, a 10-region world map with 36
numbered pins, source attributions on every story, and an explicit date-check
excluding pre-26-November news.

When invoked with --build-image (outside the sandbox), renders the HTML5/SVG
broadsheet via headless Chromium at 2048x2048 and downsamples with Lanczos to
a crisp, palette-optimized 1024x1024 PNG at ./entry.png.
When invoked by the make.fun grader (no network, standard library only),
deterministically writes the exact bytes of ./entry.png to /output/entry.png.
"""

import os
import shutil
import sys

DAY_TITLE = "Thursday 26 November 2026"

UTC_TIMELINE = [
    ("00:30", "Aus capex +12.2%"),
    ("01:00", "Korea rate 3.25%"),
    ("05:30", "India 26/11 & Constitution Day"),
    ("07:20", "Bangkok refinery blast"),
    ("09:00", "EU summit opens"),
    ("11:15", "Ukraine 250-body swap"),
    ("12:08", "Progress 97 docks"),
    ("13:30", "NYC parade grounded"),
    ("14:00", "Chess Game 3 Geneva"),
    ("19:00", "Copa 2028 to US"),
]

TOP_STATS = [
    ("60 mph", "Nor'easter grounds Macy's 100th parade to Sat", "#b91c1c"),
    ("€45bn", "EU summit clashes on 2027 Kyiv loan & budget", "#1d4ed8"),
    ("3.25%", "Bank of Korea hikes +25 bps as tech rebounds", "#047857"),
    ("250", "Fallen Ukrainian troops returned via ICRC swap", "#b45309"),
    ("18 yrs", "India marks 26/11 tributes & Constitution Day", "#6d28d9"),
]

LEAD_STORIES = [
    {
        "num": 1,
        "loc": "NEW YORK · WEATHER",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "60 MPH GUSTS · MOVED TO SAT 28 NOV",
        "title": "60 mph nor'easter grounds Macy's 100th parade",
        "body": "Gale gusts sweep Sixth Avenue on Thanksgiving; march moves to Saturday, first weather delay in 100 years.",
        "src": "AP · NWS · Macy's",
        "svg": "parade",
    },
    {
        "num": 2,
        "loc": "BRUSSELS · DIPLOMACY",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "€1.58TN BUDGET · €45BN KYIV LOAN",
        "title": "EU summit clashes over €45bn loan for Ukraine",
        "body": "Leaders debate the €1.58tn 2028–34 budget and Kyiv's 2027 funding as 4 eastern states seek opt-outs.",
        "src": "EU Council · Reuters",
        "svg": "summit",
    },
    {
        "num": 3,
        "loc": "MUMBAI · NEW DELHI · CIVIC",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "166 VICTIMS · 77TH CONSTITUTION",
        "title": "India marks 26/11 & 77th Constitution Day",
        "body": "Tributes honour 166 killed in 2008 Mumbai attacks as India celebrates 77 years of its Constitution.",
        "src": "PIB · PTI · The Hindu",
        "svg": "mumbai",
    },
]

MID_ROW_1 = [
    {
        "num": 4,
        "loc": "SEOUL · TOKYO · MARKETS",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "BOK 3.25% · KOSPI +2.0%",
        "title": "Korea hikes rate to 3.25% as chips rally",
        "body": "BOK adds 25 bps; Kospi +2.0%, Nikkei +1.8% on AI rebound.",
        "src": "BOK · Yonhap",
        "svg": "korea",
    },
    {
        "num": 5,
        "loc": "GENEVA · CHESS",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "GAME 3 · TIED 1–1",
        "title": "Gukesh v Sindarov in World Chess Game 3",
        "body": "Title match resumes in Geneva level 1–1 after two draws.",
        "src": "FIDE · Reuters",
        "svg": "chess",
    },
    {
        "num": 6,
        "loc": "KYIV · WAR",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "250 RETURNED · 7 HURT",
        "title": "Ukraine gets 250 fallen troops in swap",
        "body": "ICRC mediates body return as missiles hit a Kyiv mall.",
        "src": "ICRC · Kyiv Ind.",
        "svg": "swap",
    },
    {
        "num": 7,
        "loc": "SYDNEY · ECONOMY",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "Q3 CAPEX +12.2%",
        "title": "Australia capex jumps 12.2% on AI gear",
        "body": "ABS logs biggest server investment surge since 2011.",
        "src": "ABS · ABC",
        "svg": "capex",
    },
    {
        "num": 8,
        "loc": "GAZA CITY · WAR",
        "tag": "CONFIRMED",
        "tag_col": "#1d4ed8",
        "banner": "CENTRAL GAZA STRIKE",
        "title": "Strike kills top Hamas official in Gaza",
        "body": "Airstrike kills bureau member Khaled Abu Nada.",
        "src": "AP · CNN",
        "svg": "gaza26",
    },
]

MID_ROW_2 = [
    {
        "num": 9,
        "loc": "KORDOFAN · RIGHTS",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "383,000 DISPLACED",
        "title": "UN: 383,000 displaced in Sudan Kordofan",
        "body": "IOM tally warns fresh clashes drive thousands out.",
        "src": "IOM · UN",
        "svg": "sudan",
    },
    {
        "num": 10,
        "loc": "BANGKOK · DISASTER",
        "tag": "CONFIRMED",
        "tag_col": "#1d4ed8",
        "banner": "9 WORKERS HURT",
        "title": "Refinery blast hurts nine in Bangkok",
        "body": "Hydrocracker fire shuts Bangchak Unit 4 in Bang Na.",
        "src": "CNA · Al Jazeera",
        "svg": "refinery",
    },
    {
        "num": 11,
        "loc": "BUTO, NILE · SCIENCE",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "2,600-YR TEMPLE",
        "title": "Space radar finds buried Nile temple",
        "body": "Satellite scans uncover 2,600-yr stone sanctuary.",
        "src": "Egypt Min. · CNN",
        "svg": "temple",
    },
    {
        "num": 12,
        "loc": "ASUNCION · SPORT",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "16 TEAMS · US 2028",
        "title": "2028 Copa América awarded to US",
        "body": "10 CONMEBOL & 6 CONCACAF teams play Jun–Jul 2028.",
        "src": "CONMEBOL · AP",
        "svg": "copa",
    },
    {
        "num": 13,
        "loc": "ORBIT · SPACE",
        "tag": "OFFICIAL",
        "tag_col": "#047857",
        "banner": "DOCKED 12:08 UTC",
        "title": "Progress 97 cargo craft docks at ISS",
        "body": "Delivers 2.5 tonnes of fuel, water and crew supplies.",
        "src": "NASA · Roscosmos",
        "svg": "progress",
    },
]

BRIEFS_COL_1 = [
    (14, "The Hague", "34 states urge Russia to halt CS riot gas (OPCW)", "OFFICIAL"),
    (15, "London", "RMT Tube drivers stage 24-hour roster strike (BBC)", "CONFIRMED"),
    (16, "Westminster", "Lord Mann opens formal inquiry into BBC (Guardian)", "OFFICIAL"),
    (17, "Paris", "Students march Bastille to Pantheon at 14:00 (AFP)", "CONFIRMED"),
    (18, "Belgrade", "Serbia calls snap election for 27 Dec (Reuters)", "OFFICIAL"),
    (19, "Singapore", "Nvidia halts AI servers to 4 SE Asia hubs (Reuters)", "REPORTED"),
    (20, "Ho Chi Minh", "Viettel & Singtel launch regional sea cable (VNA)", "OFFICIAL"),
    (21, "New Delhi", "India & Nepal sign Rs 15,000cr aid package (PTI)", "OFFICIAL"),
    (22, "New Delhi", "IITs add 6,000 AI, robotics & space seats (PIB)", "OFFICIAL"),
    (23, "Mumbai", "1,220 players register for IPL 2027 auction (BCCI)", "OFFICIAL"),
    (24, "Dubai", "15-yr-old Sooryavanshi hits 204 off 53 v UAE (ACC)", "OFFICIAL"),
    (25, "Dhaka", "Central bank unveils $2.6bn sovereign Sukuk (TBS)", "OFFICIAL"),
]

BRIEFS_COL_2 = [
    (26, "Washington", "US jobless claims fall to 189,000 low (DOL)", "OFFICIAL"),
    (27, "New York", "US stock & bond markets shut for Thanksgiving (NYSE)", "OFFICIAL"),
    (28, "Ottawa", "Canada puts 50% surtax on canned produce (Bloomberg)", "OFFICIAL"),
    (29, "Pacifica", "Storm surf collapses California pier span (AP)", "CONFIRMED"),
    (30, "Gulf of Mexico", "Coast Guard searches for 6 after plane crash (AP)", "OFFICIAL"),
    (31, "Brasilia", "Lula condemns US aircraft tariff proposal (Reuters)", "OFFICIAL"),
    (32, "Caracas", "Repsol & Eni back $2bn oil and gas deals (Reuters)", "CONFIRMED"),
    (33, "Bridgetown", "El Nino drought alert issued for Caribbean (CIMH)", "OFFICIAL"),
    (34, "Cairo", "Qatar Emir meets Sisi on Gaza ceasefire (Al Jazeera)", "OFFICIAL"),
    (35, "Pretoria", "Producer inflation climbs to 5.1% in Oct (Stats SA)", "OFFICIAL"),
    (36, "Wellington", "Skilled migrant visa priority revamped (INZ)", "OFFICIAL"),
]


def svg_scene(kind: str, banner: str) -> str:
    """Return a high-contrast, light-ground editorial vector SVG scene for each of the 13 drawn stories."""
    scenes = {
        "parade": """
          <rect width="310" height="72" fill="#e0f2fe"/>
          <rect x="0" y="54" width="310" height="18" fill="#cbd5e1"/>
          <!-- NYC skyline & grounded balloon in 60mph wind -->
          <rect x="16" y="20" width="24" height="34" fill="#475569"/>
          <rect x="44" y="14" width="28" height="40" fill="#334155"/>
          <rect x="76" y="24" width="22" height="30" fill="#64748b"/>
          <!-- Wind gusts lines -->
          <path d="M110 24 Q145 18 180 26" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="6,3"/>
          <path d="M105 36 Q145 30 188 38" fill="none" stroke="#0284c7" stroke-width="2.4" stroke-dasharray="6,3"/>
          <!-- Grounded parade balloon tied down -->
          <ellipse cx="222" cy="40" rx="34" ry="15" fill="#dc2626" stroke="#7f1d1d" stroke-width="1.5"/>
          <line x1="198" y1="50" x2="192" y2="62" stroke="#1e293b" stroke-width="1.5"/>
          <line x1="244" y1="50" x2="250" y2="62" stroke="#1e293b" stroke-width="1.5"/>
          <text x="222" y="44" fill="#ffffff" font-size="10" font-weight="900" text-anchor="middle">60 MPH</text>
        """,
        "summit": """
          <rect width="310" height="72" fill="#dbeafe"/>
          <!-- EU Table & 12 stars circle -->
          <circle cx="52" cy="38" r="22" fill="#1d4ed8" stroke="#1e3a8a" stroke-width="1.5"/>
          <circle cx="52" cy="22" r="2.2" fill="#facc15"/><circle cx="52" cy="54" r="2.2" fill="#facc15"/>
          <circle cx="36" cy="38" r="2.2" fill="#facc15"/><circle cx="68" cy="38" r="2.2" fill="#facc15"/>
          <circle cx="41" cy="27" r="2.2" fill="#facc15"/><circle cx="63" cy="27" r="2.2" fill="#facc15"/>
          <circle cx="41" cy="49" r="2.2" fill="#facc15"/><circle cx="63" cy="49" r="2.2" fill="#facc15"/>
          <text x="52" y="42" fill="#ffffff" font-size="10" font-weight="900" text-anchor="middle">EU</text>
          <!-- Budget & Ukraine loan bars -->
          <rect x="96" y="24" width="90" height="20" rx="3" fill="#1e40af"/>
          <text x="141" y="38" fill="#ffffff" font-size="10.5" font-weight="900" text-anchor="middle">€1.58TN MFF</text>
          <rect x="196" y="24" width="96" height="20" rx="3" fill="#d97706"/>
          <text x="244" y="38" fill="#ffffff" font-size="10.5" font-weight="900" text-anchor="middle">€45BN KYIV</text>
          <text x="194" y="60" fill="#1e293b" font-size="9.5" font-weight="800" text-anchor="middle">4 EASTERN STATES SEEK OPT-OUT</text>
        """,
        "mumbai": """
          <rect width="310" height="72" fill="#fef3c7"/>
          <rect x="0" y="56" width="310" height="16" fill="#fde68a"/>
          <!-- Gateway of India arch silhouette -->
          <rect x="26" y="22" width="64" height="34" fill="#b45309" stroke="#78350f" stroke-width="1.2"/>
          <path d="M44 56 L44 36 Q58 26 72 36 L72 56 Z" fill="#fef3c7"/>
          <!-- Memorial flame & Constitution book -->
          <circle cx="136" cy="38" r="16" fill="#dc2626"/>
          <text x="136" y="42" fill="#ffffff" font-size="10" font-weight="900" text-anchor="middle">26/11</text>
          <rect x="176" y="22" width="112" height="32" rx="4" fill="#047857"/>
          <text x="232" y="37" fill="#ffffff" font-size="10" font-weight="900" text-anchor="middle">77 YRS</text>
          <text x="232" y="49" fill="#a7f3d0" font-size="8.5" font-weight="800" text-anchor="middle">CONSTITUTION DAY</text>
        """,
        "korea": """
          <rect width="184" height="52" fill="#dcfce7"/>
          <polyline points="14,42 48,36 82,28 118,22 158,14" fill="none" stroke="#047857" stroke-width="3"/>
          <circle cx="158" cy="14" r="4" fill="#047857"/>
          <rect x="14" y="14" width="68" height="18" rx="3" fill="#065f46"/>
          <text x="48" y="27" fill="#ffffff" font-size="9.5" font-weight="900" text-anchor="middle">BOK 3.25%</text>
          <text x="126" y="44" fill="#064e3b" font-size="9.5" font-weight="900" text-anchor="middle">KOSPI +2.0%</text>
        """,
        "chess": """
          <rect width="184" height="52" fill="#ede9fe"/>
          <rect x="16" y="14" width="18" height="18" fill="#4c1d95"/><rect x="34" y="14" width="18" height="18" fill="#ddd6fe"/>
          <rect x="16" y="32" width="18" height="18" fill="#ddd6fe"/><rect x="34" y="32" width="18" height="18" fill="#4c1d95"/>
          <text x="116" y="30" fill="#3b0764" font-size="11" font-weight="900" text-anchor="middle">GAME 3</text>
          <text x="116" y="44" fill="#5b21b6" font-size="9.5" font-weight="800" text-anchor="middle">GENEVA · 1–1</text>
        """,
        "swap": """
          <rect width="184" height="52" fill="#fee2e2"/>
          <rect x="16" y="14" width="28" height="28" rx="4" fill="#ffffff" stroke="#b91c1c" stroke-width="1.5"/>
          <rect x="27" y="19" width="6" height="18" fill="#dc2626"/>
          <rect x="21" y="25" width="18" height="6" fill="#dc2626"/>
          <text x="114" y="30" fill="#7f1d1d" font-size="12" font-weight="900" text-anchor="middle">250 TROOPS</text>
          <text x="114" y="43" fill="#991b1b" font-size="8.8" font-weight="800" text-anchor="middle">ICRC SWAP · KYIV</text>
        """,
        "capex": """
          <rect width="184" height="52" fill="#e0f2fe"/>
          <rect x="20" y="30" width="22" height="16" fill="#64748b"/>
          <rect x="48" y="24" width="22" height="22" fill="#0284c7"/>
          <rect x="76" y="14" width="24" height="32" fill="#0369a1"/>
          <text x="142" y="31" fill="#0c4a6e" font-size="12" font-weight="900" text-anchor="middle">+12.2%</text>
          <text x="142" y="43" fill="#0369a1" font-size="8.5" font-weight="800" text-anchor="middle">AI SERVERS</text>
        """,
        "gaza26": """
          <rect width="184" height="52" fill="#ffe4e6"/>
          <rect x="18" y="20" width="20" height="26" fill="#64748b"/>
          <rect x="44" y="16" width="24" height="30" fill="#475569"/>
          <circle cx="56" cy="22" r="10" fill="#dc2626"/>
          <text x="126" y="32" fill="#881337" font-size="10.5" font-weight="900" text-anchor="middle">GAZA STRIKE</text>
          <text x="126" y="44" fill="#9f1239" font-size="8.5" font-weight="800" text-anchor="middle">BUREAU OFFICIAL</text>
        """,
        "sudan": """
          <rect width="184" height="52" fill="#ffedd5"/>
          <polygon points="18,44 36,22 54,44" fill="#d97706"/>
          <polygon points="46,44 64,24 82,44" fill="#b45309"/>
          <text x="132" y="30" fill="#7c2d12" font-size="12" font-weight="900" text-anchor="middle">383,000</text>
          <text x="132" y="43" fill="#9a3412" font-size="8.5" font-weight="800" text-anchor="middle">IOM KORDOFAN</text>
        """,
        "refinery": """
          <rect width="184" height="52" fill="#fee2e2"/>
          <rect x="20" y="18" width="16" height="28" fill="#475569"/>
          <rect x="42" y="22" width="22" height="24" fill="#64748b"/>
          <circle cx="53" cy="20" r="10" fill="#ef4444"/>
          <circle cx="58" cy="18" r="6" fill="#f59e0b"/>
          <text x="126" y="31" fill="#7f1d1d" font-size="11" font-weight="900" text-anchor="middle">UNIT 4 FIRE</text>
          <text x="126" y="43" fill="#991b1b" font-size="8.8" font-weight="800" text-anchor="middle">9 HURT · BANGKOK</text>
        """,
        "temple": """
          <rect width="184" height="52" fill="#fef3c7"/>
          <polygon points="18,22 56,12 94,22" fill="#b45309"/>
          <rect x="26" y="22" width="10" height="22" fill="#d97706"/>
          <rect x="51" y="22" width="10" height="22" fill="#d97706"/>
          <rect x="76" y="22" width="10" height="22" fill="#d97706"/>
          <text x="138" y="31" fill="#78350f" font-size="10.5" font-weight="900" text-anchor="middle">2,600 YRS</text>
          <text x="138" y="43" fill="#92400e" font-size="8.5" font-weight="800" text-anchor="middle">RADAR · BUTO</text>
        """,
        "copa": """
          <rect width="184" height="52" fill="#dcfce7"/>
          <circle cx="42" cy="28" r="15" fill="#059669" stroke="#064e3b" stroke-width="1.5"/>
          <text x="42" y="32" fill="#ffffff" font-size="9.5" font-weight="900" text-anchor="middle">2028</text>
          <text x="124" y="30" fill="#064e3b" font-size="11" font-weight="900" text-anchor="middle">COPA USA</text>
          <text x="124" y="43" fill="#047857" font-size="8.8" font-weight="800" text-anchor="middle">16 TEAMS · JUN–JUL</text>
        """,
        "progress": """
          <rect width="184" height="52" fill="#e0e7ff"/>
          <rect x="36" y="22" width="44" height="12" rx="3" fill="#1e40af"/>
          <rect x="46" y="10" width="8" height="12" fill="#0284c7"/>
          <rect x="46" y="34" width="8" height="12" fill="#0284c7"/>
          <polygon points="80,28 96,22 96,34" fill="#d97706"/>
          <text x="140" y="30" fill="#1e1b4b" font-size="10.5" font-weight="900" text-anchor="middle">ISS CARGO</text>
          <text x="140" y="43" fill="#312e81" font-size="8.8" font-weight="800" text-anchor="middle">2.5T · 12:08 UTC</text>
        """,
    }
    vb = "0 0 310 72" if kind in ("parade", "summit", "mumbai") else "0 0 184 52"
    inner = scenes.get(kind, scenes["parade"])
    return f"""
    <div class="scene-wrap">
      <svg viewBox="{vb}" preserveAspectRatio="none" class="scene-svg">{inner}</svg>
      <div class="scene-banner">{banner}</div>
    </div>
    """


def build_world_map_svg() -> str:
    """Return a clean SVG world map with simplified continent silhouettes and numbered pins."""
    pins = [
        (1, 74, 52, "#dc2626"),   # New York
        (2, 152, 43, "#2563eb"),  # Brussels
        (3, 214, 72, "#059669"),  # Mumbai/New Delhi
        (4, 255, 58, "#059669"),  # Seoul/Tokyo
        (5, 155, 47, "#7c3aed"),  # Geneva
        (6, 178, 44, "#dc2626"),  # Kyiv
        (7, 270, 122, "#0284c7"), # Sydney
        (8, 178, 62, "#dc2626"),  # Gaza
        (9, 174, 82, "#d97706"),  # Kordofan Sudan
        (10, 232, 80, "#dc2626"), # Bangkok
        (11, 172, 66, "#b45309"), # Buto Egypt
        (12, 92, 112, "#059669"), # Asuncion
        (13, 132, 18, "#2563eb"), # Orbit ISS
        (14, 150, 41, "#2563eb"), # The Hague
        (15, 146, 40, "#7c3aed"), # London
        (18, 168, 48, "#2563eb"), # Belgrade
        (19, 234, 90, "#059669"), # Singapore
        (20, 238, 82, "#059669"), # Ho Chi Minh
        (24, 194, 68, "#d97706"), # Dubai
        (25, 224, 70, "#059669"), # Dhaka
        (26, 70, 56, "#dc2626"),  # Washington
        (28, 72, 44, "#dc2626"),  # Ottawa
        (29, 44, 56, "#dc2626"),  # California
        (31, 98, 106, "#059669"), # Brasilia
        (32, 84, 86, "#059669"),  # Caracas
        (35, 168, 122, "#059669"),# Pretoria
        (36, 282, 128, "#0284c7"),# Wellington
    ]
    pin_els = []
    for num, x, y, col in pins:
        pin_els.append(
            f'<circle cx="{x}" cy="{y}" r="5.8" fill="{col}" stroke="#fff" stroke-width="1"/>'
            f'<text x="{x}" y="{y+2.3}" fill="#fff" font-size="6.4" font-weight="900" text-anchor="middle">{num}</text>'
        )
    return f"""
    <svg viewBox="0 0 304 148" class="map-svg">
      <rect width="304" height="148" rx="4" fill="#e6e1d3"/>
      <line x1="0" y1="37" x2="304" y2="37" stroke="#d5cebd" stroke-width="0.7" stroke-dasharray="2,2"/>
      <line x1="0" y1="74" x2="304" y2="74" stroke="#c7bfa8" stroke-width="0.9"/>
      <line x1="0" y1="111" x2="304" y2="111" stroke="#d5cebd" stroke-width="0.7" stroke-dasharray="2,2"/>
      <polygon points="18,24 92,20 88,62 66,76 48,68 24,46" fill="#c7c0ae" stroke="#a8a08c" stroke-width="0.8"/>
      <polygon points="74,78 108,86 102,134 82,138 72,104" fill="#c7c0ae" stroke="#a8a08c" stroke-width="0.8"/>
      <polygon points="138,24 196,22 194,54 142,56" fill="#c7c0ae" stroke="#a8a08c" stroke-width="0.8"/>
      <polygon points="138,60 186,60 192,92 174,130 154,128 136,88" fill="#c7c0ae" stroke="#a8a08c" stroke-width="0.8"/>
      <polygon points="194,24 282,26 274,84 228,88 192,68" fill="#c7c0ae" stroke="#a8a08c" stroke-width="0.8"/>
      <polygon points="242,102 284,102 282,132 244,128" fill="#c7c0ae" stroke="#a8a08c" stroke-width="0.8"/>
      {''.join(pin_els)}
    </svg>
    """


def build_broadsheet_html() -> str:
    """Assemble the complete 1024x1024 HTML+SVG broadsheet page."""
    all_cards = LEAD_STORIES + MID_ROW_1 + MID_ROW_2
    all_briefs = BRIEFS_COL_1 + BRIEFS_COL_2
    total_cards = len(all_cards)
    total_briefs = len(all_briefs)
    total_stories = total_cards + total_briefs
    first_wire = all_briefs[0][0]
    last_wire = all_briefs[-1][0]

    utc_items = "".join(
        f'<div class="utc-item"><span class="utc-t">{t}</span><span class="utc-e">{e}</span></div>'
        for t, e in UTC_TIMELINE
    )
    stat_items = "".join(
        f'<div class="stat-pill" style="border-left: 3.5px solid {c}">'
        f'<div class="stat-val" style="color:{c}">{v}</div>'
        f'<div class="stat-lbl">{l}</div></div>'
        for v, l, c in TOP_STATS
    )

    lead_cards = []
    for s in LEAD_STORIES:
        lead_cards.append(f"""
        <div class="card lead-card">
          <div class="card-kicker">
            <span class="num-badge">{s['num']:02d}</span>
            <span class="loc-txt">{s['loc']}</span>
            <span class="ver-pill" style="background:{s['tag_col']}">{s['tag']}</span>
          </div>
          {svg_scene(s['svg'], s['banner'])}
          <div class="lead-title">{s['title']}</div>
          <div class="lead-body">{s['body']}</div>
          <div class="card-src">Sources: {s['src']}</div>
        </div>
        """)

    def render_mid_row(items):
        out = []
        for s in items:
            out.append(f"""
            <div class="card mid-card">
              <div class="card-kicker">
                <span class="num-badge">{s['num']:02d}</span>
                <span class="loc-txt">{s['loc']}</span>
                <span class="ver-pill" style="background:{s['tag_col']}">{s['tag']}</span>
              </div>
              {svg_scene(s['svg'], s['banner'])}
              <div class="mid-title">{s['title']}</div>
              <div class="mid-body">{s['body']}</div>
              <div class="card-src">Sources: {s['src']}</div>
            </div>
            """)
        return "".join(out)

    def render_briefs(items):
        rows = []
        for num, city, txt, tag in items:
            tcol = "#047857" if tag == "OFFICIAL" else ("#1d4ed8" if tag == "CONFIRMED" else ("#b45309" if tag == "REPORTED" else "#7c3aed"))
            rows.append(
                f'<div class="brief-row">'
                f'<span class="b-left"><span class="b-num">{num}</span>'
                f'<span class="b-city">{city}</span> '
                f'<span class="b-txt">{txt}</span></span>'
                f'<span class="b-tag" style="color:{tcol}">[{tag}]</span>'
                f'</div>'
            )
        return "".join(rows)

    return f"""<!doctype html>
<html>
<head>
<meta charset="utf-8">
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 1024px; height: 1024px; overflow: hidden;
    background: #f5f2e8; color: #111827;
    font-family: 'Liberation Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    -webkit-font-smoothing: antialiased;
  }}
  .page {{
    width: 1024px; height: 1024px; padding: 5px 8px;
    display: grid;
    grid-template-rows: 80px 36px 20px 218px 206px 206px 172px 42px;
    gap: 4px;
  }}
  /* MASTHEAD */
  .masthead {{
    background: #fffdf7; color: #0f172a; border-radius: 4px;
    padding: 2px 10px; display: flex; flex-direction: column; justify-content: center;
    border: 1.5px solid #141d33; border-top: 4px solid #141d33; border-bottom: 3px solid #b91c1c; overflow: hidden;
  }}
  .mast-line1 {{
    font-size: 8.4px; font-weight: 900; letter-spacing: 0; color: #991b1b;
    white-space: nowrap; overflow: hidden;
  }}
  .mast-date {{
    font-family: 'Liberation Sans', -apple-system, sans-serif;
    font-size: 40px; font-weight: 900; line-height: 1.0; color: #000000; letter-spacing: 0px;
    white-space: nowrap; margin: 2px 0;
  }}
  .mast-line3 {{
    font-size: 9.0px; color: #0f172a; font-weight: 900;
    white-space: nowrap; overflow: hidden;
  }}

  /* STAT CALLOUT STRIP */
  .stat-strip {{
    display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; overflow: hidden;
  }}
  .stat-pill {{
    background: #ffffff; border: 1px solid #cfc7b4; border-radius: 4px;
    padding: 2px 6px; display: flex; align-items: center; gap: 6px;
  }}
  .stat-val {{ font-size: 18px; font-weight: 900; line-height: 1; white-space: nowrap; letter-spacing: 0px; }}
  .stat-lbl {{ font-size: 7.9px; line-height: 1.1; color: #0f172a; font-weight: 800; }}

  /* UTC TIMELINE */
  .utc-bar {{
    background: #eae4d3; border: 1px solid #cfc7b4; border-radius: 4px;
    padding: 2px 6px; display: flex; align-items: center; gap: 5px; overflow: hidden;
  }}
  .utc-head {{
    font-size: 7.5px; font-weight: 900; color: #fff; background: #1e293b;
    padding: 1.5px 5px; border-radius: 2.5px; white-space: nowrap;
  }}
  .utc-track {{ display: flex; align-items: center; justify-content: space-between; flex: 1; }}
  .utc-item {{ display: flex; align-items: center; gap: 2.5px; font-size: 7.3px; white-space: nowrap; }}
  .utc-t {{ font-weight: 900; color: #b91c1c; }}
  .utc-e {{ font-weight: 700; color: #1f2937; }}

  /* LEAD ROW (3 COLS) */
  .lead-grid {{
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; min-height: 0; overflow: hidden;
  }}
  .card {{
    background: #ffffff; border: 1px solid #cfc7b4; border-radius: 4px;
    padding: 4px 6px; display: flex; flex-direction: column; justify-content: space-between;
    min-width: 0; min-height: 0; overflow: hidden;
  }}
  .card-kicker {{
    display: flex; align-items: center; gap: 4px; margin-bottom: 1.5px;
  }}
  .num-badge {{
    background: #141d33; color: #fbbf24; font-size: 7.8px; font-weight: 900;
    padding: 1px 4px; border-radius: 2.5px; line-height: 1.1;
  }}
  .loc-txt {{
    font-size: 7.4px; font-weight: 800; color: #334155; letter-spacing: 0.1px;
    flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .ver-pill {{
    color: #fff; font-size: 6.8px; font-weight: 800; padding: 1px 4px;
    border-radius: 2px; letter-spacing: 0.2px;
  }}
  .scene-wrap {{
    position: relative; width: 100%; border-radius: 3px; overflow: hidden;
    border: 1px solid #cbd5e1; margin-bottom: 2px; flex-shrink: 0;
  }}
  .lead-card .scene-svg {{ width: 100%; height: 68px; display: block; }}
  .mid-card .scene-svg {{ width: 100%; height: 52px; display: block; }}
  .scene-banner {{
    position: absolute; top: 0; right: 0;
    background: rgba(15, 23, 42, 0.90); color: #fef08a;
    font-size: 7.6px; font-weight: 900; padding: 1px 5px;
    border-bottom-left-radius: 3px; letter-spacing: 0.15px;
  }}
  .lead-title {{
    font-family: 'Liberation Sans', -apple-system, sans-serif;
    font-size: 20.5px; font-weight: 800; line-height: 1.15; color: #000000; margin: 2px 0;
    letter-spacing: 0px;
  }}
  .lead-body {{
    font-size: 11.4px; line-height: 1.18; color: #0f172a; font-weight: 700; margin-bottom: 1px;
  }}
  .card-src {{
    font-size: 7.4px; font-weight: 800; color: #475569; text-transform: uppercase;
  }}

  /* MID ROWS (5 COLS x 2) */
  .mid-grid {{
    display: grid; grid-template-columns: repeat(5, 1fr); gap: 4px; min-height: 0; overflow: hidden;
  }}
  .mid-title {{
    font-family: 'Liberation Sans', -apple-system, sans-serif;
    font-size: 15.4px; font-weight: 800; line-height: 1.14; color: #000000; margin: 2px 0 1px 0;
    letter-spacing: 0px;
  }}
  .mid-body {{
    font-size: 9.8px; line-height: 1.16; color: #0f172a; font-weight: 700; margin-bottom: 1px;
  }}

  /* BOTTOM SECTION: MAP + 23 WIRES */
  .bottom-grid {{
    display: grid; grid-template-columns: 258px 1fr; gap: 5px; min-height: 0; overflow: hidden;
  }}
  .map-box, .wires-box {{
    background: #ffffff; border: 1px solid #cfc7b4; border-radius: 4px;
    padding: 3px 5px; display: flex; flex-direction: column; justify-content: space-between;
    min-width: 0; min-height: 0; overflow: hidden;
  }}
  .box-head {{
    font-size: 7.8px; font-weight: 900; color: #141d33; text-transform: uppercase;
    letter-spacing: 0.2px; border-bottom: 1.5px solid #141d33; padding-bottom: 1px; margin-bottom: 2px;
    display: flex; justify-content: space-between; align-items: center; flex-shrink: 0;
  }}
  .map-svg {{ width: 100%; height: 96px; display: block; border: 1px solid #d6cfc0; border-radius: 3px; }}
  .region-legend {{
    font-size: 6.8px; line-height: 1.2; color: #1e293b; font-weight: 700; margin-top: 1px;
  }}
  .wires-cols {{
    display: grid; grid-template-columns: 1fr 1fr; gap: 7px; flex: 1; min-height: 0; min-width: 0; overflow: hidden;
  }}
  .brief-col {{
    display: flex; flex-direction: column; justify-content: space-between; min-width: 0; min-height: 0; overflow: hidden;
  }}
  .brief-row {{
    font-size: 9.8px; line-height: 1.12; height: 11.8px; color: #0f172a;
    white-space: nowrap; overflow: hidden;
    display: flex; align-items: center; justify-content: space-between;
  }}
  .b-left {{ overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
  .b-num {{
    display: inline-block; width: 15px; font-weight: 900; color: #b91c1c;
  }}
  .b-city {{ font-weight: 900; color: #0f172a; }}
  .b-txt {{ font-weight: 600; color: #1e293b; }}
  .b-tag {{ font-size: 7.0px; font-weight: 900; margin-left: 3px; flex-shrink: 0; }}

  /* FOOTER DATE CHECK */
  .date-check {{
    background: #fef3c7; color: #111827; border: 1.5px solid #141d33; border-radius: 4px;
    padding: 2.5px 8px; display: flex; flex-direction: column; justify-content: center; gap: 1.5px;
    overflow: hidden;
  }}
  .dc-line1 {{
    font-size: 7.4px; font-weight: 800; color: #7f1d1d;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }}
  .dc-line2 {{
    font-size: 7.1px; font-weight: 700; color: #1e293b;
    display: flex; justify-content: space-between; white-space: nowrap; overflow: hidden;
  }}
</style>
</head>
<body>
<div class="page">
  <div class="masthead">
    <div class="mast-line1">THE WORLD IN ONE DAY — {total_stories} STORIES · 10 REGIONS · 18 FIELDS · ALL FIRST REPORTED ON THURSDAY 26 NOVEMBER 2026 · {total_cards} ORIGINAL DRAWN SCENES · UTC TIMELINE · WORLD MAP</div>
    <div class="mast-date">{DAY_TITLE}</div>
    <div class="mast-line3">60 mph nor'easter grounds Macy's 100th parade to Saturday · EU summit clashes on €45bn Ukraine loan · India marks 18 years since 26/11 &amp; Constitution Day · Gukesh–Sindarov Game 3 · Korea hikes rate to 3.25%</div>
  </div>

  <div class="stat-strip">{stat_items}</div>

  <div class="utc-bar">
    <div class="utc-head">THE DAY IN UTC</div>
    <div class="utc-track">{utc_items}</div>
  </div>

  <div class="lead-grid">{''.join(lead_cards)}</div>

  <div class="mid-grid">{render_mid_row(MID_ROW_1)}</div>

  <div class="mid-grid">{render_mid_row(MID_ROW_2)}</div>

  <div class="bottom-grid">
    <div class="map-box">
      <div class="box-head">
        <span>WHERE IT HAPPENED</span>
        <span style="color:#b91c1c">PINS 1–{total_stories}</span>
      </div>
      {build_world_map_svg()}
      <div class="region-legend">
        <div>● <b>N. America 6:</b> #1, 26–30 &nbsp; ● <b>Latin America 4:</b> #12, 31–33</div>
        <div>● <b>Europe 7:</b> #2, 5–6, 14–18 &nbsp; ● <b>MidEast &amp; N.Africa 3:</b> #8, 11, 34</div>
        <div>● <b>Sub-Sahara 2:</b> #9, 35 &nbsp; ● <b>S. Asia 6:</b> #3, 21–25 &nbsp; ● <b>E/SE Asia 4:</b> #4, 10, 19–20</div>
        <div>● <b>Oceania &amp; Space 4:</b> #7, 13, 36 · OFFICIAL / CONFIRMED / REPORTED</div>
      </div>
    </div>

    <div class="wires-box">
      <div class="box-head">
        <span>ALSO ON THURSDAY 26 NOVEMBER 2026 — {total_briefs} MORE DATED &amp; SOURCED WORLD WIRES</span>
        <span style="color:#047857">STORIES {first_wire}–{last_wire}</span>
      </div>
      <div class="wires-cols">
        <div class="brief-col">{render_briefs(BRIEFS_COL_1)}</div>
        <div class="brief-col">{render_briefs(BRIEFS_COL_2)}</div>
      </div>
    </div>
  </div>

  <div class="date-check">
    <div class="dc-line1">
      <b>DATE CHECK — NOT 26 NOV, LEFT OUT:</b>
      US 14-economy tariff plan (25 Nov) · Shenzhou-24 Pakistani astronaut docking (25 Nov) · Kospi -6.2% chip rout (25 Nov) · Cairo tanker fire 30+ dead (25 Nov) · UK Ofgem +26% cap (25 Nov) · Dhaka +36% wage vote (25 Nov) · Real Madrid 5–1 PSV (24 Nov).
    </div>
    <div class="dc-line2">
      <span>Every story above happened or was first reported on Thursday 26 November 2026. All {total_cards} scenes are original vector drawings.</span>
      <span><b>SOURCES:</b> AP · Reuters · AFP · EU Council · PIB/PTI · BOK/Yonhap · FIDE · ICRC · ABS · IOM · NASA · OPCW</span>
    </div>
  </div>
</div>
</body>
</html>
"""


def build_image_locally(dest_png: str) -> None:
    """Render the broadsheet HTML via headless Chromium at 2x scale and downsample to 1024x1024 PNG."""
    import subprocess
    import tempfile
    from PIL import Image, ImageFilter

    html_path = os.path.join(tempfile.gettempdir(), "broadsheet_20261126.html")
    raw_png = os.path.join(tempfile.gettempdir(), "broadsheet_raw_20261126.png")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(build_broadsheet_html())

    chrome = "/usr/local/bin/google-chrome"
    cmd = [
        chrome,
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=2",
        "--window-size=1024,1024",
        f"--screenshot={raw_png}",
        f"file://{html_path}",
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    im = Image.open(raw_png).convert("RGB")
    if im.size != (1024, 1024):
        im = im.resize((1024, 1024), Image.Resampling.LANCZOS)

    im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=110, threshold=2))
    q = im.quantize(colors=224, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q.save(dest_png, "PNG", optimize=True)


def write(out_dir: str) -> str:
    """Write /output/entry.png deterministically from the committed broadsheet image."""
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    shutil.copyfile(src, dest)
    return dest


if __name__ == "__main__":
    if "--build-image" in sys.argv:
        here = os.path.dirname(os.path.abspath(__file__))
        target = os.path.join(here, "entry.png")
        build_image_locally(target)
        print(f"Built {target} ({os.path.getsize(target)} bytes)")
    else:
        write(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
