"""
Jason Ekandjo — Individual Web Portfolio
Computer Programming I · Semester 1, 2026
Built with Flet Python Framework
"""

import flet as ft
import base64
import os
import math
import threading
import time

# ─── PATHS ────────────────────────────────────────────────────────────────────
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

def asset(name):
    return os.path.join(ASSETS_DIR, name)

def b64(path):
    if not os.path.exists(path):
        return ""
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def data_uri(path, mime="image/jpeg"):
    if not os.path.exists(path):
        return ""
    return f"data:{mime};base64,{b64(path)}"

def get_img(name, mime="image/jpeg"):
    mapping = {
        "profile.jpg":    ("PROFILE_B64",    "image/jpeg"),
        "commits.png":    ("COMMITS_B64",    "image/png"),
        "matlab_app.png": ("MATLAB_APP_B64", "image/png"),
    }
    path = asset(name)
    if os.path.exists(path):
        return data_uri(path, mime)
    try:
        import assets_data
        if name in mapping:
            var_name, detected_mime = mapping[name]
            encoded = getattr(assets_data, var_name, "")
            if encoded:
                return f"data:{detected_mime};base64,{encoded}"
    except ImportError:
        pass
    return ""

# ─── BLUE & NAVY THEME ────────────────────────────────────────────────────────
BG       = "#040810"
SURFACE  = "#080F1E"
SURFACE2 = "#0D1828"
BLUE     = "#4A9EFF"
BLUE_DIM = "#061428"
BLUE_BDR = "#1A3A6E"
MUTED    = "#6B7FA3"
TEXT     = "#E4EAF5"
CODE_BG  = "#050B14"
CODE_FG  = "#63D4FF"
CYAN     = "#26C6DA"
GREEN    = "#4CAF50"

# ─── HELPERS ──────────────────────────────────────────────────────────────────

def pad(h=0, v=0, l=0, r=0, t=0, b=0):
    if h or v:
        return ft.Padding(left=h, right=h, top=v, bottom=v)
    return ft.Padding(left=l, right=r, top=t, bottom=b)

def mgn(l=0, r=0, t=0, b=0):
    return ft.Margin(left=l, right=r, top=t, bottom=b)

def bdr(width, color):
    s = ft.BorderSide(width=width, color=color)
    return ft.Border(left=s, right=s, top=s, bottom=s)

def bdr_left(width, color):
    return ft.Border(
        left=ft.BorderSide(width=width, color=color),
        right=ft.BorderSide(width=0, color="transparent"),
        top=ft.BorderSide(width=0, color="transparent"),
        bottom=ft.BorderSide(width=0, color="transparent"),
    )

def br(r=12):
    return ft.BorderRadius(top_left=r, top_right=r,
                           bottom_left=r, bottom_right=r)

def lbl(text):
    return ft.Text(text.upper(), size=11, color=BLUE,
                   weight=ft.FontWeight.W_500)

def ttl(text):
    return ft.Text(text, size=28, color=TEXT,
                   weight=ft.FontWeight.BOLD, font_family="Georgia")

def blue_bar():
    return ft.Container(
        width=40, height=3,
        bgcolor=BLUE,
        border_radius=br(2),
        margin=mgn(b=20),
    )

def hdr(label, text):
    return ft.Column(spacing=5, controls=[lbl(label), ttl(text), blue_bar()])

def chip(text):
    return ft.Container(
        content=ft.Text(text, size=10, color=BLUE),
        padding=pad(h=8, v=3),
        border=bdr(0.5, BLUE_BDR),
        border_radius=br(4),
        bgcolor=BLUE_DIM,
    )

def code_blk(text):
    return ft.Container(
        content=ft.Text(text, font_family="monospace",
                        size=11, color=CODE_FG, selectable=True),
        bgcolor=CODE_BG,
        border=bdr(0.5, "#0A2040"),
        border_radius=br(8),
        padding=12,
        margin=mgn(t=7, b=7),
    )

def feat(text):
    return ft.Row(spacing=8, controls=[
        ft.Container(
            width=6, height=6,
            bgcolor=BLUE,
            border_radius=br(3),
        ),
        ft.Text(text, size=12, color=MUTED),
    ])

