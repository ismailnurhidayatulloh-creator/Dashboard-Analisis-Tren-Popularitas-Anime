import html
import math
import re
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# KONFIGURASI HALAMAN
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Anime List | Jelajah Anime",
    page_icon="🎌",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_PATH = Path(__file__).with_name("anime.csv")

# Identitas pembuat dibuat tetap, bukan input yang dapat diedit dari dashboard.
CREATOR = {
    "Nama": "Ismail Nur Hidayatulloh",
    "NIM": "23090250006",
    "Kelas": "3A Sains Data",
    "Program Studi": "Sains Data",
    "Mata Kuliah": "Visualisasi Data",
    "Perguruan Tinggi": "UIN Salatiga",
}

SOURCE_URL = "https://www.kaggle.com/hernan4444/anime-recommendation-database-2020"
SOURCE_REPO = "https://github.com/Hernan4444/MyAnimeList-Database"
MAL_URL = "https://myanimelist.net/anime/"

# -----------------------------------------------------------------------------
# TEMA VISUAL: TERINSPIRASI TATA LETAK KATALOG MYANIMELIST
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;650;700;800&display=swap');

    :root {
        --sea: #073f56;
        --sea-mid: #155d78;
        --violet: #62678d;
        --rose: #d98dac;
        --rose-light: #f3a7c2;
        --pink: #f28fbd;
        --gold: #f2e39a;
        --coral: #f49a7d;
        --ink: #fff5f6;
        --muted: #f0dce8;
        --line: rgba(255, 221, 234, .25);
        --paper: rgba(61, 62, 103, .58);
        --canvas: #15536d;
        --sidebar: rgba(5, 42, 60, .94);
        --surface-raised: rgba(102, 77, 113, .62);
    }

    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    [data-testid="stAppViewContainer"], [data-testid="stMain"], section.main {
        background: transparent !important;
    }
    .stApp {
        background: linear-gradient(180deg,
            #063c53 0%,
            #0d526d 23%,
            #42627f 43%,
            #77708f 65%,
            #b47e9d 82%,
            #e99fba 100%);
        background-attachment: fixed;
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: rgba(5, 48, 67, .42); }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(4, 42, 60, .97), rgba(50, 51, 83, .96));
        border-right: 1px solid rgba(255, 220, 234, .22);
    }
    [data-testid="stSidebar"] * { color: var(--ink); }
    .block-container { max-width: 1460px; padding-top: 1.15rem; padding-bottom: 3rem; }
    h1, h2, h3, h4 { color: #fff0f6 !important; letter-spacing: -.025em; }
    p, li, label { color: #f6e7ee; }
    small, [data-testid="stCaptionContainer"] { color: #e8d5e3 !important; }

    [data-testid="stMetric"] {
        background: linear-gradient(145deg, rgba(5, 56, 76, .58), rgba(94, 70, 112, .62));
        border: 1px solid rgba(255, 220, 232, .24);
        border-radius: 10px;
        padding: 15px 17px;
        min-height: 106px;
        box-shadow: 0 7px 18px rgba(14, 25, 55, .22);
        backdrop-filter: blur(7px);
    }
    [data-testid="stMetricLabel"] p { color: var(--gold) !important; font-size: .78rem; font-weight: 650; }
    [data-testid="stMetricValue"] { color: #ffd2e4 !important; font-size: 1.65rem; font-weight: 750; }
    [data-testid="stMetricDelta"] { color: #f0dce8 !important; }

    [data-testid="stPlotlyChart"] {
        background: rgba(67, 58, 97, .43);
        border: 1px solid rgba(255, 221, 234, .25);
        border-radius: 10px;
        padding: 6px 7px 0 7px;
        box-shadow: 0 8px 18px rgba(20, 25, 54, .20);
        backdrop-filter: blur(6px);
    }
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        background: rgba(58, 57, 91, .58);
        border: 1px solid rgba(255, 221, 234, .25);
        border-radius: 9px;
        overflow: hidden;
    }
    [data-testid="stExpander"] { background: rgba(62, 57, 94, .55); border: 1px solid var(--line); border-radius: 9px; }
    [data-testid="stExpander"] summary, [data-testid="stExpander"] p { color: var(--ink) !important; }

    div.stButton > button, div[data-testid="stDownloadButton"] button {
        background: linear-gradient(100deg, #e98eaa, #e99583);
        color: #23394d;
        border: 1px solid rgba(255, 225, 232, .50);
        border-radius: 7px;
        font-weight: 750;
    }
    div.stButton > button:hover, div[data-testid="stDownloadButton"] button:hover {
        background: #f3b0c5; color: #18374c; border-color: #ffe0e9;
    }
    div[data-testid="stLinkButton"] a {
        border-radius: 7px; border-color: rgba(255, 220, 232, .42); color: #fff0f5; font-weight: 650;
        background: rgba(14, 73, 94, .72);
    }
    div[data-testid="stLinkButton"] a:hover { border-color: #ffd3e2; color: #fff; background: rgba(100, 70, 111, .85); }

    [data-baseweb="tab-list"] { gap: 7px; border-bottom: 1px solid var(--line); }
    [data-baseweb="tab"] { color: #f1dbe6; font-weight: 650; }
    [aria-selected="true"][data-baseweb="tab"] { color: var(--gold) !important; }
    [data-testid="stTextInput"] input,
    [data-testid="stSelectbox"] [data-baseweb="select"] > div,
    [data-testid="stMultiSelect"] [data-baseweb="select"] > div {
        border-radius: 7px;
        background: rgba(16, 62, 81, .83);
        border-color: rgba(255, 220, 232, .30);
        color: var(--ink);
    }
    [data-baseweb="popover"] [role="listbox"],
    [data-baseweb="menu"] { background: #254d68; }
    [data-baseweb="popover"] [role="option"] { color: var(--ink); }
    [data-baseweb="popover"] [role="option"]:hover { background: #526482; }
    [data-testid="stSlider"] { color: var(--rose-light); }
    [data-testid="stCheckbox"] label { color: var(--ink) !important; }
    [data-testid="stAlert"] { background: rgba(75, 67, 104, .78); border-color: rgba(255, 220, 232, .35); color: #fff2f5; }
    hr { border-color: var(--line) !important; }

    .topbar {
        display:flex; align-items:center; justify-content:space-between; gap:18px;
        background: linear-gradient(100deg, rgba(3, 47, 66, .86), rgba(61, 65, 103, .72));
        color:#fff; border:1px solid rgba(255, 218, 232, .25); border-radius:10px;
        padding:13px 19px; margin:0 0 18px 0;
        box-shadow:0 7px 18px rgba(11, 30, 54, .20);
        backdrop-filter: blur(8px);
    }
    .brand { display:flex; align-items:center; gap:10px; color:#fff4f7; font-weight:800; font-size:1.08rem; letter-spacing:-.03em; }
    .brand-mark {
        display:inline-flex; align-items:center; justify-content:center;
        width:31px; height:31px; border-radius:8px; background:#f3a5c2; color:#264762;
        font-size:1rem; font-weight:850;
    }
    .topbar-note { color:#f0dce9; font-size:.78rem; font-weight:550; }
    .hero {
        background: linear-gradient(118deg, rgba(4, 55, 75, .80) 0%, rgba(54, 69, 105, .66) 54%, rgba(159, 99, 133, .56) 100%);
        border:1px solid rgba(255, 224, 235, .28); border-radius:10px;
        padding:23px 25px; margin-bottom:16px;
        box-shadow:0 8px 20px rgba(18, 28, 55, .18);
        backdrop-filter: blur(7px);
    }
    .eyebrow { color:var(--gold); text-transform:uppercase; letter-spacing:.11em; font-size:.68rem; font-weight:800; margin-bottom:7px; }
    .hero-title { color:#ffb9d5; font-size:clamp(1.7rem,3vw,2.35rem); font-weight:800; line-height:1.14; letter-spacing:-.045em; margin:0 0 8px 0; }
    .hero-copy { color:#f7e9ef; font-size:.93rem; line-height:1.6; margin:0; max-width:900px; }
    .hero-meta { color:#f0d9e7; font-size:.76rem; margin-top:13px; }
    .section-heading { display:flex; align-items:center; gap:9px; margin:19px 0 10px 0; }
    .section-rule { width:4px; height:21px; background:var(--coral); border-radius:3px; box-shadow:0 0 9px rgba(244,154,125,.45); }
    .section-heading span { font-weight:750; color:var(--gold); font-size:1.03rem; }
    .section-sub { color:#f1dce8; font-size:.77rem; margin-top:-5px; margin-bottom:10px; }
    .info-panel {
        background:linear-gradient(135deg, rgba(32, 68, 91, .64), rgba(102, 73, 113, .57));
        border:1px solid rgba(255, 222, 234, .24); border-radius:9px;
        padding:15px 17px; margin:5px 0 13px 0;
        box-shadow:0 5px 13px rgba(24, 28, 56, .15);
    }
    .info-title { color:var(--gold); font-size:.9rem; font-weight:750; margin-bottom:6px; }
    .info-copy { color:#f7eaf0; font-size:.82rem; line-height:1.65; }
    .anime-item {
        background:var(--paper); border:1px solid var(--line); border-radius:9px;
        padding:13px 15px; margin:0 0 9px 0;
    }
    .anime-rank { color:#f1d6e3; font-size:.76rem; font-weight:700; padding-top:2px; }
    .anime-name { color:#ffc0d9; font-size:.94rem; font-weight:750; margin:0 0 4px 0; line-height:1.35; }
    .anime-alt { color:#eed5e3; font-size:.72rem; margin-bottom:5px; }
    .anime-meta { color:#f2e4eb; font-size:.74rem; line-height:1.55; }
    .score-chip {
        display:inline-block; background:rgba(226, 138, 153, .30); border:1px solid rgba(255, 210, 221, .48);
        color:#fff0bf; border-radius:6px; font-size:.85rem; font-weight:800;
        padding:5px 8px; min-width:49px; text-align:center;
    }
    .type-chip { display:inline-block; background:rgba(21, 83, 109, .65); border:1px solid rgba(192, 225, 231, .30); color:#e4f4f4; padding:4px 7px; border-radius:5px; font-size:.69rem; font-weight:700; }
    .identity-box { background:rgba(71, 63, 99, .62); border:1px solid rgba(255, 220, 232, .27); border-radius:8px; padding:12px 13px; }
    .identity-line { display:flex; justify-content:space-between; gap:10px; font-size:.76rem; padding:4px 0; border-bottom:1px solid rgba(255, 220, 232, .18); }
    .identity-line:last-child { border-bottom:0; }
    .identity-key { color:#f0d8e5; }
    .identity-value { color:#fff4f6; font-weight:650; text-align:right; }
    .source-note { color:#f0dce8; font-size:.73rem; line-height:1.6; }
    .footnote { color:#f2dfE9; font-size:.72rem; border-top:1px solid var(--line); margin-top:24px; padding-top:13px; }
    .footnote a { color:#ffe6a6; }
    </style>
    """,
    unsafe_allow_html=True,
)

# Palet grafik mengikuti referensi: coral, peach, lavender, kuning, dan teal.
BLUE = "#F49A7D"          # warna utama batang
BLUE_LIGHT = "#F6B59A"    # warna batang sekunder
TEXT = "#FFF0F3"
GRID = "rgba(255, 223, 234, 0.20)"
CHART_COLORS = ["#F49A7D", "#E78EB2", "#E9C86F", "#66B9C7", "#A994C8", "#D66F83", "#B2CDBB", "#E9B58C"]


def style_chart(fig, height=390):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color=TEXT, size=11),
        title=dict(font=dict(size=15, color="#F5E5A4"), x=0.02, xanchor="left"),
        margin=dict(l=26, r=22, t=58, b=38),
        height=height,
        colorway=CHART_COLORS,
        legend=dict(font=dict(color=TEXT), bgcolor="rgba(0,0,0,0)"),
        hoverlabel=dict(bgcolor="#344E68", bordercolor="#F1B5C9", font_color="#FFF3F5"),
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, zeroline=False, linecolor="rgba(255, 222, 234, 0.34)")
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zeroline=False, linecolor="rgba(255, 222, 234, 0.34)")
    return fig


def fmt_int(value):
    try:
        return f"{int(value):,}".replace(",", ".")
    except (TypeError, ValueError):
        return "0"


def fmt_score(value):
    if pd.isna(value):
        return "—"
    return f"{float(value):.2f}"


def safe_text(value, fallback="Tidak diketahui"):
    if pd.isna(value) or str(value).strip() in {"", "Unknown", "unknown", "nan", "None"}:
        return fallback
    return str(value).strip()


@st.cache_data(show_spinner="Membaca daftar anime...")
def load_data(path_string):
    """Membaca dataset MyAnimeList dan merapikan kolom yang bertipe teks."""
    data = pd.read_csv(path_string, low_memory=False)
    original_rows = len(data)

    required = {"MAL_ID", "Name", "Score", "Genres", "Type", "Episodes", "Premiered", "Members", "Favorites", "Popularity", "Rating", "Studios"}
    missing_columns = sorted(required.difference(data.columns))
    if missing_columns:
        raise ValueError("Kolom penting tidak ditemukan: " + ", ".join(missing_columns))

    for col in ["Score", "Episodes", "Ranked"]:
        if col in data.columns:
            data[col + "_num"] = pd.to_numeric(data[col].replace("Unknown", pd.NA), errors="coerce")

    for col in ["Members", "Favorites", "Watching", "Completed", "On-Hold", "Dropped", "Plan to Watch", "Popularity", "MAL_ID"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce").fillna(0)

    data["Name"] = data["Name"].fillna("Judul tidak diketahui").astype(str)
    for col in ["Genres", "Type", "Premiered", "English name", "Japanese name", "Studios", "Rating", "Source", "Duration"]:
        if col in data.columns:
            data[col] = data[col].fillna("Unknown").astype(str)

    data["Premiere_Year"] = pd.to_numeric(data["Premiered"].str.extract(r"(\d{4})", expand=False), errors="coerce")
    data["Premiere_Season"] = data["Premiered"].str.extract(r"^(Spring|Summer|Fall|Winter)", expand=False).fillna("Unknown")
    data["Genre_List"] = data["Genres"].apply(
        lambda value: [x.strip() for x in str(value).split(",") if x.strip() and x.strip() != "Unknown"]
    )
    data["Has_Hentai_Genre"] = data["Genre_List"].apply(lambda items: "Hentai" in items)
    data["Is_Adult"] = data["Has_Hentai_Genre"] | data["Rating"].str.contains("Hentai", case=False, na=False)

    # Nilai Unknown diperlakukan sebagai informasi yang tidak tersedia, bukan nol.
    data["Score_num"] = data["Score_num"].replace([float("inf"), float("-inf")], pd.NA)
    quality = data["Score_num"].notna()
    cleaning = {
        "rows": original_rows,
        "columns": len(data.columns),
        "scored": int(quality.sum()),
        "unscored": int((~quality).sum()),
        "adult_rows": int(data["Is_Adult"].sum()),
        "unknown_premiere": int(data["Premiere_Year"].isna().sum()),
    }
    return data, cleaning


if not DATA_PATH.exists():
    st.error("File anime.csv belum ditemukan. Letakkan anime.csv satu folder dengan app.py.")
    st.stop()

try:
    df, cleaning_info = load_data(str(DATA_PATH))
except Exception as exc:
    st.error(f"Dataset tidak dapat dibaca: {exc}")
    st.stop()

# -----------------------------------------------------------------------------
# SIDEBAR: FILTER DAN IDENTITAS TETAP
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🎌 Anime List")
    st.caption("JELAJAH KATALOG ANIME")
    st.divider()

    st.markdown("### Cari anime")
    search_text = st.text_input(
        "Judul anime",
        placeholder="Contoh: Naruto, One Piece...",
        label_visibility="collapsed",
    )

    st.markdown("### Saring daftar")
    available_types = sorted([x for x in df["Type"].dropna().unique() if x != "Unknown"])
    type_options = available_types + (["Tidak diketahui"] if (df["Type"] == "Unknown").any() else [])
    selected_type_labels = st.multiselect("Tipe tayangan", type_options, default=type_options)
    selected_types = ["Unknown" if value == "Tidak diketahui" else value for value in selected_type_labels]

    show_adult = st.checkbox(
        "Kategori Adult",
        value=False,
        help="Dataset juga memuat judul dengan genre atau rating.",
    )

    genre_base = df.copy() if show_adult else df.loc[~df["Is_Adult"]].copy()
    genre_options = sorted({genre for items in genre_base["Genre_List"] for genre in items})
    selected_genres = st.multiselect("Genre", genre_options, default=[])

    min_score = st.slider("Skor minimum", min_value=0.0, max_value=10.0, value=0.0, step=0.5)
    year_values = genre_base["Premiere_Year"].dropna()
    if not year_values.empty:
        min_year = int(year_values.min())
        max_year = int(year_values.max())
        year_range = st.slider(
            "Tahun penayangan perdana",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
        )
        include_unknown_year = st.checkbox("Sertakan tahun yang tidak diketahui", value=True)
    else:
        year_range = None
        include_unknown_year = True

    st.divider()
    st.markdown("### Identitas pembuat")
    identity_html = "".join(
        f'<div class="identity-line"><span class="identity-key">{html.escape(label)}</span><span class="identity-value">{html.escape(value)}</span></div>'
        for label, value in CREATOR.items()
    )
    st.markdown(f'<div class="identity-box">{identity_html}</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="source-note" style="margin-top:12px">Data: MyAnimeList Database 2020.<br>Antarmuka ini dibuat untuk keperluan akademik dan tidak berafiliasi dengan MyAnimeList.</div>',
        unsafe_allow_html=True,
    )

# Apply filters consistently across the dashboard.
filtered = df.copy()
if not show_adult:
    filtered = filtered.loc[~filtered["Is_Adult"]].copy()
if selected_types:
    filtered = filtered.loc[filtered["Type"].isin(selected_types)].copy()
else:
    filtered = filtered.iloc[0:0].copy()
if selected_genres:
    filtered = filtered.loc[filtered["Genre_List"].apply(lambda values: any(g in values for g in selected_genres))].copy()
if min_score > 0:
    filtered = filtered.loc[filtered["Score_num"].notna() & (filtered["Score_num"] >= min_score)].copy()
if year_range is not None:
    in_range = filtered["Premiere_Year"].between(year_range[0], year_range[1])
    if include_unknown_year:
        in_range = in_range | filtered["Premiere_Year"].isna()
    filtered = filtered.loc[in_range].copy()
if search_text.strip():
    pattern = re.escape(search_text.strip())
    search_mask = (
        filtered["Name"].str.contains(pattern, case=False, na=False)
        | filtered["English name"].str.contains(pattern, case=False, na=False)
        | filtered["Japanese name"].str.contains(pattern, case=False, na=False)
    )
    filtered = filtered.loc[search_mask].copy()

# -----------------------------------------------------------------------------
# HEADER
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="topbar">
        <div class="brand"><span class="brand-mark">A</span><span>Anime List</span></div>
        <div class="topbar-note">Daftar anime · Rating · Genre · Studio</div>
    </div>
    <div class="hero">
        <div class="eyebrow">Katalog dan statistik anime</div>
        <div class="hero-title">DASHBOARD ANALISIS TREN POPULARITAS GENRE ANIME</div>
        <p class="hero-copy">Jelajahi ribuan judul anime berdasarkan skor, genre, format tayangan, dan popularitas komunitas. Gunakan filter di samping untuk menemukan judul yang sesuai atau lihat gambaran umum koleksi anime.</p>
        <div class="hero-meta">Sumber data: MyAnimeList Database 2020 &nbsp; · &nbsp; Antarmuka berbahasa Indonesia</div>
    </div>
    """,
    unsafe_allow_html=True,
)

if filtered.empty:
    st.warning("Tidak ada anime yang cocok dengan filter saat ini. Coba longgarkan pencarian, skor minimum, atau pilihan genre.")
    st.stop()

# -----------------------------------------------------------------------------
# RINGKASAN DATA TERFILTER
# -----------------------------------------------------------------------------
scored = filtered.dropna(subset=["Score_num"]).copy()
avg_score = float(scored["Score_num"].mean()) if not scored.empty else float("nan")
unique_genres = len({g for items in filtered["Genre_List"] for g in items})
total_favorites = int(filtered["Favorites"].sum())

summary_tab, list_tab, analysis_tab = st.tabs(["Ringkasan", "Daftar anime", "Statistik"])

with summary_tab:
    st.markdown('<div class="section-heading"><div class="section-rule"></div><span>Gambaran umum</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Angka berikut mengikuti filter yang sedang dipilih.</div>', unsafe_allow_html=True)
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Jumlah judul", fmt_int(len(filtered)))
    k2.metric("Rata-rata skor", fmt_score(avg_score), help="Dihitung hanya dari anime yang memiliki skor numerik.")
    k3.metric("Judul memiliki skor", fmt_int(len(scored)))
    k4.metric("Favorit komunitas", fmt_int(total_favorites), help="Jumlah Favorites yang dijumlahkan dari seluruh judul terpilih; bukan jumlah pengguna unik.")

    st.markdown('<div class="section-heading"><div class="section-rule"></div><span>Anime yang banyak dibicarakan</span></div>', unsafe_allow_html=True)
    c_left, c_right = st.columns([1.15, 0.85], gap="large")
    with c_left:
        most_members = filtered.sort_values("Members", ascending=False).head(1)
        if not most_members.empty:
            item = most_members.iloc[0]
            title = html.escape(str(item["Name"]))
            genres = html.escape(safe_text(item["Genres"]))
            typ = html.escape(safe_text(item["Type"]))
            studio = html.escape(safe_text(item["Studios"]))
            mal_id = int(item["MAL_ID"])
            score = fmt_score(item["Score_num"])
            st.markdown(
                f'''<div class="info-panel">
                    <div class="eyebrow">Anggota terbanyak dalam pilihan saat ini</div>
                    <div style="font-size:1.26rem;font-weight:800;color:#ffc0d9;margin:2px 0 7px">{title}</div>
                    <div class="info-copy">{genres}</div>
                    <div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:13px;font-size:.78rem;color:#f2e4eb">
                        <span><b style="color:#fff4f6">{fmt_int(item['Members'])}</b> anggota</span>
                        <span><b style="color:#fff4f6">{score}</b> skor</span>
                        <span>{typ}</span>
                    </div>
                    <div class="source-note">Studio: {studio}</div>
                </div>''',
                unsafe_allow_html=True,
            )
            st.link_button("Lihat halaman di MyAnimeList ↗", f"{MAL_URL}{mal_id}")
    with c_right:
        top_favorite = filtered.sort_values("Favorites", ascending=False).head(5)
        st.markdown("**Paling banyak masuk daftar favorit**")
        if not top_favorite.empty:
            fav_view = top_favorite[["Name", "Score_num", "Favorites"]].copy()
            fav_view.columns = ["Judul", "Skor", "Favorit"]
            fav_view["Skor"] = fav_view["Skor"].apply(fmt_score)
            fav_view["Favorit"] = fav_view["Favorit"].apply(fmt_int)
            st.dataframe(fav_view, hide_index=True, use_container_width=True, height=245)

    st.markdown('<div class="section-heading"><div class="section-rule"></div><span>Beberapa judul dengan skor tertinggi</span></div>', unsafe_allow_html=True)
    best = scored.sort_values(["Score_num", "Members"], ascending=[False, False]).head(5)
    for idx, (_, item) in enumerate(best.iterrows(), start=1):
        col_rank, col_title, col_type, col_score, col_members, col_link = st.columns([0.05, 0.48, 0.12, 0.10, 0.14, 0.11], vertical_alignment="center")
        col_rank.markdown(f'<div class="anime-rank">{idx:02d}</div>', unsafe_allow_html=True)
        col_title.markdown(f'<div class="anime-name">{html.escape(str(item["Name"]))}</div><div class="anime-meta">{html.escape(safe_text(item["Genres"]))}</div>', unsafe_allow_html=True)
        col_type.markdown(f'<span class="type-chip">{html.escape(safe_text(item["Type"]))}</span>', unsafe_allow_html=True)
        col_score.markdown(f'<span class="score-chip">{fmt_score(item["Score_num"])}</span>', unsafe_allow_html=True)
        col_members.caption(f"{fmt_int(item['Members'])} anggota")
        col_link.link_button("MyAnimeList", f"{MAL_URL}{int(item['MAL_ID'])}")
        st.markdown("<div style='height:1px;background:rgba(255,220,232,.25);margin:3px 0 8px'></div>", unsafe_allow_html=True)

    st.markdown(
        '<div class="source-note">Catatan: skor kosong atau bertuliskan “Unknown” tidak dihitung sebagai 0. Dataset tidak menyertakan gambar sampul, sehingga daftar menampilkan informasi judul dan tautan menuju halaman MyAnimeList.</div>',
        unsafe_allow_html=True,
    )

with list_tab:
    st.markdown('<div class="section-heading"><div class="section-rule"></div><span>Daftar anime</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Cari judul, bandingkan skor, lalu buka halaman MyAnimeList untuk informasi lebih lanjut.</div>', unsafe_allow_html=True)

    sort_choice = st.selectbox(
        "Urutkan berdasarkan",
        ["Skor tertinggi", "Anggota terbanyak", "Favorit terbanyak", "Paling populer", "Judul A–Z"],
        index=0,
    )
    if sort_choice == "Skor tertinggi":
        listing = filtered.sort_values(["Score_num", "Members"], ascending=[False, False], na_position="last")
    elif sort_choice == "Anggota terbanyak":
        listing = filtered.sort_values("Members", ascending=False)
    elif sort_choice == "Favorit terbanyak":
        listing = filtered.sort_values("Favorites", ascending=False)
    elif sort_choice == "Paling populer":
        listing = filtered.sort_values("Popularity", ascending=True)
    else:
        listing = filtered.sort_values("Name", ascending=True)

    page_size = 12
    total_pages = max(1, math.ceil(len(listing) / page_size))
    page_number = st.selectbox("Halaman", list(range(1, total_pages + 1)), format_func=lambda x: f"{x} dari {total_pages}")
    first_index = (page_number - 1) * page_size
    page_data = listing.iloc[first_index:first_index + page_size]
    st.caption(f"Menampilkan {fmt_int(first_index + 1)}–{fmt_int(first_index + len(page_data))} dari {fmt_int(len(listing))} judul")

    for row_number, (_, item) in enumerate(page_data.iterrows(), start=first_index + 1):
        c1, c2, c3, c4 = st.columns([0.055, 0.60, 0.13, 0.13], vertical_alignment="center")
        c1.markdown(f'<div class="anime-rank">{row_number}</div>', unsafe_allow_html=True)
        alt_name = safe_text(item.get("English name", "Unknown"), "")
        alt_html = f'<div class="anime-alt">{html.escape(alt_name)}</div>' if alt_name and alt_name.lower() != "unknown" else ""
        episode = safe_text(item.get("Episodes", "Unknown"))
        premiered = safe_text(item.get("Premiered", "Unknown"))
        studio = safe_text(item.get("Studios", "Unknown"))
        c2.markdown(
            f'<div class="anime-name">{html.escape(str(item["Name"]))}</div>{alt_html}'
            f'<div class="anime-meta">{html.escape(safe_text(item["Genres"]))}<br>{html.escape(studio)} · {html.escape(premiered)}</div>',
            unsafe_allow_html=True,
        )
        c3.markdown(f'<span class="type-chip">{html.escape(safe_text(item["Type"]))}</span><br><span class="anime-meta">{html.escape(episode)} eps</span>', unsafe_allow_html=True)
        c4.markdown(f'<span class="score-chip">{fmt_score(item["Score_num"])}</span><br><span class="anime-meta">{fmt_int(item["Members"])} anggota</span>', unsafe_allow_html=True)
        st.markdown(
            f'<div style="text-align:right;margin:-2px 0 8px 0"><a style="color:#ffc0d9;text-decoration:none;font-size:.75rem;font-weight:650" href="{MAL_URL}{int(item["MAL_ID"])}" target="_blank">Lihat di MyAnimeList ↗</a></div>',
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:1px;background:rgba(255,220,232,.25);margin:0 0 8px'></div>", unsafe_allow_html=True)

    csv_bytes = listing.to_csv(index=False).encode("utf-8-sig")
    st.download_button("Unduh daftar sesuai filter (.csv)", data=csv_bytes, file_name="daftar_anime_terfilter.csv", mime="text/csv")

with analysis_tab:
    st.markdown('<div class="section-heading"><div class="section-rule"></div><span>Statistik dan temuan</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-sub">Lima grafik berikut berubah mengikuti filter di sebelah kiri.</div>', unsafe_allow_html=True)

    # 1. Top scores: tampilkan judul dengan skor tertinggi, dengan ambang keanggotaan komunitas.
    score_pool = scored.loc[scored["Members"] >= 10000].copy()
    if score_pool.empty:
        score_pool = scored.copy()
        score_threshold_note = "Tidak ada judul yang mencapai 10.000 anggota pada filter ini, sehingga daftar memakai seluruh judul yang memiliki skor."
    else:
        score_threshold_note = "Daftar ini dibatasi pada judul dengan sekurang-kurangnya 10.000 anggota agar judul yang ditampilkan juga memiliki jejak komunitas yang terlihat. Jumlah anggota bukan jumlah pemberi rating, sehingga ambang ini hanya membantu konteks popularitas, bukan ukuran statistik kualitas skor."
    top10 = score_pool.sort_values(["Score_num", "Members"], ascending=[False, False]).head(10).sort_values("Score_num", ascending=True)
    top_name = str(top10.iloc[-1]["Name"]) if not top10.empty else "—"
    top_score_val = float(top10["Score_num"].max()) if not top10.empty else float("nan")
    with st.container():
        st.markdown("**1. Sepuluh anime dengan skor tertinggi**")
        if not top10.empty:
            fig1 = px.bar(top10, x="Score_num", y="Name", orientation="h", text="Score_num", labels={"Score_num": "Skor rata-rata", "Name": "Judul anime"}, title="Skor tertinggi di antara judul terpilih")
            fig1.update_traces(marker_color=BLUE, texttemplate="%{x:.2f}", textposition="outside", cliponaxis=False, hovertemplate="%{y}<br>Skor: %{x:.2f}<extra></extra>")
            fig1.update_xaxes(range=[max(0, float(top10["Score_num"].min()) - 0.3), min(10.5, float(top10["Score_num"].max()) + 0.5)])
            fig1.update_layout(yaxis_title="", xaxis_title="Skor (0–10)")
            st.plotly_chart(style_chart(fig1, 420), use_container_width=True)
            explanation1 = (
                f"Grafik batang horizontal ini membandingkan sepuluh anime dengan skor rata-rata tertinggi pada data yang sedang dipilih. Variabel yang digunakan adalah nama anime dan Score, dengan satuan skor 0 sampai 10. Bentuk horizontal dipilih karena nama judul cukup panjang sehingga tetap mudah dibaca. Judul teratas pada pilihan ini adalah {top_name}, dengan skor {top_score_val:.2f}. {score_threshold_note} Perlu diingat, skor rata-rata tidak selalu berarti jumlah penilainya sama. Gunakan grafik ini sebagai titik awal untuk menemukan judul berperingkat tinggi, lalu periksa genre dan halaman detailnya sebelum memilih tontonan."
            )
            st.markdown(f'<div class="info-panel"><div class="info-title">Interpretasi</div><div class="info-copy">{html.escape(explanation1)}</div></div>', unsafe_allow_html=True)
        else:
            st.info("Belum ada judul dengan skor numerik pada pilihan filter ini.")

    # 2. Komposisi format tayangan.
    type_counts = filtered["Type"].replace({"Unknown": "Tidak diketahui"}).value_counts().rename_axis("Type").reset_index(name="Jumlah")
    with st.container():
        st.markdown("**2. Komposisi tipe tayangan**")
        if not type_counts.empty:
            fig2 = px.pie(type_counts, names="Type", values="Jumlah", hole=0.58, title="Pembagian anime berdasarkan format")
            fig2.update_traces(textposition="inside", textinfo="percent+label", marker=dict(colors=CHART_COLORS, line=dict(color="rgba(255, 224, 235, 0.45)", width=2)), hovertemplate="%{label}<br>Jumlah: %{value:,}<br>Proporsi: %{percent}<extra></extra>")
            fig2.update_layout(showlegend=True)
            st.plotly_chart(style_chart(fig2, 390), use_container_width=True)
            main_type = str(type_counts.iloc[0]["Type"])
            main_type_count = int(type_counts.iloc[0]["Jumlah"])
            share = main_type_count / max(1, int(type_counts["Jumlah"].sum())) * 100
            explanation2 = (
                f"Diagram donat memperlihatkan komposisi judul berdasarkan tipe tayangan, seperti TV, Movie, OVA, ONA, Special, dan Music. Variabel yang digunakan adalah Type dan jumlah judul pada setiap tipe. Diagram donat dipilih karena tujuan utamanya membandingkan bagian setiap kategori terhadap keseluruhan data, bukan menunjukkan urutan waktu. Dalam hasil filter ini, tipe yang paling banyak adalah {main_type}, sebanyak {fmt_int(main_type_count)} judul atau sekitar {share:.1f}% dari seluruh judul terpilih. Komposisi tersebut menunjukkan format yang paling sering tercatat dalam dataset, tetapi tidak otomatis berarti format itu paling disukai penonton. Untuk memahami minat komunitas, hasilnya perlu dibaca bersama skor dan jumlah anggota pada grafik lain."
            )
            st.markdown(f'<div class="info-panel"><div class="info-title">Interpretasi</div><div class="info-copy">{html.escape(explanation2)}</div></div>', unsafe_allow_html=True)

    # 3. Genre paling sering muncul. Satu anime dapat memiliki beberapa genre.
    genre_long = filtered[["Genre_List"]].explode("Genre_List").rename(columns={"Genre_List": "Genre"})
    genre_long = genre_long.loc[genre_long["Genre"].notna() & (genre_long["Genre"] != "")]
    genre_counts = genre_long["Genre"].value_counts().head(12).sort_values(ascending=True)
    with st.container():
        st.markdown("**3. Genre yang paling sering muncul**")
        if not genre_counts.empty:
            genre_chart = genre_counts.rename_axis("Genre").reset_index(name="Jumlah judul")
            fig3 = px.bar(genre_chart, x="Jumlah judul", y="Genre", orientation="h", title="Genre yang paling banyak tercatat")
            fig3.update_traces(marker_color=BLUE_LIGHT, hovertemplate="%{y}<br>Jumlah judul: %{x:,}<extra></extra>")
            fig3.update_layout(xaxis_title="Jumlah kemunculan pada judul", yaxis_title="")
            st.plotly_chart(style_chart(fig3, 430), use_container_width=True)
            leading_genre = str(genre_counts.idxmax())
            leading_genre_count = int(genre_counts.max())
            explanation3 = (
                f"Grafik batang horizontal ini menunjukkan genre yang paling sering muncul pada judul anime terpilih. Variabelnya adalah Genre dan jumlah judul yang mencantumkan genre tersebut. Grafik batang memudahkan perbandingan frekuensi antar kategori, terutama ketika nama genre cukup banyak. Genre yang paling sering muncul adalah {leading_genre}, tercatat pada {fmt_int(leading_genre_count)} judul. Satu anime dapat memiliki lebih dari satu genre, sehingga jumlah seluruh kemunculan genre bisa melebihi jumlah anime. Pola ini menggambarkan tema yang sering digunakan dalam katalog, bukan pangsa pasar yang saling terpisah. Bagi penonton, genre teratas dapat menjadi pintu pencarian awal; bagi pembuat konten, hasil ini memberi gambaran tema yang banyak hadir dalam koleksi."
            )
            st.markdown(f'<div class="info-panel"><div class="info-title">Interpretasi</div><div class="info-copy">{html.escape(explanation3)}</div></div>', unsafe_allow_html=True)

    # 4. Tren skor rata-rata per tahun premiere, hanya tahun yang cukup terwakili.
    yearly = scored.dropna(subset=["Premiere_Year"]).groupby("Premiere_Year").agg(
        average_score=("Score_num", "mean"),
        title_count=("MAL_ID", "count"),
    ).reset_index()
    yearly = yearly.loc[yearly["title_count"] >= 5].sort_values("Premiere_Year")
    with st.container():
        st.markdown("**4. Rata-rata skor menurut tahun perdana**")
        if not yearly.empty:
            fig4 = px.line(yearly, x="Premiere_Year", y="average_score", markers=True, title="Perubahan rata-rata skor dari tahun ke tahun", labels={"Premiere_Year": "Tahun perdana", "average_score": "Rata-rata skor"})
            fig4.update_traces(line=dict(color=BLUE, width=2.7), marker=dict(size=6, color=BLUE_LIGHT), hovertemplate="Tahun: %{x:.0f}<br>Rata-rata skor: %{y:.2f}<extra></extra>")
            fig4.update_yaxes(range=[0, 10])
            st.plotly_chart(style_chart(fig4, 390), use_container_width=True)
            highest_year = int(yearly.loc[yearly["average_score"].idxmax(), "Premiere_Year"])
            highest_year_score = float(yearly["average_score"].max())
            first_year = int(yearly["Premiere_Year"].min())
            last_year = int(yearly["Premiere_Year"].max())
            explanation4 = (
                f"Grafik garis ini memperlihatkan rata-rata skor anime berdasarkan tahun premiere atau tahun penayangan perdana yang tercatat. Variabel yang digunakan adalah Premiere_Year dan rata-rata Score. Grafik garis dipilih karena data memiliki urutan waktu, sehingga perubahan nilai antartahun lebih mudah diamati. Pada filter ini, rentang tahun yang terlihat adalah {first_year} sampai {last_year}; tahun dengan kurang dari lima judul berskor tidak ditampilkan agar titik yang terlalu sedikit tidak terlalu menonjol. Rata-rata tertinggi dalam rentang tersebut tercatat pada {highest_year}, yaitu {highest_year_score:.2f}. Hasil ini menunjukkan variasi skor antarangkatan rilis, tetapi tidak membuktikan bahwa anime dari satu tahun pasti lebih baik. Banyak judul belum memiliki informasi premiere, sehingga kesimpulan tren hanya berlaku untuk data bertahun yang tersedia."
            )
            st.markdown(f'<div class="info-panel"><div class="info-title">Interpretasi</div><div class="info-copy">{html.escape(explanation4)}</div></div>', unsafe_allow_html=True)
        else:
            st.info("Data tahun premiere berskor belum cukup untuk membentuk grafik garis. Coba perluas filter tahun atau genre.")

    # 5. Sebaran skor.
    with st.container():
        st.markdown("**5. Sebaran skor anime**")
        if len(scored) > 0:
            fig5 = px.histogram(scored, x="Score_num", nbins=20, title="Distribusi skor yang tercatat", labels={"Score_num": "Skor anime", "count": "Jumlah judul"})
            fig5.update_traces(marker_color=BLUE, marker_line_color="rgba(255, 224, 235, 0.45)", marker_line_width=1, hovertemplate="Rentang skor: %{x}<br>Jumlah judul: %{y:,}<extra></extra>")
            fig5.update_xaxes(range=[0, 10], dtick=1)
            fig5.update_layout(yaxis_title="Jumlah judul", bargap=0.08)
            st.plotly_chart(style_chart(fig5, 390), use_container_width=True)
            median_score = float(scored["Score_num"].median())
            score_band = int(((scored["Score_num"] >= 7) & (scored["Score_num"] < 8)).sum())
            score_band_share = score_band / len(scored) * 100
            explanation5 = (
                f"Histogram ini menunjukkan sebaran skor anime yang memiliki nilai numerik pada pilihan filter saat ini. Variabel yang digunakan adalah Score dengan rentang 0 sampai 10, sedangkan tinggi batang menunjukkan jumlah judul pada setiap interval skor. Histogram dipilih karena skor merupakan variabel numerik dan tujuan visualisasi adalah melihat konsentrasi serta penyebaran nilainya. Median skor pada data terpilih adalah {median_score:.2f}. Sebanyak {fmt_int(score_band)} judul atau {score_band_share:.1f}% berada pada rentang 7,0 hingga kurang dari 8,0. Bila batang banyak terkumpul pada rentang tertentu, berarti skor pada katalog cenderung berkonsentrasi di rentang tersebut. Skor bertuliskan “Unknown” tidak dimasukkan ke histogram, sehingga grafik tidak menganggap data yang belum tersedia sebagai nilai nol. Gunakan pola ini untuk memahami sebaran penilaian, bukan untuk menyimpulkan kualitas cerita secara keseluruhan."
            )
            st.markdown(f'<div class="info-panel"><div class="info-title">Interpretasi</div><div class="info-copy">{html.escape(explanation5)}</div></div>', unsafe_allow_html=True)
        else:
            st.info("Belum ada skor numerik untuk ditampilkan pada histogram.")

    st.markdown('<div class="section-heading"><div class="section-rule"></div><span>Kesimpulan</span></div>', unsafe_allow_html=True)
    if not scored.empty:
        best_overall = scored.sort_values("Score_num", ascending=False).iloc[0]
        most_common_type = filtered["Type"].value_counts().idxmax() if not filtered.empty else "—"
        most_common_genre = genre_counts.idxmax() if not genre_counts.empty else "belum dapat ditentukan"
        conclusion = (
            f"Pada pilihan filter saat ini terdapat {fmt_int(len(filtered))} judul anime, dengan rata-rata skor {avg_score:.2f} dari {fmt_int(len(scored))} judul yang memiliki skor numerik. Format yang paling banyak tercatat adalah {most_common_type}, sedangkan genre yang paling sering muncul adalah {most_common_genre}. Judul dengan skor tertinggi adalah {best_overall['Name']} ({float(best_overall['Score_num']):.2f}). "
            "Hasil ini memperlihatkan bahwa katalog dapat dibaca dari beberapa sisi: jumlah judul menunjukkan keragaman koleksi, genre menggambarkan tema yang sering muncul, dan skor memberi gambaran penilaian komunitas. Untuk memilih anime, sebaiknya skor tidak dijadikan satu-satunya patokan; pertimbangkan juga genre, format, jumlah anggota, dan preferensi pribadi."
        )
        st.markdown(f'<div class="info-panel"><div class="info-title">Ringkasan hasil analisis</div><div class="info-copy">{html.escape(conclusion)}</div></div>', unsafe_allow_html=True)
    else:
        st.info("Belum cukup data berskor untuk menyusun kesimpulan skor. Perluas filter untuk melihat hasil lainnya.")

# -----------------------------------------------------------------------------
# SUMBER DATA DAN CATATAN
# -----------------------------------------------------------------------------
st.markdown(
    f'''<div class="footnote">
        <b>Sumber data:</b> <a href="{SOURCE_URL}" target="_blank">Anime Recommendation Database 2020 di Kaggle</a>
        · <a href="{SOURCE_REPO}" target="_blank">Repositori dataset dan keterangannya</a>.<br>
        Dataset berasal dari data MyAnimeList yang dihimpun pada 2020. Nilai “Unknown” diperlakukan sebagai informasi yang tidak tersedia. Total anggota dan favorit merupakan akumulasi angka per judul, bukan jumlah orang unik.<br>
        <b>Dibuat oleh:</b> {html.escape(CREATOR['Nama'])} · {html.escape(CREATOR['NIM'])} · {html.escape(CREATOR['Kelas'])} · {html.escape(CREATOR['Mata Kuliah'])}.
    </div>''',
    unsafe_allow_html=True,
)
