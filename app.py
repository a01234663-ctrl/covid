"""
VacYap — Vaccine Market Intelligence Dashboard
Pfizer-inspired · Bone white background · Times New Roman
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import pycountry
import warnings
warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="VacYap · Market Intelligence",
    page_icon="💊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# PALETTE  (Pfizer blues on bone white)
# ─────────────────────────────────────────────────────────────────────────────
PF_BLUE   = "#0093D0"
PF_NAVY   = "#003087"
PF_TEAL   = "#00A591"
PF_RED    = "#E40046"
PF_ORANGE = "#F68D2E"
PF_GRAY   = "#B0C4D8"

BONE      = "#F8F5F0"   # bone white background
BONE2     = "#EDE8E0"   # slightly darker bone for cards
BONE3     = "#E2DDD5"   # border / divider
TEXT_DARK = "#1A1A2E"   # near-black text
TEXT_MID  = "#4A5568"   # mid-gray text
FONT      = "'Times New Roman', Times, serif"

# ─────────────────────────────────────────────────────────────────────────────
# GLOBAL CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  html, body,
  [data-testid="stAppViewContainer"],
  [data-testid="stMain"],
  [data-testid="stMainBlockContainer"],
  section[data-testid="stMain"] > div {{
      background-color: {BONE} !important;
      color: {TEXT_DARK} !important;
      font-family: {FONT} !important;
  }}
  /* hide sidebar entirely */
  [data-testid="stSidebar"],
  [data-testid="collapsedControl"] {{ display: none !important; }}
  #MainMenu, footer, header {{ visibility: hidden; }}
  div[data-testid="stDecoration"] {{ display: none; }}

  /* all text elements */
  p, li, span, div, label, h1, h2, h3, h4, h5, td, th {{
      font-family: {FONT} !important;
      color: {TEXT_DARK};
  }}

  /* ── HERO ── */
  .hero {{
      background: linear-gradient(135deg, {PF_NAVY} 0%, {PF_BLUE} 100%);
      padding: 52px 48px 40px;
      border-bottom: 4px solid {PF_BLUE};
      margin-bottom: 0;
  }}
  .hero-badge {{
      display: inline-block;
      background: rgba(255,255,255,0.15);
      border: 1px solid rgba(255,255,255,0.35);
      border-radius: 999px; padding: 4px 16px;
      font-size: 0.72rem; color: #FFFFFF;
      font-weight: 600; letter-spacing: 0.1em;
      text-transform: uppercase; margin-bottom: 14px;
      font-family: {FONT} !important;
  }}
  .hero-logo {{
      font-size: 3.4rem; font-weight: 800;
      color: #FFFFFF; letter-spacing: -1px;
      font-family: {FONT} !important;
  }}
  .hero-logo span {{ color: #A8DAFF; }}
  .hero-tagline {{
      font-size: 1rem; color: rgba(255,255,255,0.75);
      margin-top: 8px; font-family: {FONT} !important;
  }}

  /* ── KPI CARDS ── */
  .kpi-card {{
      background: {BONE2};
      border-radius: 10px; padding: 18px 22px;
      border-top: 4px solid {PF_BLUE};
      border: 1px solid {BONE3};
      box-shadow: 0 2px 12px rgba(0,0,0,0.07);
      margin-bottom: 8px;
  }}
  .kpi-card.teal   {{ border-top: 4px solid {PF_TEAL}; }}
  .kpi-card.red    {{ border-top: 4px solid {PF_RED}; }}
  .kpi-card.orange {{ border-top: 4px solid {PF_ORANGE}; }}
  .kpi-label {{
      font-size: 0.68rem; font-weight: 700;
      letter-spacing: 0.1em; text-transform: uppercase;
      color: {TEXT_MID}; margin-bottom: 6px;
      font-family: {FONT} !important;
  }}
  .kpi-value {{
      font-size: 2rem; font-weight: 800;
      color: {TEXT_DARK}; line-height: 1;
      font-family: {FONT} !important;
  }}
  .kpi-sub {{
      font-size: 0.74rem; color: {TEXT_MID};
      margin-top: 5px; font-family: {FONT} !important;
  }}

  /* ── SECTION TITLE ── */
  .sec-title {{
      font-size: 0.7rem; font-weight: 700;
      letter-spacing: 0.12em; text-transform: uppercase;
      color: {PF_NAVY}; border-bottom: 2px solid {PF_BLUE}44;
      padding-bottom: 8px; margin: 28px 0 16px;
      font-family: {FONT} !important;
  }}

  /* ── INSIGHT BOX ── */
  .insight {{
      background: {BONE2};
      border-left: 4px solid {PF_BLUE};
      border-radius: 0 8px 8px 0;
      padding: 12px 16px;
      font-size: 0.85rem; color: {TEXT_MID};
      line-height: 1.65; margin-top: 10px;
      font-family: {FONT} !important;
  }}
  .insight b {{ color: {PF_NAVY}; }}

  /* ── TABS ── */
  div[data-baseweb="tab-list"] {{
      background: {BONE2} !important;
      border-bottom: 2px solid {BONE3} !important;
      gap: 0 !important;
  }}
  div[data-baseweb="tab"] {{
      background: transparent !important;
      border: none !important;
      color: {TEXT_MID} !important;
      font-weight: 600 !important;
      font-size: 0.85rem !important;
      padding: 14px 20px !important;
      font-family: {FONT} !important;
  }}
  div[aria-selected="true"][data-baseweb="tab"] {{
      color: {PF_NAVY} !important;
      border-bottom: 3px solid {PF_BLUE} !important;
  }}

  /* ── FILTER LABELS ── */
  div[data-testid="stSelectbox"] label,
  div[data-testid="stMultiSelect"] label,
  div[data-testid="stSlider"] label {{
      color: {TEXT_MID} !important;
      font-size: 0.78rem !important;
      font-weight: 700 !important;
      text-transform: uppercase !important;
      letter-spacing: 0.06em !important;
      font-family: {FONT} !important;
  }}

  /* ── DATAFRAME ── */
  [data-testid="stDataFrame"] {{
      border-radius: 8px; overflow: hidden;
      border: 1px solid {BONE3};
  }}

  /* ── DOWNLOAD BTN ── */
  div[data-testid="stDownloadButton"] button {{
      background: {PF_BLUE} !important;
      color: white !important;
      border: none !important;
      border-radius: 6px !important;
      font-weight: 600 !important;
      font-family: {FONT} !important;
  }}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PLOTLY BASE THEME  (white/bone background)
# ─────────────────────────────────────────────────────────────────────────────
PLOTLY_BASE = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor=BONE,
    font=dict(color=TEXT_DARK, family=FONT, size=11),
    margin=dict(l=0, r=10, t=44, b=0),
    legend=dict(bgcolor="rgba(0,0,0,0)", font_size=11),
)

def pf_axes(fig):
    fig.update_xaxes(gridcolor=BONE3, linecolor=BONE3,
                     tickfont_color=TEXT_MID, title_font_color=TEXT_MID)
    fig.update_yaxes(gridcolor=BONE3, linecolor=BONE3,
                     tickfont_color=TEXT_MID, title_font_color=TEXT_MID)
    return fig


# ─────────────────────────────────────────────────────────────────────────────
# DATA LOADING  — iso3 duplicate bug fixed here
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_data(show_spinner="Cargando datos VacYap…")
def load_data():
    # ── COVID global ──────────────────────────────────────────────────────────
    covid = pd.read_csv("WHO-COVID-19-global-data.csv")
    covid.columns = covid.columns.str.strip()
    covid["Date_reported"] = pd.to_datetime(covid["Date_reported"], dayfirst=True, errors="coerce")
    for c in ["New_cases","New_deaths","Cumulative_cases","Cumulative_deaths"]:
        covid[c] = pd.to_numeric(covid[c], errors="coerce").fillna(0).clip(lower=0)
    covid = covid.dropna(subset=["Country","Date_reported"])

    _iso_cache = {}
    def to_iso3(c2):
        if c2 not in _iso_cache:
            try:   _iso_cache[c2] = pycountry.countries.get(alpha_2=c2).alpha_3
            except: _iso_cache[c2] = None
        return _iso_cache[c2]

    covid["iso3"] = covid["Country_code"].apply(to_iso3)

    covid_agg = (
        covid.groupby("iso3", dropna=True)
             .agg(
                 total_cases  = ("Cumulative_cases",  "max"),
                 total_deaths = ("Cumulative_deaths", "max"),
                 country_name = ("Country",            "first"),
                 region       = ("WHO_region",          "first"),
             )
             .reset_index()          # iso3 is now a plain column — no duplication
    )
    # covid_agg columns: iso3, total_cases, total_deaths, country_name, region

    # ── Vaccine uptake ─────────────────────────────────────────────────────────
    vac = pd.read_csv("COV_VAC_UPTAKE_2021_2023.csv")
    vac.columns = vac.columns.str.strip()
    vac["DATE"] = pd.to_datetime(vac["DATE"], errors="coerce")
    for c in ["COVID_VACCINE_ADM_TOT_A1D","COVID_VACCINE_ADM_TOT_BOOST",
              "COVID_VACCINE_ADM_TOT_CPS","COVID_VACCINE_ADM_TOT_DOSES",
              "COVID_VACCINE_ADM_TOT_DOSES_PER100","COVID_VACCINE_COV_TOT_A1D",
              "COVID_VACCINE_COV_TOT_BOOST","COVID_VACCINE_COV_TOT_CPS"]:
        vac[c] = pd.to_numeric(vac[c], errors="coerce")
    vac = vac.dropna(subset=["COUNTRY","DATE"])
    vac["month"] = vac["DATE"].dt.to_period("M").dt.to_timestamp()

    # Latest snapshot per country
    latest = vac.sort_values("DATE").groupby("COUNTRY", as_index=False).last()
    # latest columns: COUNTRY, COVID_VACCINE_*, DATE, month
    # COUNTRY = ISO-3 code  →  merge key with covid_agg.iso3

    merged = latest.merge(
        covid_agg,
        left_on="COUNTRY",
        right_on="iso3",
        how="inner"
    )
    # After merge: both 'COUNTRY' and 'iso3' exist — rename cleanly
    merged = merged.rename(columns={
        "COUNTRY":                           "iso3",
        "country_name":                      "country",
        "COVID_VACCINE_COV_TOT_A1D":         "coverage_1dose",
        "COVID_VACCINE_COV_TOT_CPS":         "coverage_full",
        "COVID_VACCINE_COV_TOT_BOOST":       "coverage_boost",
        "COVID_VACCINE_ADM_TOT_DOSES":       "total_doses",
        "COVID_VACCINE_ADM_TOT_DOSES_PER100":"doses_per_100",
        "COVID_VACCINE_ADM_TOT_A1D":         "people_1dose",
        "COVID_VACCINE_ADM_TOT_CPS":         "people_full",
        "COVID_VACCINE_ADM_TOT_BOOST":       "people_boost",
    })
    # Drop the now-redundant duplicate iso3 column that came from covid_agg
    # (after rename, 'COUNTRY' became 'iso3'; the original 'iso3' from covid_agg
    #  is still there with a suffix if pandas auto-renamed it — drop it safely)
    dup_cols = [c for c in merged.columns if c.endswith("_x") or c.endswith("_y")]
    merged.drop(columns=dup_cols, inplace=True, errors="ignore")
    # Also deduplicate any remaining iso3 columns
    merged = merged.loc[:, ~merged.columns.duplicated()]

    for col in ["coverage_full","coverage_1dose","coverage_boost"]:
        merged[col] = merged[col].clip(0,100).fillna(0)

    merged["vaccination_gap"] = (100 - merged["coverage_full"]).clip(0,100)
    merged["booster_gap"]     = (merged["coverage_full"] - merged["coverage_boost"]).clip(0)
    merged["mortality_norm"]  = (np.log1p(merged["total_deaths"].fillna(0)) /
                                  np.log1p(merged["total_deaths"].max()) * 100).fillna(0)
    merged["case_norm"]       = (np.log1p(merged["total_cases"].fillna(0)) /
                                  np.log1p(merged["total_cases"].max()) * 100).fillna(0)

    merged["MOI"] = (0.40*merged["vaccination_gap"] +
                     0.30*merged["mortality_norm"]   +
                     0.30*merged["case_norm"]).round(2)
    merged["MOI_norm"] = (merged["MOI"] / merged["MOI"].max() * 100).round(1)

    q66 = merged["MOI"].quantile(0.66)
    q33 = merged["MOI"].quantile(0.33)
    merged["priority"] = merged["MOI"].apply(
        lambda v: "Alta" if v>=q66 else ("Media" if v>=q33 else "Baja")
    )
    merged["booster_MOI"] = (
        0.60*(merged["booster_gap"] / merged["booster_gap"].max().clip(1) * 100) +
        0.40*merged["mortality_norm"]
    ).round(2)

    region_map = {
        "AFRO":"África","AMRO":"Américas","EMRO":"Mediterráneo Oriental",
        "EURO":"Europa","SEARO":"Asia SE","WPRO":"Pacífico Occidental","OTHER":"Otro"
    }
    merged["region_label"] = merged["region"].map(region_map).fillna(merged["region"])
    merged = merged.sort_values("MOI", ascending=False).reset_index(drop=True)
    merged["rank"] = merged.index + 1

    return merged, covid, vac


# ─────────────────────────────────────────────────────────────────────────────
# CHART FUNCTIONS
# ─────────────────────────────────────────────────────────────────────────────

def chart_scatter_highlight(df, x_col, y_col, threshold_col, top_pct,
                             xlabel, ylabel, title):
    """Highlight the top top_pct% of rows by threshold_col in red; rest in gray."""
    df = df.copy().dropna(subset=[x_col, y_col, threshold_col])
    n_highlight = max(1, int(len(df) * top_pct / 100))
    top_idx = df[threshold_col].nlargest(n_highlight).index
    above = df.loc[top_idx]
    below = df.drop(index=top_idx)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=below[x_col], y=below[y_col], mode="markers",
        name="Resto de paises",
        marker=dict(color=PF_GRAY, size=7, opacity=0.55,
                    line=dict(width=0.5, color=BONE3)),
        hovertemplate="<b>%{customdata[0]}</b><br>"+xlabel+": %{x:.1f}<br>"+ylabel+": %{y:.1f}<extra></extra>",
        customdata=below[["country"]].values,
    ))
    fig.add_trace(go.Scatter(
        x=above[x_col], y=above[y_col], mode="markers+text",
        name=f"Top {top_pct}% de oportunidad",
        marker=dict(color=PF_RED, size=10, opacity=0.95,
                    line=dict(width=1.2, color=TEXT_DARK)),
        text=above["country"].str.split().str[0],
        textposition="top center",
        textfont=dict(size=9, color=PF_RED, family=FONT),
        hovertemplate="<b>%{customdata[0]}</b><br>"+xlabel+": %{x:.1f}<br>"+ylabel+": %{y:.1f}<extra></extra>",
        customdata=above[["country"]].values,
    ))
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text=title, font_size=13, font_color=TEXT_DARK, x=0),
        xaxis_title=xlabel, yaxis_title=ylabel, height=440,
    )
    return pf_axes(fig)


def chart_ranking_bar(df, n=20):
    top = df.nlargest(n, "MOI")
    colors = [PF_BLUE if i < 5 else PF_GRAY for i in range(len(top))]
    fig = go.Figure(go.Bar(
        x=top["MOI"], y=top["country"], orientation="h",
        marker_color=colors,
        text=top["MOI"].round(1).astype(str),
        textposition="outside", textfont=dict(color=TEXT_DARK, family=FONT),
        hovertemplate="<b>%{y}</b><br>MOI: %{x:.1f}<extra></extra>",
    ))
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text="Ranking — Market Opportunity Index (Top 20)",
                   font_size=13, font_color=TEXT_DARK, x=0),
        height=520, xaxis_title="MOI",
        yaxis=dict(autorange="reversed", tickfont=dict(color=TEXT_MID, family=FONT),
                   gridcolor=BONE3),
        xaxis=dict(gridcolor=BONE3, tickfont=dict(color=TEXT_MID, family=FONT)),
    )
    return fig


def chart_world_map(df):
    # CRITICAL: select only the columns needed, deduplicate on iso3
    cols_needed = ["iso3","country","MOI_norm","vaccination_gap","priority"]
    # Keep only these columns, ensure no duplicates
    plot_df = (
        df[cols_needed]
        .drop_duplicates(subset=["iso3"])
        .reset_index(drop=True)
    )
    fig = px.choropleth(
        plot_df,
        locations="iso3",
        color="MOI_norm",
        hover_name="country",
        hover_data={
            "MOI_norm": True,
            "vaccination_gap": True,
            "priority": True,
            "iso3": False,
        },
        color_continuous_scale=[
            [0.0, "#E8F4FB"],
            [0.3, PF_BLUE],
            [0.7, PF_NAVY],
            [1.0, PF_RED],
        ],
        labels={"MOI_norm":"MOI (0-100)", "vaccination_gap":"Brecha (%)",
                "priority":"Prioridad"},
    )
    fig.update_traces(marker_line_color=BONE3, marker_line_width=0.4)
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text="Mapa Mundial — Oportunidad Comercial por País",
                   font_size=13, font_color=TEXT_DARK, x=0),
        geo=dict(bgcolor="rgba(0,0,0,0)", lakecolor=BONE,
                 landcolor=BONE2, showframe=False,
                 showcoastlines=True, coastlinecolor=BONE3),
        height=440,
        coloraxis_colorbar=dict(
            tickfont=dict(color=TEXT_MID, family=FONT),
            title=dict(text="MOI", font=dict(color=TEXT_MID, family=FONT)),
        ),
    )
    return fig


def chart_coverage_timeline(vac_df, highlighted):
    df = vac_df.copy()
    df["coverage"] = pd.to_numeric(df["COVID_VACCINE_COV_TOT_A1D"], errors="coerce")
    monthly = df.groupby(["COUNTRY","month"]).agg(
        coverage=("coverage","mean")).reset_index()

    def iso3_name(c):
        try: return pycountry.countries.get(alpha_3=c).name
        except: return c

    monthly["name"] = monthly["COUNTRY"].apply(iso3_name)

    fig = go.Figure()
    for _, grp in monthly.groupby("COUNTRY"):
        cname = grp["name"].iloc[0]
        if cname not in highlighted:
            fig.add_trace(go.Scatter(
                x=grp["month"], y=grp["coverage"],
                mode="lines", line=dict(color=PF_GRAY, width=0.8),
                opacity=0.3, showlegend=False, hoverinfo="skip",
            ))
    palette = [PF_BLUE, PF_TEAL, PF_ORANGE, PF_RED, PF_NAVY, "#7C3AED"]
    for i, cname in enumerate(highlighted):
        sub = monthly[monthly["name"]==cname]
        if sub.empty: continue
        fig.add_trace(go.Scatter(
            x=sub["month"], y=sub["coverage"],
            mode="lines+markers", name=cname,
            line=dict(color=palette[i%len(palette)], width=2.5),
            marker=dict(size=5),
            hovertemplate=f"<b>{cname}</b><br>%{{x|%b %Y}}<br>%{{y:.1f}}%<extra></extra>",
        ))
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text="Evolución de Cobertura Vacunal 2021–2023",
                   font_size=13, font_color=TEXT_DARK, x=0),
        xaxis_title="Fecha", yaxis_title="Cobertura (%)", height=420,
    )
    return pf_axes(fig)


def chart_heatmap_region(vac_df, df_merged):
    vac = vac_df.copy()
    vac["year"]     = pd.to_datetime(vac["DATE"], errors="coerce").dt.year
    vac["coverage"] = pd.to_numeric(vac["COVID_VACCINE_COV_TOT_A1D"], errors="coerce")
    vac_r = vac.merge(
        df_merged[["iso3","region_label"]].drop_duplicates("iso3"),
        left_on="COUNTRY", right_on="iso3", how="left"
    )
    heat = (
        vac_r.groupby(["region_label","year"])
             .agg(avg=("coverage","mean"))
             .reset_index()
             .pivot(index="region_label", columns="year", values="avg")
             .dropna(how="all")
    )
    fig = go.Figure(go.Heatmap(
        z=heat.values,
        x=[str(c) for c in heat.columns],
        y=heat.index.tolist(),
        colorscale=[[0,BONE2],[0.4,"#BDE0F5"],[0.7,PF_BLUE],[1.0,PF_NAVY]],
        text=heat.values.round(1),
        texttemplate="%{text}%",
        hovertemplate="Región: %{y}<br>Año: %{x}<br>%{z:.1f}%<extra></extra>",
        colorbar=dict(
            tickfont=dict(color=TEXT_MID, family=FONT),
            title=dict(text="Cob. %", font=dict(color=TEXT_MID, family=FONT)),
        ),
    ))
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text="Cobertura Promedio por Región y Año",
                   font_size=13, font_color=TEXT_DARK, x=0),
        height=320,
        xaxis=dict(tickfont=dict(color=TEXT_MID, family=FONT)),
        yaxis=dict(tickfont=dict(color=TEXT_MID, family=FONT)),
    )
    return fig


def chart_booster_bar(df, n=15):
    sub = df[df["coverage_full"]>30].nlargest(n,"booster_gap")
    colors = [PF_TEAL if i < 5 else PF_GRAY for i in range(len(sub))]
    fig = go.Figure(go.Bar(
        x=sub["booster_gap"], y=sub["country"], orientation="h",
        marker_color=colors,
        text=sub["booster_gap"].round(1).astype(str)+"%",
        textposition="outside",
        textfont=dict(color=TEXT_DARK, family=FONT),
        hovertemplate="<b>%{y}</b><br>Brecha Boost: %{x:.1f}%<extra></extra>",
    ))
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text="Oportunidad de Refuerzos — Top 15",
                   font_size=13, font_color=TEXT_DARK, x=0),
        height=420, xaxis_title="Brecha Boost (%)",
        yaxis=dict(autorange="reversed",
                   tickfont=dict(color=TEXT_MID, family=FONT), gridcolor=BONE3),
        xaxis=dict(gridcolor=BONE3, tickfont=dict(color=TEXT_MID, family=FONT)),
    )
    return fig


def chart_region_bar(df):
    reg = df.groupby("region_label").agg(
        MOI_avg=("MOI","mean"),
        n=("country","count"),
        n_alta=("priority", lambda x:(x=="Alta").sum()),
    ).reset_index().sort_values("MOI_avg", ascending=False)

    colors = [PF_BLUE if i < 2 else PF_GRAY for i in range(len(reg))]
    fig = go.Figure(go.Bar(
        x=reg["region_label"], y=reg["MOI_avg"],
        marker_color=colors,
        text=reg["MOI_avg"].round(1),
        textposition="outside",
        textfont=dict(color=TEXT_DARK, family=FONT),
        customdata=reg[["n","n_alta"]].values,
        hovertemplate="<b>%{x}</b><br>MOI: %{y:.1f}<br>Países: %{customdata[0]}<br>Alta: %{customdata[1]}<extra></extra>",
    ))
    fig.update_layout(**PLOTLY_BASE,
        title=dict(text="MOI Promedio por Región WHO",
                   font_size=13, font_color=TEXT_DARK, x=0),
        height=360, xaxis_title="Región", yaxis_title="MOI Promedio",
    )
    return pf_axes(fig)


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────
def main():
    try:
        df, covid_raw, vac_raw = load_data()
    except FileNotFoundError as e:
        st.error(f"❌ Archivo no encontrado: {e}. Asegúrate de estar en la carpeta correcta.")
        st.stop()

    all_countries = sorted(df["country"].dropna().unique())
    all_regions   = sorted(df["region_label"].dropna().unique())

    # ── HERO ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class='hero'>
      <div class='hero-badge'>B2G · Vaccine Intelligence Platform</div>
      <div class='hero-logo'>Vac<span>Yap</span></div>
      <div class='hero-tagline'>
        Identificación estratégica de mercados para venta de vacunas COVID a gobiernos &nbsp;·&nbsp;
        Datos OMS 2021–2023 &nbsp;·&nbsp; 217 países analizados
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── FILTER STRIP ──────────────────────────────────────────────────────────
    st.markdown("<div class='sec-title'>🎛 Filtros Globales</div>", unsafe_allow_html=True)
    fc1, fc2, fc3, fc4 = st.columns([2,2,2,2])
    with fc1:
        sel_regions  = st.multiselect("Región WHO", all_regions, default=all_regions)
    with fc2:
        sel_prio     = st.multiselect("Prioridad", ["Alta","Media","Baja"],
                                      default=["Alta","Media","Baja"])
    with fc3:
        cov_range    = st.slider("Cobertura completa (%)", 0, 100, (0, 80))
    with fc4:
        highlight_th = st.slider("Top % a destacar en gráficas", 5, 40, 20, step=5,
                                 help="Resalta el TOP X% de países con mayor oportunidad en rojo")

    mask = (
        df["region_label"].isin(sel_regions) &
        df["priority"].isin(sel_prio) &
        df["coverage_full"].between(cov_range[0], cov_range[1])
    )
    fd = df[mask].copy()

    # ── KPIs ──────────────────────────────────────────────────────────────────
    top1   = fd.iloc[0] if len(fd)>0 else None
    n_alta = int((fd["priority"]=="Alta").sum())
    avg_gap= fd["vaccination_gap"].mean()
    avg_cov= fd["coverage_full"].mean()

    k1,k2,k3,k4,k5 = st.columns(5)
    with k1:
        st.markdown(f"""<div class='kpi-card'>
          <div class='kpi-label'>Países Analizados</div>
          <div class='kpi-value'>{len(fd)}</div>
          <div class='kpi-sub'>con filtros actuales</div></div>""", unsafe_allow_html=True)
    with k2:
        cn = top1["country"] if top1 is not None else "—"
        mo = f"{top1['MOI']:.1f}" if top1 is not None else "—"
        st.markdown(f"""<div class='kpi-card red'>
          <div class='kpi-label'>Mayor Oportunidad</div>
          <div class='kpi-value' style='font-size:1.2rem'>{cn}</div>
          <div class='kpi-sub'>MOI = {mo}</div></div>""", unsafe_allow_html=True)
    with k3:
        st.markdown(f"""<div class='kpi-card orange'>
          <div class='kpi-label'>Brecha Promedio</div>
          <div class='kpi-value'>{avg_gap:.1f}%</div>
          <div class='kpi-sub'>sin cobertura completa</div></div>""", unsafe_allow_html=True)
    with k4:
        st.markdown(f"""<div class='kpi-card teal'>
          <div class='kpi-label'>Cobertura Promedio</div>
          <div class='kpi-value'>{avg_cov:.1f}%</div>
          <div class='kpi-sub'>serie primaria</div></div>""", unsafe_allow_html=True)
    with k5:
        st.markdown(f"""<div class='kpi-card'>
          <div class='kpi-label'>Prioridad Alta</div>
          <div class='kpi-value'>{n_alta}</div>
          <div class='kpi-sub'>países objetivo inmediato</div></div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── TABS ──────────────────────────────────────────────────────────────────
    tab1,tab2,tab3,tab4,tab5 = st.tabs([
        "🌍  Mapa Global",
        "📊  Análisis de Brechas",
        "🎯  Oportunidad Comercial",
        "📈  Evolución Temporal",
        "📋  Recomendaciones",
    ])

    # TAB 1 ───────────────────────────────────────────────────────────────────
    with tab1:
        st.markdown("<div class='sec-title'>Distribución Mundial de Oportunidad</div>",
                    unsafe_allow_html=True)
        c1,c2 = st.columns([3,2])
        with c1:
            st.plotly_chart(chart_world_map(fd), use_container_width=True)
        with c2:
            st.plotly_chart(chart_region_bar(fd), use_container_width=True)
            st.markdown(f"""<div class='insight'>
            💡 <b>Insight:</b> África y el Mediterráneo Oriental concentran los MOI
            más altos — brechas reales con capacidad de compra gubernamental activa.
            Se destacan el <b>top {highlight_th}%</b> de países por oportunidad.
            </div>""", unsafe_allow_html=True)

        st.markdown("<div class='sec-title'>Ranking Top 20 por MOI</div>",
                    unsafe_allow_html=True)
        st.plotly_chart(chart_ranking_bar(fd), use_container_width=True)
        st.markdown("""<div class='insight'>
        💡 <b>MOI:</b> brecha de vacunación (40%) + presión de mortalidad (30%) +
        carga de casos (30%). MOI alto = necesidad real + baja cobertura = argumento
        de venta al gobierno casi automático.
        </div>""", unsafe_allow_html=True)

    # TAB 2 ───────────────────────────────────────────────────────────────────
    with tab2:
        st.markdown("<div class='sec-title'>Scatter — Brecha vs. Dosis Administradas</div>",
                    unsafe_allow_html=True)
        st.markdown(f"""<div class='insight' style='margin-bottom:14px;'>
        🎛 Países con brecha ≥ <b>{highlight_th}%</b> aparecen en
        <span style='color:{PF_RED};font-weight:700;'>rojo</span>.
        Ajusta el slider "Umbral de destaque" para cambiar el filtro en tiempo real.
        </div>""", unsafe_allow_html=True)

        c1,c2 = st.columns(2)
        with c1:
            st.plotly_chart(chart_scatter_highlight(
                fd, "vaccination_gap", "doses_per_100",
                "vaccination_gap", highlight_th,
                "Brecha de Vacunación (%)", "Dosis por 100 hab.",
                "Brecha Vacunal vs. Dosis Administradas"
            ), use_container_width=True)
        with c2:
            st.plotly_chart(chart_scatter_highlight(
                fd, "MOI", "mortality_norm",
                "MOI", highlight_th,
                "Market Opportunity Index", "Presión de Mortalidad (norm.)",
                "Oportunidad Comercial vs. Necesidad Sanitaria"
            ), use_container_width=True)

        st.markdown("<div class='sec-title'>Detalle de Brechas — Top 30</div>",
                    unsafe_allow_html=True)
        gap_tbl = fd.nlargest(30,"vaccination_gap")[[
            "rank","country","region_label","coverage_full",
            "vaccination_gap","booster_gap","total_cases","priority"
        ]].copy()
        gap_tbl.columns=["#","País","Región","Cob. Completa (%)","Brecha (%)","Brecha Boost (%)","Infectados COVID","Prioridad"]

        def style_p(val):
            m={"Alta":"#FDECEA","Media":"#FFF8E1","Baja":"#E8F5E9"}
            t={"Alta":"#B71C1C","Media":"#E65100","Baja":"#1B5E20"}
            return f"background-color:{m.get(val,BONE)};color:{t.get(val,TEXT_DARK)};font-weight:700;"

        st.dataframe(
            gap_tbl.style.map(style_p,subset=["Prioridad"])
                         .format({"Cob. Completa (%)":"{:.1f}","Brecha (%)":"{:.1f}","Brecha Boost (%)":"{:.1f}","Infectados COVID":"{:,.0f}"}),
            use_container_width=True, height=380,
        )

    # TAB 3 ───────────────────────────────────────────────────────────────────
    with tab3:
        st.markdown("<div class='sec-title'>Oportunidad de Refuerzos (Booster Upsell)</div>",
                    unsafe_allow_html=True)
        c1,c2 = st.columns([3,2])
        with c1:
            st.plotly_chart(chart_booster_bar(fd), use_container_width=True)
        with c2:
            st.markdown(f"""<div class='insight' style='margin-top:30px;'>
            💡 <b>Estrategia Booster:</b> Países con cobertura primaria > 30% pero brecha de
            refuerzo alta representan recompra garantizada. El gobierno ya tiene la logística —
            solo necesita el producto. Umbral actual: <b>{highlight_th}%</b>.
            </div>""", unsafe_allow_html=True)
            st.plotly_chart(chart_scatter_highlight(
                fd[fd["coverage_full"]>30],
                "coverage_full","booster_gap","booster_gap", highlight_th,
                "Cobertura Primaria (%)","Brecha de Refuerzo (%)","Potencial Upsell Boost"
            ), use_container_width=True)

        st.markdown("<div class='sec-title'>Resumen por Región</div>", unsafe_allow_html=True)
        reg_sum = fd.groupby("region_label").agg(
            Países=("country","count"),
            MOI_Promedio=("MOI","mean"),
            Cobertura=("coverage_full","mean"),
            Brecha=("vaccination_gap","mean"),
            Alta=("priority", lambda x:(x=="Alta").sum()),
        ).reset_index().sort_values("MOI_Promedio",ascending=False)
        reg_sum.columns=["Región","Países","MOI Promedio","Cobertura Avg (%)","Brecha Avg (%)","# Alta"]
        st.dataframe(
            reg_sum.style.format({"MOI Promedio":"{:.1f}","Cobertura Avg (%)":"{:.1f}","Brecha Avg (%)":"{:.1f}"})
                         .background_gradient(subset=["MOI Promedio"], cmap="Blues"),
            use_container_width=True, height=280,
        )

    # TAB 4 ───────────────────────────────────────────────────────────────────
    with tab4:
        st.markdown("<div class='sec-title'>Evolución de Cobertura 2021–2023</div>",
                    unsafe_allow_html=True)
        top5 = df.nlargest(5,"MOI")["country"].tolist()
        sel_ts = st.multiselect("Países a destacar:", all_countries,
                                default=top5[:3], max_selections=6)
        st.plotly_chart(
            chart_coverage_timeline(vac_raw, sel_ts or top5[:3]),
            use_container_width=True
        )
        st.markdown("""<div class='insight'>
        💡 Países cuya curva se aplana en 2023 perdieron impulso en su programa nacional —
        los más receptivos a una propuesta gubernamental externa.
        </div>""", unsafe_allow_html=True)

        st.markdown("<div class='sec-title'>Heatmap — Cobertura por Región y Año</div>",
                    unsafe_allow_html=True)
        st.plotly_chart(chart_heatmap_region(vac_raw, df), use_container_width=True)

    # TAB 5 ───────────────────────────────────────────────────────────────────
    with tab5:
        st.markdown("<div class='sec-title'>Tabla de Recomendación Estratégica</div>",
                    unsafe_allow_html=True)
        st.markdown("""<div class='insight' style='margin-bottom:18px;'>
        Tabla consolidada con todos los indicadores.
        Rojo = prioridad inmediata de contacto B2G.
        Descarga el CSV para tu CRM o presentación ejecutiva.
        </div>""", unsafe_allow_html=True)

        rec = fd[["rank","country","region_label","coverage_full","vaccination_gap",
                   "booster_gap","total_cases","total_deaths","doses_per_100","MOI","priority"]
                ].head(50).copy()
        rec.columns=["#","País","Región","Cob. (%)","Brecha (%)","Boost Gap (%)",
                     "Casos","Muertes","Dosis/100","MOI","Prioridad"]

        def row_color(row):
            m={"Alta":"#FDECEA","Media":"#FFF8E1","Baja":"#E8F5E9"}
            t={"Alta":"#B71C1C","Media":"#E65100","Baja":"#1B5E20"}
            bg=m.get(row["Prioridad"],BONE); fg=t.get(row["Prioridad"],TEXT_DARK)
            return [f"background-color:{bg};color:{fg};"]*len(row)

        st.dataframe(
            rec.style.apply(row_color,axis=1)
                     .format({"Cob. (%)":"{:.1f}","Brecha (%)":"{:.1f}","Boost Gap (%)":"{:.1f}",
                              "Casos":"{:,.0f}","Muertes":"{:,.0f}",
                              "Dosis/100":"{:.1f}","MOI":"{:.1f}"}),
            use_container_width=True, height=520,
        )
        st.download_button(
            "⬇️ Descargar CSV de Oportunidades",
            rec.to_csv(index=False).encode("utf-8"),
            file_name="vacyap_oportunidades.csv",
            mime="text/csv",
        )

        st.markdown("<div class='sec-title'>Top 3 Recomendaciones Ejecutivas</div>",
                    unsafe_allow_html=True)
        cols3  = st.columns(3)
        labels3 = ["🔴 Contacto Inmediato","🟡 Mercado Secundario","🟢 Pipeline Q3"]
        accents = ["red","orange","teal"]
        for i,col in enumerate(cols3):
            if i < len(fd):
                r = fd.iloc[i]
                with col:
                    st.markdown(f"""<div class='kpi-card {accents[i]}'>
                      <div class='kpi-label'>{labels3[i]}</div>
                      <div class='kpi-value' style='font-size:1.1rem'>{r['country']}</div>
                      <div class='kpi-sub'>MOI {r['MOI']:.1f} · Brecha {r['vaccination_gap']:.0f}%
                       · {int(r['total_deaths']):,} muertes</div></div>""",
                      unsafe_allow_html=True)

    # FOOTER
    st.markdown(f"""
    <div style='text-align:center;padding:32px 0 16px;
                color:{TEXT_MID};font-size:0.75rem;
                font-family:{FONT};border-top:1px solid {BONE3};margin-top:24px;'>
      VacYap Intelligence Platform &nbsp;·&nbsp;
      Datos: WHO COVID-19 2021–2023 &nbsp;·&nbsp; Uso interno — confidencial
    </div>""", unsafe_allow_html=True)


if __name__ == "__main__":
    main()