def bbtn(text, url=None, on_click=None):
    """Blue primary button."""
    return ft.ElevatedButton(
        content=ft.Text(text, size=13, color=BG,
                        weight=ft.FontWeight.W_500),
        bgcolor=BLUE,
        url=url,
        on_click=on_click,
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

def obtn(text, url=None, on_click=None):
    """Outlined button."""
    return ft.OutlinedButton(
        content=ft.Text(text, size=13, color=BLUE),
        url=url,
        on_click=on_click,
        style=ft.ButtonStyle(
            side=ft.BorderSide(0.5, BLUE),
            shape=ft.RoundedRectangleBorder(radius=8),
        ),
    )

def crow(icon, label, val, url=None):
    return ft.Container(
        content=ft.Row(spacing=10, controls=[
            ft.Text(icon, size=18),
            ft.Column(spacing=1, controls=[
                ft.Text(label.upper(), size=9, color=MUTED),
                ft.Text(val, size=13, color=TEXT, selectable=True),
            ]),
        ]),
        bgcolor=SURFACE,
        border=bdr(0.5, "#0D1E3A"),
        border_radius=br(10),
        padding=12,
        url=url,
    )

# ═══════════════════════════════════════════════════════════════════════════════
# SPINNING RING PHOTO
# ═══════════════════════════════════════════════════════════════════════════════

def make_photo(profile_uri, page):
    SIZE   = 250
    RADIUS = 125

    ring = ft.Container(
        width=SIZE, height=SIZE,
        border=bdr(1.5, BLUE_BDR),
        border_radius=br(RADIUS),
        rotate=ft.Rotate(angle=0),
        animate_rotation=ft.Animation(10000, ft.AnimationCurve.LINEAR),
    )

    dot = ft.Container(
        width=10, height=10,
        bgcolor=BLUE,
        border_radius=br(5),
        left=RADIUS - 5,
        top=0,
    )

    dot2 = ft.Container(
        width=6, height=6,
        bgcolor=CYAN,
        border_radius=br(3),
        left=RADIUS - 3,
        top=0,
    )

    img_size = SIZE - 20
    photo = ft.Container(
        content=ft.Image(
            src=profile_uri,
            width=img_size, height=img_size,
            fit=ft.BoxFit.COVER,
            border_radius=br(img_size // 2),
        ),
        border=bdr(3, BLUE),
        border_radius=br(img_size // 2 + 2),
        top=10, left=10,
    )

    stack = ft.Stack(width=SIZE, height=SIZE,
                     controls=[ring, dot, dot2, photo])

    angle = [0.0]
    running = [True]

    def spin():
        while running[0]:
            angle[0] += 0.012
            if angle[0] > math.pi * 2:
                angle[0] -= math.pi * 2
            ring.rotate = ft.Rotate(angle=angle[0])
            dot.left  = RADIUS + RADIUS * math.sin(angle[0]) - 5
            dot.top   = RADIUS - RADIUS * math.cos(angle[0]) - 5
            # Second dot offset by pi
            a2 = angle[0] + math.pi
            dot2.left = RADIUS + RADIUS * math.sin(a2) - 3
            dot2.top  = RADIUS - RADIUS * math.cos(a2) - 3
            try:
                ring.update()
                dot.update()
                dot2.update()
            except Exception:
                break
            time.sleep(0.04)

    t = threading.Thread(target=spin, daemon=True)
    try:
        t.start()
    except RuntimeError:
        pass

    return stack

# ═══════════════════════════════════════════════════════════════════════════════
# VIDEO
# ═══════════════════════════════════════════════════════════════════════════════

def open_video(page):
    launcher = ft.UrlLauncher()
    page.overlay.append(launcher)
    page.update()
    launcher.launch_url(
        "/assets/video_player.html",
        web_only_window_name="_self",
    )

# ═══════════════════════════════════════════════════════════════════════════════
# SECTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def build_home(profile_uri, page):
    contact_box = ft.Container(
        content=ft.Column(spacing=7, controls=[
            ft.Row(spacing=8, controls=[ft.Text("📧", size=13),
                ft.Text("ekandjojason33@gmail.com", color=TEXT, size=12, selectable=True)]),
            ft.Row(spacing=8, controls=[ft.Text("📍", size=13),
                ft.Text("Namibia", color=TEXT, size=12)]),
            ft.Row(spacing=8, controls=[ft.Text("🎓", size=13),
                ft.Text("UNAM · Mining Engineering · Year 2", color=TEXT, size=12)]),
            ft.Row(spacing=8, controls=[ft.Text("⎇", size=13),
                ft.Text("github.com/jason-eng-03", color=TEXT, size=12, selectable=True)]),
        ]),
        bgcolor="#050D1C",
        border=bdr(0.5, "#0D1E3A"),
        border_radius=br(10),
        padding=14,
        margin=mgn(b=16),
    )

    # Typing-style animated subtitle
    subtitle = ft.Container(
        content=ft.Text(
            "Mining Engineering · MATLAB Developer · OreGuide Creator",
            size=12, color=MUTED,
        ),
        border=bdr_left(2, BLUE),
        padding=pad(l=12),
        margin=mgn(b=14),
    )

    hero_text = ft.Column(spacing=0, controls=[
        ft.Container(
            content=ft.Text("✦  Mining Engineer · Developer · Namibia",
                            size=11, color=BLUE),
            bgcolor=BLUE_DIM,
            border=bdr(0.5, BLUE_BDR),
            border_radius=br(50),
            padding=pad(h=14, v=6),
            margin=mgn(b=16),
        ),
        ft.Text("JASON", size=42, color=TEXT,
                weight=ft.FontWeight.BOLD, font_family="Georgia"),
        ft.Text("Ekandjo", size=42, color=BLUE,
                italic=True, font_family="Georgia",
                weight=ft.FontWeight.BOLD),
        ft.Container(height=12),
        subtitle,
        ft.Text(
            "Second-year Mining Engineering student at UNAM — contributor to "
            "OreGuide, a mobile app that takes you from rock to resource in seconds. "
            "Passionate about combining mining knowledge with software to solve real problems.",
            size=13, color=MUTED,
        ),
        ft.Container(height=18),
        contact_box,
        ft.Row(spacing=10, wrap=True, controls=[
            bbtn("MATLAB Certificates"),
            obtn("GitHub Profile",
                 url="https://github.com/jason-eng-03"),
            obtn("OreGuide App ↗",
                 url="https://oreguide-landing-page.web.app/#header"),
        ]),
    ])

    photo_col = ft.Column(
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=10,
        controls=[
            ft.Container(height=10),
            ft.Container(
                content=ft.Text("UNAM · Year 2", size=11, color=BLUE),
                bgcolor=SURFACE2,
                border=bdr(0.5, BLUE_BDR),
                border_radius=br(8),
                padding=pad(h=10, v=5),
                margin=mgn(b=10),
            ),
            make_photo(profile_uri, page),
            ft.Container(height=6),
            ft.Container(
                content=ft.Text("Mining Eng. & Developer",
                                size=11, color=BG,
                                text_align=ft.TextAlign.CENTER),
                bgcolor=BLUE,
                border_radius=br(8),
                padding=pad(h=12, v=6),
            ),
        ],
    )

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.ResponsiveRow(columns=12, controls=[
            ft.Column(col={"xs": 12, "md": 7}, controls=[hero_text]),
            ft.Column(col={"xs": 12, "md": 5},
                      horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                      controls=[photo_col]),
        ]),
    )


def build_timeline():
    ITEMS = [
        ("Week 1 · Ideation", "Understanding the OreGuide Concept",
         "Joined the team and studied the project brief for OreGuide — an app to help "
         "mining students and professionals identify minerals and calculate ore grades "
         "instantly. Contributed to feature planning and the initial wireframes.",
         ["Planning", "Research", "Wireframes"]),
        ("Week 2 · Setup", "Environment Setup & GitHub Onboarding",
         "Set up the development environment, cloned the repository, and made first "
         "commits. Configured the package-lock.json and resolved initial dependency "
         "conflicts that were blocking the team.",
         ["GitHub", "Setup", "Dependencies"]),
        ("Week 3 · Map Feature", "Implementing the Map Page",
         "Implemented the map page (commit: implement map page) that allows users to "
         "view mine site locations geographically. Integrated the mapping library and "
         "linked it to the ore data backend.",
         ["Map", "UI", "Integration"]),
        ("Week 4 · Mining Module", "Added Mines Locally",
         "Added local mine data to the app (commit: added mines locally) so the map "
         "and lookup features work offline without requiring a network connection — "
         "critical for field use in remote mining areas.",
         ["Offline", "Data", "Mining"]),
        ("Week 5 · Bug Fixes", "Fixed Remaining Errors & Added Packages",
         "Resolved runtime errors across multiple screens and added missing npm packages "
         "(commit: fixed remaining errors and added packages). Ensured the app ran "
         "cleanly on both Android and the web preview.",
         ["Bug Fix", "Packages", "Testing"]),
        ("Week 6 · MATLAB", "Axial Stress & Strain Analyser in MATLAB",
         "Built an Axial Stress & Strain Analyser using MATLAB App Designer. The tool "
         "calculates stress and strain from user inputs and plots a real-time "
         "Stress-Strain diagram following Hooke's Law (σ = E·ε).",
         ["MATLAB", "App Designer", "Stress Analysis"]),
        ("Week 7 · Lock File", "Updated package-lock.json",
         "Updated the package-lock.json (commit: 2d8c562) to lock all dependency "
         "versions for reproducible builds across the team's different machines. "
         "Verified the build pipeline ran clean after the update.",
         ["Dependencies", "Build", "Reproducibility"]),
        ("Week 8 · Final", "Testing, Polish & Deployment",
         "Participated in final integration testing of OreGuide. Verified map accuracy, "
         "ore lookup results, and offline data consistency. Supported the final "
         "deployment to the web app at oreguide-landing-page.web.app.",
         ["Testing", "Deployment", "QA"]),
    ]

    items = [
        ft.Container(
            content=ft.Column(spacing=7, controls=[
                ft.Row(spacing=8, controls=[
                    ft.Container(
                        width=10, height=10,
                        bgcolor=BLUE,
                        border_radius=br(5),
                    ),
                    ft.Text(w, size=10, color=BLUE,
                            weight=ft.FontWeight.W_500),
                ]),
                ft.Text(t, size=14, color=TEXT,
                        weight=ft.FontWeight.W_500),
                ft.Text(b, size=12, color=MUTED),
                ft.Row(spacing=5, wrap=True,
                       controls=[chip(x) for x in tags]),
            ]),
            bgcolor=SURFACE,
            border=bdr(0.5, "#0D1E3A"),
            border_radius=br(10),
            padding=16,
            margin=mgn(b=10, l=14),
        )
        for w, t, b, tags in ITEMS
    ]

    return ft.Container(
        bgcolor=SURFACE,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=0, controls=[
            hdr("Assessment 1 of 4", "Project Timeline"),
            ft.Text(
                "Weekly log of Jason's contributions to OreGuide — "
                "a mineral identification and ore grade calculator app for mining professionals.",
                size=13, color=MUTED,
            ),
            ft.Container(height=22),
            ft.Column(spacing=0, controls=items),
        ]),
    )


def build_github(commits_uri):
    COMMITS = [
        ("2d8c562", "Jun 8, 2026", "Update package-lock.json",
         "Locked all dependency versions for reproducible builds across all team machines."),
        ("f11cf95", "Jun 8, 2026", "fixed remaining errors and added packages",
         "Resolved runtime errors across multiple screens, added missing npm packages, "
         "verified clean run on Android and web."),
        ("742ebe1", "Jun 8, 2026", "added mines locally",
         "Added local mine dataset so map and lookup features work fully offline — "
         "critical for field use in remote areas."),
        ("2e7ab5d", "Jun 8, 2026", "implement map page",
         "Built the interactive map page showing mine site locations. Integrated "
         "mapping library and connected it to the ore data backend."),
    ]

    commit_cards = [
        ft.Column(col={"xs": 12, "md": 6}, controls=[
            ft.Container(
                content=ft.Column(spacing=7, controls=[
                    ft.Row(spacing=6, controls=[
                        ft.Container(width=7, height=7,
                                     bgcolor=BLUE, border_radius=br(4)),
                        ft.Text(h, size=11, color=BLUE,
                                font_family="monospace"),
                        ft.Text("·", color=MUTED, size=11),
                        ft.Text(d, size=10, color=MUTED),
                        ft.Container(
                            content=ft.Text("✓ Verified", size=8,
                                            color=GREEN),
                            bgcolor="#0A1F0A",
                            border=bdr(0.5, GREEN),
                            border_radius=br(3),
                            padding=pad(h=4, v=1),
                        ),
                    ]),
                    ft.Text(m, size=13, color=TEXT,
                            weight=ft.FontWeight.W_500),
                    ft.Text(det, size=11, color=MUTED),
                ]),
                bgcolor=BG,
                border=bdr(0.5, "#0D1E3A"),
                border_radius=br(10),
                padding=14,
            )
        ])
        for h, d, m, det in COMMITS
    ]

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Assessment 2 of 4", "GitHub Evidence"),
            ft.Text(
                "All commits verified under jason-eng-03 on the OreGuide repository. "
                "Screenshot confirms consistent, meaningful contributions.",
                size=13, color=MUTED,
            ),
            ft.Container(height=4),
            ft.Container(
                content=ft.Image(
                    src=commits_uri,
                    fit=ft.BoxFit.CONTAIN,
                    border_radius=br(8),
                ),
                border=bdr(0.5, BLUE_BDR),
                border_radius=br(8),
                clip_behavior=ft.ClipBehavior.HARD_EDGE,
                bgcolor=SURFACE2,
            ),
            ft.Container(height=4),
            ft.Text("COMMIT LOG", size=10, color=BLUE,
                    weight=ft.FontWeight.W_500),
            ft.ResponsiveRow(columns=12, spacing=10,
                             run_spacing=10, controls=commit_cards),
            ft.Container(
                content=ft.Column(spacing=8, controls=[
                    ft.Text("IMPACT SUMMARY", size=10, color=BLUE,
                            weight=ft.FontWeight.W_500),
                    ft.Text(
                        "Jason's key contributions to OreGuide include the map page "
                        "implementation, offline mine data integration, and dependency "
                        "management. The offline-first approach he implemented for local "
                        "mine data is critical for the app's use case — mining professionals "
                        "often work in areas with limited connectivity. His bug-fixing "
                        "sprint ensured a clean build before the final deployment.",
                        size=12, color=MUTED,
                    ),
                    bbtn("⎇  View GitHub Profile",
                         url="https://github.com/jason-eng-03"),
                ]),
                bgcolor=SURFACE2,
                border=bdr_left(3, BLUE),
                border_radius=br(10),
                padding=18,
            ),
        ]),
    )


