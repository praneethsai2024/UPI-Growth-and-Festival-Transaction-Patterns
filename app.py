import streamlit as st
from pathlib import Path
import pandas as pd
import plotly.graph_objects as go

st.set_page_config(page_title="UPI Growth and Festival Patterns", page_icon="📊", layout="wide")

NAVY, TEAL, SAFFRON, SLATE = "#1F3A5F", "#0F766E", "#F59E0B", "#64748B"

CSS = """
<style>
/* Page background: soft blue-green wash */
.stApp {background: linear-gradient(180deg, #E9F1F8 0%, #F2F7F5 55%, #E6F4F1 100%);}
[data-testid="stHeader"] {background: transparent;}

/* Sidebar: navy, matching the banner */
[data-testid="stSidebar"] {background: linear-gradient(180deg, #1F3A5F 0%, #163049 100%);}
[data-testid="stSidebar"] * {color: #E2E8F0;}
[data-testid="stSidebar"] small, [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {color: #94A3B8 !important;}
[data-testid="stSidebar"] hr {border-color: rgba(255,255,255,0.18);}

/* Headings in navy */
h1, h2, h3 {color: #1F3A5F;}

/* Containers stay white so content stands out on the coloured background */
[data-testid="stVerticalBlockBorderWrapper"] > div > div {background: #FFFFFF; border-radius: 14px;}

.hero {background: linear-gradient(135deg, #1F3A5F 0%, #0F766E 100%); color: white;
       padding: 26px 30px; border-radius: 16px; margin-bottom: 18px;
       box-shadow: 0 4px 16px rgba(31,58,95,0.18);}
.hero h1 {color: white; margin: 0; font-size: 2.1rem; line-height: 1.2;}
.hero p {margin: 8px 0 0 0; opacity: 0.92; font-size: 1rem;}
.kpi {background: white; border-radius: 14px; padding: 16px 20px; height: 100%;
      box-shadow: 0 2px 12px rgba(15,23,42,0.08); border-left: 6px solid var(--accent);}
.kpi .label {font-size: 0.8rem; color: #64748B; text-transform: uppercase; letter-spacing: 0.04em;}
.kpi .value {font-size: 1.8rem; font-weight: 700; color: #0F172A; margin-top: 2px;}
.kpi .note {font-size: 0.8rem; color: #64748B; margin-top: 2px;}
.callout {background: #FFFFFF; border-left: 5px solid #0F766E; padding: 14px 18px;
          border-radius: 10px; color: #134E4A; margin: 6px 0 16px 0; box-shadow: 0 2px 12px rgba(15,23,42,0.08);}
.badge {display: inline-block; padding: 3px 10px; border-radius: 999px;
        font-size: 0.78rem; font-weight: 600; margin-right: 6px;}
.b-official {background: #DCFCE7; color: #166534;}
.b-third {background: #FEF3C7; color: #92400E;}
.b-ai {background: #E0E7FF; color: #3730A3;}
.b-check {background: #DCFCE7; color: #166534;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

DATA = Path("dashboard_data")


@st.cache_data
def load(name):
    return pd.read_csv(DATA / name)


def kpi(label, value, note, color):
    st.markdown(
        f'<div class="kpi" style="--accent:{color}">'
        f'<div class="label">{label}</div>'
        f'<div class="value">{value}</div>'
        f'<div class="note">{note}</div></div>',
        unsafe_allow_html=True,
    )


fy = load("financial_years.csv")
profile = load("festival_profile.csv")
summary = load("festival_summary.csv")

PAGES = ["Overview", "Growth", "Festivals", "Method and limits", "Sources"]
ICONS = {"Overview": "🏠", "Growth": "📈", "Festivals": "🎉",
         "Method and limits": "📐", "Sources": "🗂️"}

with st.sidebar:
    st.markdown("### 📊 UPI Dashboard")
    page = st.radio("Go to", PAGES, key="page_choice",
                    format_func=lambda p: f"{ICONS[p]}  {p}")
    st.markdown("---")
    st.caption("Historical data, 2016 to 2026. Describes past patterns, not forecasts.")

st.markdown(
    '<div class="hero"><h1>UPI Growth and Festival Transaction Patterns</h1>'
    '<p>How India\'s digital payments grew over ten years, and how festival days '
    'compare with normal days.</p></div>',
    unsafe_allow_html=True,
)

if page == "Overview":
    st.subheader("Key results")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        kpi("Volume growth, FY2019-20", "132.2%", "year on year", TEAL)
    with c2:
        kpi("Volume growth, FY2025-26", "30.0%", "year on year, slowing", TEAL)
    with c3:
        kpi("Festival-day average", "-3.17%", "vs a normal same weekday", SAFFRON)
    with c4:
        kpi("Festival days below normal", "66 of 81", "usable festival days", SAFFRON)

    st.markdown(
        '<div class="callout"><b>What this shows:</b> transaction volume kept rising, '
        'while its growth rate slowed. On festival days, volume was on average below a '
        'normal same-weekday day. These are associations, not proven causes.</div>',
        unsafe_allow_html=True,
    )

    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            st.markdown("**Data checks**")
            for line in [
                "Monthly figures match NPCI for all 120 months",
                "Daily volumes match NPCI monthly totals in every month checked",
                "Three months differ by more than 0.1% in value",
                "May 2021 daily values are missing, so two festivals are excluded",
            ]:
                ok = not line.startswith(("Three", "May"))
                tag = "✅" if ok else "⚠️"
                st.markdown(f"{tag} {line}")
    with right:
        with st.container(border=True):
            st.markdown("**Headline numbers**")
            st.markdown(
                "- Average daily volume: **247.9 million** (Jun 2022 to May 2023) "
                "to **698.4 million** (Jul 2025 to Jun 2026)\n"
                "- Average transaction: **₹3,557** (Dec 2016) to **₹1,304** (Mar 2026)\n"
                "- Festival-day median: **-3.81%**\n"
                "- Holi: **-11.3%**, below normal in all five years"
            )

elif page == "Growth":
    st.subheader("Growth by financial year")
    recent = fy[fy["Financial_Year"] >= "2019-20"]

    fig = go.Figure()
    fig.add_bar(x=recent["Financial_Year"], y=recent["Volume_Growth_%"], name="Volume growth",
                marker_color=TEAL,
                text=recent["Volume_Growth_%"].round(0).astype(int).astype(str) + "%",
                textposition="outside")
    fig.add_bar(x=recent["Financial_Year"], y=recent["Value_Growth_%"], name="Value growth",
                marker_color=SAFFRON,
                text=recent["Value_Growth_%"].round(0).astype(int).astype(str) + "%",
                textposition="outside")
    fig.update_layout(template="plotly_white", barmode="group", height=460,
                      yaxis_title="Growth (%)", xaxis_title="Financial year",
                      legend=dict(orientation="h", y=1.08, x=0),
                      margin=dict(t=40, b=40))
    with st.container(border=True):
        st.plotly_chart(fig)
    st.caption("Starts at FY2019-20. FY2017-18 growth is about 5,000%, so it is left out to keep the other bars readable.")

    c1, c2, c3 = st.columns(3)
    with c1:
        kpi("Volume CAGR, 2019-20 to 2022-23", "88.4%", "average per year", TEAL)
    with c2:
        kpi("Volume CAGR, 2022-23 to 2025-26", "42.4%", "average per year", TEAL)
    with c3:
        kpi("Median yearly volume growth", "82.1%", "a typical year", TEAL)

elif page == "Festivals":
    st.subheader("Festival-day effect")
    tab1, tab2, tab3 = st.tabs(["📉 Profile", "🎉 By festival", "🧪 Robustness and control"])

    with tab1:
        avg0 = float(profile.loc[profile["Offset"] == 0, "mean"].iloc[0])
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=profile["Offset"], y=profile["mean"], mode="lines+markers",
                                 name="Average", line=dict(color=NAVY, width=3)))
        fig.add_trace(go.Scatter(x=profile["Offset"], y=profile["median"], mode="lines+markers",
                                 name="Median", line=dict(color=SAFFRON, dash="dash", width=2)))
        fig.add_hline(y=0, line_color="#94A3B8")
        fig.add_vline(x=0, line_dash="dot", line_color="#94A3B8")
        fig.add_annotation(x=0, y=avg0, text=f"Festival day: {avg0:.1f}%", showarrow=True,
                           arrowhead=2, ax=70, ay=-45, font=dict(color=NAVY))
        fig.update_layout(template="plotly_white", height=460,
                          xaxis_title="Days from festival (0 = festival day)",
                          yaxis_title="% vs normal same weekday",
                          legend=dict(orientation="h", y=1.08, x=0), margin=dict(t=40, b=40))
        with st.container(border=True):
            st.plotly_chart(fig)
        st.caption("Each point compares one day with the average of the same weekday 1 to 4 weeks away.")

    with tab2:
        styled = (summary.style
                  .format({"average": "{:.1f}", "median": "{:.1f}",
                           "lowest": "{:.1f}", "highest": "{:.1f}"})
                  .background_gradient(subset=["average"], cmap="RdYlGn", vmin=-12, vmax=12))
        st.dataframe(styled, hide_index=True)
        st.caption("Green means above normal, red means below. Maha Shivaratri has 2 years of data and Ram Navami has 3.")

    with tab3:
        sens = pd.DataFrame({
            "Baseline window": ["Narrow (1-2 weeks)", "Standard (1-4 weeks)", "Wide (1-8 weeks)"],
            "Average %": [-3.32, -3.17, -3.05],
            "Median %": [-3.96, -3.81, -2.79],
            "Holi average %": [-11.4, -11.3, -10.9],
            "Diwali average %": [8.1, 6.9, 6.8],
        })
        st.markdown("**Does the answer depend on the normal-day window?**")
        st.dataframe(sens, hide_index=True)
        st.caption("The average stays negative in all three windows (step 23).")

        st.markdown("**Control test: are festival dips unusual?**")
        c1, c2, c3 = st.columns(3)
        with c1:
            kpi("Ordinary days used", "680", "no festival within a week", TEAL)
        with c2:
            kpi("Typical day-to-day spread", "4.22%", "ordinary days vary this much", TEAL)
        with c3:
            kpi("Random groups as low", "0 of 10,000", "as low as the festival average", SAFFRON)
        st.caption("Festival average -3.17%. 95% range for this average: -4.27% to -1.96% (step 22).")

elif page == "Method and limits":
    st.subheader("How the festival effect is measured, and where it stops")
    left, right = st.columns(2)
    with left:
        with st.container(border=True):
            st.markdown("**Method**")
            st.markdown(
                "- **Window:** each festival, from 7 days before to 7 days after\n"
                "- **Baseline:** the same weekday 1 to 4 weeks before and after\n"
                "- **Exclusions:** other festival and listed-holiday days, and missing values\n"
                "- **Minimum:** at least four baseline values\n"
                "- **Control:** 680 ordinary days with no festival or holiday within a week"
            )
    with right:
        with st.container(border=True):
            st.markdown("**Limits**")
            st.markdown(
                "- About five years of daily data\n"
                "- A festival-day dip may come from the public holiday itself\n"
                "- Ganesh Chaturthi, the only non-listed festival, shows a similar dip\n"
                "- Results are associations, not causes\n"
                "- May 2021 daily values are missing\n"
                "- Early monthly values are rounded to zero\n"
                "- The daily file is third-party and not yet verified against NPCI"
            )

elif page == "Sources":
    st.subheader("Where the data came from")
    with st.container(border=True):
        st.markdown(
            '<span class="badge b-official">Official</span> **Monthly (UPI_01)**: '
            'NPCI Product Statistics UPI monthly sheets, 2016-17 to 2025-26. '
            '[npci.org.in/product/upi/product-statistics]'
            '(https://www.npci.org.in/product/upi/product-statistics). '
            'Downloaded 9 November 2026. All 120 months match NPCI for banks, volume and value.',
            unsafe_allow_html=True,
        )
    with st.container(border=True):
        st.markdown(
            '<span class="badge b-third">Third-party</span> **Daily (UPI_02)**: '
            'GitHub source attributed to knoxwave. Not an official NPCI download, '
            "and not yet verified against NPCI's Daily Statistics.",
            unsafe_allow_html=True,
        )
    with st.container(border=True):
        st.markdown(
            '<span class="badge b-ai">AI-assisted</span> **Festival (UPI_03)**: '
            'produced with AI assistance from the Python holidays library, version 0.108. '
            'All 177 dates reproduce exactly from the library. State-level dates still need '
            'checking against official notices.',
            unsafe_allow_html=True,
        )
    st.caption("The dashboard shows aggregated results only. The raw third-party daily file is not included.")