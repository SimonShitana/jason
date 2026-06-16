# Jason Ekandjo | Individual Web Portfolio
**Computer Programming I · Semester 1, 2026**
Built with the **Flet Python Framework**

---

## Structure

```
jason_portfolio/
├── main.py            # Flet app — all 7 sections
├── requirements.txt   # Python dependencies
├── render_start.py    # Render deployment entry point
├── assets_data.py     # Pre-encoded images for Render
├── README.md          # This file
└── assets/
    ├── profile.jpg        # Profile photo
    ├── commits.png        # GitHub commit history screenshot
    ├── matlab_app.png     # MATLAB App Designer screenshot
    ├── demo.mp4           # OreGuide app demo (60 seconds)
    └── video_player.html  # Embedded video player page
```

## Sections

| # | Section | CA Requirement |
|---|---------|----------------|
| 0 | **Home** — Hero with photo, contact details | — |
| 1 | **Timeline** — 8-week contribution log | Assessment 1 |
| 2 | **GitHub** — Commits, screenshots, impact summary | Assessment 2 |
| 3 | **Blog** — 6 "Confidence in Concepts" posts + video | Assessment 3 |
| 4 | **MATLAB** — 7 certificates + App Designer tool | Assessment 4 |
| 5 | **App** — OreGuide showcase | — |
| 6 | **Contact** — Email, GitHub, quick facts | — |

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run as desktop app
```bash
python main.py
```

### 3. Run as web app
```bash
python -m flet run --web --port 8080 main.py
```
Then open `http://localhost:8080`

### 4. Deploy to Render
- Upload entire folder to GitHub
- On Render set Start Command to: `python render_start.py`
- Render auto-deploys on every GitHub push

## Notes
- GitHub username: **jason-eng-03**
- Project: **OreGuide** — oreguide-landing-page.web.app
- MATLAB App: Axial Stress & Strain Analyser (App Designer)
- Demo video cut to exactly 60 seconds