def build_blog(page):
    POSTS = [
        ("Variables & Data Types",
         "Types in Mining Calculations",
         "In Python every value has a type. When computing ore grades, using int "
         "instead of float causes silent truncation errors. For example, "
         "grade = 45 / 1000 returns 0 in Python 2 style — but float(45)/1000 gives "
         "the correct 0.045. In OreGuide all grade calculations use explicit floats.",
         "ore_grade = float(ore_mass) / float(total_mass) * 100  # always %",
         "Small type errors in mining calculations can mean huge losses. Always annotate."),
        ("Functions & Scope",
         "Pure Functions for Ore Calculations",
         "OreGuide's calculation engine uses pure functions — same inputs always "
         "return the same output. This makes testing easy and lets multiple team "
         "members use the functions without reading each other's code.",
         "def calculate_grade(ore_mass: float, total_mass: float) -> float:\n"
         '    """Returns ore grade as a percentage."""\n'
         "    if total_mass == 0:\n        raise ValueError('Total mass cannot be zero')\n"
         "    return (ore_mass / total_mass) * 100",
         "The guard clause and docstring make this function self-documenting and safe."),
        ("Loops & Iteration",
         "Processing Mine Site Data",
         "In OreGuide's local mine database, I loop over all mine records to filter "
         "by mineral type and location. The same loop pattern populates the map markers.",
         "namibian_mines = [\n    m for m in all_mines\n"
         "    if m['country'] == 'Namibia'\n"
         "    and m['mineral'] == selected_mineral\n]",
         "List comprehensions are concise loops — they make filtering mine data clean and readable."),
        ("OOP & Classes",
         "Modelling a Mineral in Code",
         "A Mineral class bundles all properties — name, hardness, density, ore grade "
         "threshold — and exposes methods for identification and grading. This mirrors "
         "how a geologist categorises a sample.",
         "class Mineral:\n    def __init__(self, name, hardness, density):\n"
         "        self.name = name\n        self.hardness = hardness\n"
         "        self.density = density\n\n    def is_economic_grade(self, grade):\n"
         "        return grade >= self.min_economic_grade",
         "Once modelled, any mineral can be extended with new properties without rewriting logic."),
        ("APIs & Data",
         "Fetching Mine Data from an API",
         "OreGuide fetches live mineral price data from an API to show real-time "
         "economic value. The fetch is wrapped in error handling so offline mode "
         "gracefully falls back to cached local data.",
         "async function fetchMineralPrice(mineral) {\n"
         "  try {\n    const res = await fetch(`/api/prices/${mineral}`);\n"
         "    return await res.json();\n  } catch {\n"
         "    return getCachedPrice(mineral);  // offline fallback\n  }\n}",
         "Always handle network failure — mining field apps must work without internet."),
        ("Mathematical Notation",
         "Hooke's Law: σ = E·ε in Code",
         "In my MATLAB Axial Stress & Strain Analyser, Hooke's Law (σ = E·ε) is the "
         "core formula. In MATLAB and Python the formula maps directly to code — "
         "no translation needed once you understand the notation.",
         "% MATLAB: Hooke's Law\nstress = E_modulus * strain;  % σ = E·ε\n\n"
         "# Python equivalent\nstress = E_modulus * strain  # same formula",
         "Mathematical notation is just code waiting to be written. Learn one, learn both."),
    ]

    cards = [
        ft.Column(col={"xs": 12, "md": 6}, controls=[
            ft.Container(
                content=ft.Column(spacing=0, controls=[
                    ft.Text(cat.upper(), size=9, color=BLUE,
                            weight=ft.FontWeight.W_500),
                    ft.Container(height=4),
                    ft.Text(t, size=14, color=TEXT,
                            font_family="Georgia",
                            weight=ft.FontWeight.BOLD),
                    ft.Container(height=8),
                    ft.Text(b, size=12, color=MUTED),
                    code_blk(code),
                    ft.Text(b2, size=12, color=MUTED),
                ]),
                bgcolor=SURFACE,
                border=bdr(0.5, "#0D1E3A"),
                border_radius=br(12),
                padding=18,
            )
        ])
        for cat, t, b, code, b2 in POSTS
    ]

    return ft.Container(
        bgcolor=SURFACE,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Assessment 3 of 4", "Technical Blog"),
            ft.Text(
                "Six 'Confidence in Concepts' posts — core programming concepts "
                "explained through the lens of OreGuide and MATLAB engineering work.",
                size=13, color=MUTED,
            ),
            ft.Container(height=6),
            ft.ResponsiveRow(columns=12, spacing=14,
                             run_spacing=14, controls=cards),
            ft.Container(height=8),
            ft.Container(
                content=ft.Column(spacing=10, controls=[
                    ft.Row(spacing=10, controls=[
                        ft.Text("🎬", size=22),
                        ft.Column(spacing=2, controls=[
                            ft.Text("OreGuide App Demo", size=15,
                                    color=TEXT, weight=ft.FontWeight.BOLD),
                            ft.Text(
                                "1-minute walkthrough of OreGuide — "
                                "click below to watch it right here.",
                                size=12, color=MUTED,
                            ),
                        ]),
                    ]),
                    ft.Container(height=4),
                    ft.ElevatedButton(
                        content=ft.Text("▶  Watch Demo (plays here)",
                                        size=13, color=BG,
                                        weight=ft.FontWeight.W_500),
                        bgcolor=BLUE,
                        on_click=lambda e: open_video(e.page),
                        style=ft.ButtonStyle(
                            shape=ft.RoundedRectangleBorder(radius=8),
                        ),
                    ),
                ]),
                bgcolor=SURFACE2,
                border=bdr(0.5, BLUE_BDR),
                border_radius=br(12),
                padding=20,
            ),
        ]),
    )


def build_matlab(matlab_uri):
    CERTS = [
        ("📊", "MATLAB Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=3e1eb3fc-b314-4279-bc98-97637602ef4a"),
        ("📈", "MATLAB Fundamentals",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=04016cfe-89e7-4c2e-8f3e-95344e7f749a"),
        ("🔢", "MATLAB Data Analysis",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=d4d39b2f-0a76-454a-8430-082bd1c393c4"),
        ("📐", "Signal Processing Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=736b5f5e-7be7-4801-a707-9ba3c3af720c"),
        ("🤖", "Machine Learning Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=1e8a939d-f082-4f97-b1bf-bdc09a8d4918"),
        ("🔭", "Deep Learning Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=b3301161-dc25-4f7c-baa3-56a656c2d790"),
        ("⚙️", "Simulink Onramp",
         "https://matlabacademy.mathworks.com/progress/share/certificate.html?id=da53e953-31e4-4552-9155-f99f10326ad7"),
    ]

    cert_cards = [
        ft.Column(col={"xs": 12, "md": 6, "lg": 4}, controls=[
            ft.Container(
                content=ft.Row(spacing=10,
                    vertical_alignment=ft.CrossAxisAlignment.START,
                    controls=[
                        ft.Container(
                            content=ft.Text(ico, size=18),
                            width=40, height=40,
                            bgcolor=BLUE_DIM,
                            border=bdr(0.5, BLUE_BDR),
                            border_radius=br(8),
                            alignment=ft.Alignment(x=0, y=0),
                        ),
                        ft.Column(spacing=5, controls=[
                            ft.Text(nm, size=13, color=TEXT,
                                    weight=ft.FontWeight.W_500),
                            ft.Text("MathWorks · 2026", size=10, color=MUTED),
                            ft.Container(
                                content=ft.Text("Completed ✓", size=9,
                                                color=GREEN),
                                bgcolor="#0A1F0A",
                                border=bdr(0.5, GREEN),
                                border_radius=br(3),
                                padding=pad(h=5, v=2),
                            ),
                            ft.ElevatedButton(
                                content=ft.Text("View Certificate ↗",
                                                size=10, color=BG),
                                bgcolor=BLUE,
                                url=url,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(radius=6),
                                    padding=ft.Padding(left=8, right=8,
                                                       top=3, bottom=3),
                                ),
                            ),
                        ]),
                    ],
                ),
                bgcolor=BG,
                border=bdr(0.5, "#0D1E3A"),
                border_radius=br(10),
                padding=12,
            )
        ])
        for ico, nm, url in CERTS
    ]

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Assessment 4 of 4", "MATLAB Achievement Hub"),
            ft.Text(
                "Completed 7 self-paced courses on the MathWorks Learning Center. "
                "Also built a custom MATLAB App Designer tool — an Axial Stress & "
                "Strain Analyser that plots real-time Stress-Strain diagrams.",
                size=13, color=MUTED,
            ),
            ft.Container(height=6),
            ft.ResponsiveRow(columns=12, spacing=10,
                             run_spacing=10, controls=cert_cards),
            ft.Container(height=10),
            ft.Container(
                content=ft.Column(spacing=10, controls=[
                    ft.Text("MATLAB APP — AXIAL STRESS & STRAIN ANALYSER",
                            size=11, color=BLUE, weight=ft.FontWeight.W_500),
                    ft.Text(
                        "Built using MATLAB App Designer. Takes Force (N), Area (m²), "
                        "Change in Length, and Original Length as inputs, then calculates "
                        "Stress (N/m²), Strain, and Young's Modulus. Plots a live "
                        "Stress-Strain Diagram following Hooke's Law: σ = E·ε.",
                        size=12, color=MUTED,
                    ),
                    ft.Container(
                        content=ft.Image(
                            src=matlab_uri,
                            fit=ft.BoxFit.CONTAIN,
                            border_radius=br(8),
                        ),
                        border=bdr(0.5, BLUE_BDR),
                        border_radius=br(8),
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        bgcolor=SURFACE2,
                        margin=mgn(t=4),
                    ),
                ]),
                bgcolor=SURFACE2,
                border=bdr_left(3, BLUE),
                border_radius=br(10),
                padding=18,
            ),
        ]),
    )


def build_app():
    phone = ft.Container(
        width=190, height=340,
        bgcolor=SURFACE2,
        border=bdr(2, BLUE_BDR),
        border_radius=br(30),
        clip_behavior=ft.ClipBehavior.HARD_EDGE,
        padding=pad(h=10, v=14),
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
            controls=[
                ft.Container(width=55, height=14, bgcolor=BG,
                             border_radius=ft.BorderRadius(0, 0, 7, 7)),
                ft.Container(height=10),
                ft.Container(
                    width=52, height=52,
                    content=ft.Text("⛏", size=26,
                                    text_align=ft.TextAlign.CENTER),
                    bgcolor=BLUE,
                    border_radius=br(12),
                    alignment=ft.Alignment(x=0, y=0),
                ),
                ft.Text("OreGuide", size=13, color=TEXT,
                        weight=ft.FontWeight.W_500),
                ft.Text("From Rock to Resource\nin Seconds",
                        size=10, color=MUTED,
                        text_align=ft.TextAlign.CENTER),
            ],
        ),
    )

    info = ft.Column(spacing=10, controls=[
        ft.Text("OreGuide — From Rock to Resource in Seconds",
                size=22, color=TEXT,
                font_family="Georgia", weight=ft.FontWeight.BOLD),
        ft.Text(
            "OreGuide helps mining students and professionals identify minerals "
            "and calculate ore grades instantly in the field. Built with an offline-first "
            "approach so it works even in remote areas with no internet.",
            size=12, color=MUTED,
        ),
        ft.Column(spacing=5, controls=[
            feat("Mineral identification from rock properties"),
            feat("Ore grade calculator with real-time results"),
            feat("Interactive mine site map for Namibia"),
            feat("Offline-capable local mine database"),
            feat("Live mineral price feed when online"),
        ]),
        ft.Container(height=6),
        ft.Row(spacing=10, wrap=True, controls=[
            bbtn("↗  Visit OreGuide",
                 url="https://oreguide-landing-page.web.app/#header"),
        ]),
    ])

    return ft.Container(
        bgcolor=SURFACE,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=20, controls=[
            hdr("The Project", "OreGuide App"),
            ft.ResponsiveRow(columns=12, spacing=28, controls=[
                ft.Column(col={"xs": 12, "md": 7}, controls=[info]),
                ft.Column(col={"xs": 12, "md": 5},
                          horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                          controls=[phone]),
            ]),
        ]),
    )


def build_contact():
    def stat(label, val):
        return ft.Column(spacing=0, controls=[
            ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                ft.Text(label, size=12, color=MUTED),
                ft.Text(val, size=12, color=BLUE,
                        weight=ft.FontWeight.W_500),
            ]),
            ft.Divider(color="#0D1E3A", height=1),
        ])

    facts = ft.Container(
        content=ft.Column(spacing=8, controls=[
            ft.Text("Quick Facts", size=15, color=TEXT,
                    font_family="Georgia", weight=ft.FontWeight.BOLD),
            ft.Divider(color="#0D1E3A", height=1),
            stat("MATLAB Courses",   "7 completed"),
            stat("GitHub Commits",   "4+ verified"),
            stat("Languages",        "Python · JS · MATLAB"),
            stat("Project",          "OreGuide"),
            stat("Blog Posts",       "6 concepts"),
        ]),
        bgcolor=SURFACE,
        border=bdr(0.5, "#0D1E3A"),
        border_radius=br(12),
        padding=18,
    )

    left = ft.Column(spacing=12, controls=[
        ft.Text("Let's Connect", size=22, color=TEXT,
                font_family="Georgia", weight=ft.FontWeight.BOLD),
        ft.Text(
            "Whether it's about OreGuide, MATLAB, or mining software — reach out.",
            size=12, color=MUTED,
        ),
        crow("📧", "Email", "ekandjojason33@gmail.com",
             "mailto:ekandjojason33@gmail.com"),
        crow("⎇",  "GitHub", "jason-eng-03",
             "https://github.com/jason-eng-03"),
        crow("🌐", "OreGuide", "oreguide-landing-page.web.app",
             "https://oreguide-landing-page.web.app/#header"),
        crow("📍", "Location", "Namibia"),
        crow("🎓", "Institution", "UNAM · Mining Engineering · Year 2"),
    ])

    return ft.Container(
        bgcolor=BG,
        padding=pad(h=24, v=40),
        content=ft.Column(spacing=14, controls=[
            hdr("Get in Touch", "Contact"),
            ft.ResponsiveRow(columns=12, spacing=28, controls=[
                ft.Column(col={"xs": 12, "md": 7}, controls=[left]),
                ft.Column(col={"xs": 12, "md": 5}, controls=[facts]),
            ]),
            ft.Container(height=16),
            ft.Text("© 2026  Jason Ekandjo · UNAM Mining Engineering",
                    size=11, color=MUTED,
                    text_align=ft.TextAlign.CENTER),
        ]),
    )

# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

LABELS    = ["Home","Timeline","GitHub","Blog","MATLAB","App","Contact"]
ICONS_OFF = [
    ft.Icons.HOME_OUTLINED,   ft.Icons.TIMELINE_OUTLINED,
    ft.Icons.CODE_OUTLINED,   ft.Icons.ARTICLE_OUTLINED,
    ft.Icons.SCHOOL_OUTLINED, ft.Icons.PHONE_ANDROID_OUTLINED,
    ft.Icons.MAIL_OUTLINED,
]
ICONS_ON = [
    ft.Icons.HOME,   ft.Icons.TIMELINE,
    ft.Icons.CODE,   ft.Icons.ARTICLE,
    ft.Icons.SCHOOL, ft.Icons.PHONE_ANDROID,
    ft.Icons.MAIL,
]


def main(page: ft.Page):
    page.title      = "Jason Ekandjo | Portfolio"
    page.bgcolor    = BG
    page.theme_mode = ft.ThemeMode.DARK
    page.padding    = 0
    page.scroll     = None

    profile_uri = get_img("profile.jpg",    "image/jpeg")
    commits_uri = get_img("commits.png",    "image/png")
    matlab_uri  = get_img("matlab_app.png", "image/png")

    # Colour-cycling blob — blue theme
    blob = ft.Container(
        width=500, height=500,
        border_radius=br(250),
        bgcolor=BLUE,
        opacity=0.04,
        blur=ft.Blur(sigma_x=80, sigma_y=80),
        right=-100, top=-100,
    )
    COLOURS = [BLUE, CYAN, "#9B59B6", "#26C6DA", "#4A9EFF"]
    idx = [0]
    def cycle():
        while True:
            time.sleep(3)
            idx[0] = (idx[0] + 1) % len(COLOURS)
            blob.bgcolor = COLOURS[idx[0]]
            try:
                blob.update()
            except Exception:
                break
    threading.Thread(target=cycle, daemon=True).start()

    def wrap(section):
        return ft.Column(
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=0,
            controls=[ft.Stack(expand=True,
                               controls=[blob, section])],
        )

    pages = [
        wrap(build_home(profile_uri, page)),
        wrap(build_timeline()),
        wrap(build_github(commits_uri)),
        wrap(build_blog(page)),
        wrap(build_matlab(matlab_uri)),
        wrap(build_app()),
        wrap(build_contact()),
    ]

    current_idx = [0]

    content_area = ft.Container(
        content=pages[0],
        expand=True,
        bgcolor=BG,
    )

    def make_rail(selected=0):
        return ft.NavigationRail(
            selected_index=selected,
            label_type=ft.NavigationRailLabelType.ALL,
            bgcolor=SURFACE,
            indicator_color=BLUE_DIM,
            indicator_shape=ft.RoundedRectangleBorder(radius=8),
            selected_label_text_style=ft.TextStyle(color=BLUE, size=10),
            unselected_label_text_style=ft.TextStyle(color=MUTED, size=10),
            min_width=80,
            destinations=[
                ft.NavigationRailDestination(
                    icon=ICONS_OFF[i], selected_icon=ICONS_ON[i],
                    label=LABELS[i],
                )
                for i in range(7)
            ],
            leading=ft.Container(
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=1,
                    controls=[
                        ft.Text("J.", size=20, color=BLUE,
                                font_family="Georgia",
                                weight=ft.FontWeight.BOLD),
                        ft.Text("FOLIO", size=8, color=MUTED),
                    ],
                ),
                margin=mgn(b=4),
            ),
            on_change=lambda e: go(e.control.selected_index),
        )

    def make_bottom_nav(selected=0):
        return ft.NavigationBar(
            selected_index=selected,
            bgcolor=SURFACE,
            indicator_color=BLUE_DIM,
            destinations=[
                ft.NavigationBarDestination(
                    icon=ICONS_OFF[i], selected_icon=ICONS_ON[i],
                    label=LABELS[i],
                )
                for i in range(7)
            ],
            on_change=lambda e: go(e.control.selected_index),
        )

    def go(idx_val):
        current_idx[0]       = idx_val
        content_area.content = pages[idx_val]
        content_area.update()
        build_layout()

    def build_layout():
        idx_val = current_idx[0]
        w = page.width or 800
        page.controls.clear()
        if w < 620:
            page.add(ft.Column(
                expand=True, spacing=0,
                controls=[content_area, make_bottom_nav(idx_val)],
            ))
        else:
            page.add(ft.Row(
                expand=True, spacing=0,
                controls=[
                    make_rail(idx_val),
                    ft.VerticalDivider(width=1, color="#0D1E3A"),
                    content_area,
                ],
            ))
        page.update()

    page.on_resize = lambda e: build_layout()
    build_layout()


if __name__ == "__main__":
    ft.run(main, assets_dir=ASSETS_DIR)
