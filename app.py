import json

import streamlit as st
import pandas as pd
import streamlit.components.v1 as components

from engine.simulation import create_initial_state, advance_day


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="FESTIQ | AI Event Manager",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# COLORFUL FUTURISTIC DESIGN
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Poppins:wght@400;600;700&display=swap');

/* Animated aurora background */
.stApp {
    background: linear-gradient(-45deg, #12002f, #3b0a63, #06285c, #04454f, #3d0a45);
    background-size: 400% 400%;
    animation: aurora 18s ease infinite;
    color: #ffffff;
    font-family: 'Poppins', sans-serif;
}
@keyframes aurora {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}
[data-testid="stHeader"] { background: transparent; }
p, label { color: #e4e6ff; }
h1, h2, h3 { font-family: 'Orbitron', sans-serif !important; }
h2, h3 { color: #ffffff !important; text-shadow: 0 0 14px rgba(190, 110, 255, 0.7); }

/* 3D hero banner */
.hero {
    position: relative; overflow: hidden;
    display: flex; align-items: center; justify-content: space-between; gap: 24px;
    padding: 34px 40px; margin-bottom: 12px; border-radius: 26px;
    background: linear-gradient(120deg, #ff2fb3, #7b35ff 45%, #00c2ff);
    box-shadow: 0 10px 0 #3b1591, 0 24px 45px rgba(0, 0, 0, 0.5);
}
.hero-title {
    font-family: 'Orbitron', sans-serif; font-weight: 900; line-height: 1.1;
    font-size: clamp(2.2rem, 6vw, 4.2rem); color: #ffffff;
    text-shadow: 1px 1px 0 #c9b6ff, 2px 2px 0 #b095ff, 3px 3px 0 #9674f5,
                 4px 4px 0 #7b55df, 5px 5px 0 #5f3bc0, 6px 6px 0 #46279c,
                 10px 14px 22px rgba(0, 0, 0, 0.55);
}
.hero-sub { margin-top: 14px; font-weight: 600; color: #ffffff; }

/* Rotating 3D cube */
.scene { width: 110px; height: 110px; perspective: 600px; flex-shrink: 0; margin-right: 20px; }
.cube {
    width: 100%; height: 100%; position: relative;
    transform-style: preserve-3d; animation: spin 10s linear infinite;
}
.face {
    position: absolute; width: 110px; height: 110px;
    display: flex; align-items: center; justify-content: center;
    font-size: 52px; border-radius: 16px; border: 2px solid rgba(255,255,255,0.8);
    background: linear-gradient(135deg, rgba(255,255,255,0.35), rgba(255,255,255,0.08));
}
.f1 {transform: translateZ(55px);}
.f2 {transform: rotateY(180deg) translateZ(55px);}
.f3 {transform: rotateY(90deg) translateZ(55px);}
.f4 {transform: rotateY(-90deg) translateZ(55px);}
.f5 {transform: rotateX(90deg) translateZ(55px);}
.f6 {transform: rotateX(-90deg) translateZ(55px);}
@keyframes spin {
    from {transform: rotateX(-20deg) rotateY(0deg);}
    to {transform: rotateX(-20deg) rotateY(360deg);}
}
@media (max-width: 700px) { .scene {display: none;} }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2a0a55, #141a4a, #06364f);
    border-right: 3px solid #ff4fd8;
    box-shadow: 8px 0 30px rgba(255, 79, 216, 0.2);
}
[data-testid="stSidebar"] [role="radiogroup"] label {
    width: 100%; padding: 10px 14px; margin-bottom: 8px; border-radius: 12px;
    background: rgba(255,255,255,0.07); box-shadow: 0 4px 0 rgba(0,0,0,0.35);
    transition: 0.2s;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover { transform: translateX(6px); background: rgba(255,255,255,0.16); }
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #ff2fb3, #7b35ff);
}

/* 3D tilting metric cards */
[data-testid="stMetric"] {
    border-radius: 20px; padding: 20px; border: 1px solid rgba(255,255,255,0.35);
    background: linear-gradient(135deg, #7b35ff, #3a1d9e);
    box-shadow: 0 8px 0 #24106b, 0 18px 30px rgba(0,0,0,0.4);
    transition: transform 0.3s, box-shadow 0.3s;
    margin-bottom: 8px;
}
[data-testid="stMetric"]:hover {
    transform: perspective(700px) rotateX(9deg) rotateY(-9deg) translateY(-6px) scale(1.03);
    box-shadow: 0 14px 0 #24106b, 0 30px 40px rgba(0,0,0,0.5);
}
[data-testid="stColumn"]:nth-of-type(2) [data-testid="stMetric"] { background: linear-gradient(135deg, #ff3fa4, #a3146b); box-shadow: 0 8px 0 #6b0d46, 0 18px 30px rgba(0,0,0,0.4); }
[data-testid="stColumn"]:nth-of-type(3) [data-testid="stMetric"] { background: linear-gradient(135deg, #ff9a1f, #c2410c); box-shadow: 0 8px 0 #7c2d12, 0 18px 30px rgba(0,0,0,0.4); }
[data-testid="stColumn"]:nth-of-type(4) [data-testid="stMetric"] { background: linear-gradient(135deg, #00c2a8, #046c7a); box-shadow: 0 8px 0 #03434c, 0 18px 30px rgba(0,0,0,0.4); }
[data-testid="stMetric"] * { color: #ffffff !important; }
[data-testid="stMetricValue"] { font-family: 'Orbitron', sans-serif; font-size: 1.7rem; }

/* 3D push buttons */
.stButton button, .stDownloadButton button {
    width: 100%; min-height: 52px; border: none; border-radius: 14px; font-weight: 700;
    color: #ffffff !important;
    background: linear-gradient(100deg, #7b35ff, #e23dca);
    box-shadow: 0 7px 0 #4a1a86, 0 12px 22px rgba(0,0,0,0.4);
    transition: 0.12s;
}
.stButton button p, .stDownloadButton button p { color: #ffffff; }
.stButton button:hover, .stDownloadButton button:hover { filter: brightness(1.2); }
.stButton button:active, .stDownloadButton button:active {
    transform: translateY(6px); box-shadow: 0 1px 0 #4a1a86;
}
.stButton button:disabled { filter: grayscale(0.8); opacity: 0.6; }

/* Glowing striped progress bars */
[data-testid="stProgressBarTrack"] { height: 16px; border-radius: 20px; background: rgba(0,0,0,0.4); overflow: hidden; }
[data-testid="stProgressBarTrack"] > div {
    height: 100%;
    background: repeating-linear-gradient(45deg, rgba(255,255,255,0.25) 0 10px, transparent 10px 20px),
                linear-gradient(90deg, #ff2fb3, #8b5cff, #21e6ff);
}

/* Glass panels */
[data-testid="stAlertContainer"], [data-testid="stExpander"], [data-testid="stDataFrame"],
[data-testid="stVegaLiteChart"] {
    border-radius: 16px; border: 1px solid rgba(255,255,255,0.25);
    background: rgba(255,255,255,0.09); backdrop-filter: blur(10px);
    box-shadow: 0 10px 28px rgba(0,0,0,0.3);
}
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #241a55; border: 1px solid #b47cff; border-radius: 12px;
}
hr { border: none; height: 3px; border-radius: 3px; background: linear-gradient(90deg, transparent, #ff4fd8, #35d9ff, transparent); }

/* Footer */
.footer {
    text-align: center; padding: 22px; border-radius: 20px;
    background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.2);
}

@media (prefers-reduced-motion: reduce) { .stApp, .cube { animation: none; } }
</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "game" not in st.session_state:
    st.session_state.game = create_initial_state()

if "scenario_preview" not in st.session_state:
    st.session_state.scenario_preview = "Baseline"

game = st.session_state.game


# =====================================================
# SCENARIO DATA
# =====================================================

SCENARIOS = {
    "Baseline": {
        "description": "Normal event operating conditions.",
        "budget": 0,
        "hype": 0,
        "energy": 0
    },

    "High Demand": {
        "description": "A sudden increase in audience demand.",
        "budget": -25000,
        "hype": 10,
        "energy": -8
    },

    "Weather Disruption": {
        "description": "Unexpected rain affects event operations.",
        "budget": -30000,
        "hype": -12,
        "energy": -5
    },

    "Volunteer Shortage": {
        "description": "Volunteer availability decreases.",
        "budget": -10000,
        "hype": -5,
        "energy": -20
    },

    "Sponsor Withdrawal": {
        "description": "A major sponsor withdraws financial support.",
        "budget": -80000,
        "hype": -5,
        "energy": -3
    }
}


# =====================================================
# HELPER FUNCTIONS
# =====================================================

def calculate_risk(budget, hype, energy):

    budget_health = max(
        0, min(100, budget / 500000 * 100)
    )

    health = (
        budget_health * 0.30
        + hype * 0.35
        + energy * 0.35
    )

    return round(100 - health)


def risk_label(score):

    if score < 25:
        return "Low Risk"
    elif score < 50:
        return "Moderate Risk"
    elif score < 75:
        return "High Risk"
    return "Critical Risk"


def calculate_projection(name):

    scenario = SCENARIOS[name]

    budget = max(
        0, game["budget"] + scenario["budget"]
    )

    hype = max(
        0, min(100, game["crowd_hype"] + scenario["hype"])
    )

    energy = max(
        0, min(100, game["team_energy"] + scenario["energy"])
    )

    risk = calculate_risk(budget, hype, energy)

    return {
        "Scenario": name,
        "Budget": budget,
        "Crowd Hype": hype,
        "Team Energy": energy,
        "Risk Score": risk,
        "Description": scenario["description"]
    }


def get_all_projections():

    return [
        calculate_projection(name)
        for name in SCENARIOS
    ]


def get_recommendation():

    return min(
        get_all_projections(),
        key=lambda item: item["Risk Score"]
    )


def show_risk():

    risk = calculate_risk(
        game["budget"],
        game["crowd_hype"],
        game["team_energy"]
    )

    st.metric(
        "Overall Risk",
        f"{risk}/100",
        risk_label(risk),
        delta_color="off"
    )

    st.progress(risk / 100)


# =====================================================
# SIDEBAR
# =====================================================

st.sidebar.markdown("# 🎯 FESTIQ")

st.sidebar.caption("✦ AI EVENT COMMAND CENTER ✦")

st.sidebar.divider()

PAGES = [
    "Overview",
    "Scenario Planner",
    "AI Agent",
    "Crisis Monitor",
    "Analytics"
]


def go_to(name):
    st.session_state.page = name
    st.session_state.scroll_top = st.session_state.get("scroll_top", 0) + 1


page = st.sidebar.radio(
    "NAVIGATION",
    PAGES,
    key="page"
)

st.sidebar.divider()

st.sidebar.markdown("### 🟢 SYSTEM STATUS")

if game["status"] == "Running":
    st.sidebar.success("Simulation Running")
elif game["status"] == "Completed":
    st.sidebar.success("Event Completed")
else:
    st.sidebar.error(game["status"])

st.sidebar.metric("📅 Days Remaining", game["days_left"])

st.sidebar.metric(
    "⚠️ Risk Index",
    f"{calculate_risk(game['budget'], game['crowd_hype'], game['team_energy'])}/100"
)

st.sidebar.divider()

st.sidebar.caption("FESTIQ | VERSION 3.0")
st.sidebar.caption("Powered by AI Decision Intelligence")


# =====================================================
# MAIN HEADER
# =====================================================

st.markdown("""
<div class="hero">
<div>
<div class="hero-title">FESTIQ</div>
<div class="hero-sub">AI Event Manager • Scenario Intelligence • Strategic Decisions</div>
</div>
<div class="scene"><div class="cube">
<div class="face f1">🎯</div><div class="face f2">🎉</div><div class="face f3">🤖</div>
<div class="face f4">💰</div><div class="face f5">⚡</div><div class="face f6">🚀</div>
</div></div>
</div>
""", unsafe_allow_html=True)

st.divider()


# =====================================================
# OVERVIEW PAGE
# =====================================================

if page == "Overview":

    st.subheader("🌈 Event Health Overview")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("💰 Budget", f"₹{game['budget']:,}")
    c2.metric("🎉 Crowd Hype", f"{game['crowd_hype']}%")
    c3.metric("⚡ Team Energy", f"{game['team_energy']}%")
    c4.metric("📅 Days Left", game["days_left"])

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("🏛️ Event Resource Overview")

        st.write("💰 Budget Health")

        st.progress(
            min(1.0, max(0.0, game["budget"] / 500000))
        )

        st.write("🎉 Crowd Engagement")

        st.progress(game["crowd_hype"] / 100)

        st.write("⚡ Team Performance")

        st.progress(game["team_energy"] / 100)

        st.divider()

        st.subheader("🚨 Latest Crisis")

        if game["history"]:

            latest = game["history"][-1]

            st.error(latest["crisis"])

            st.write(latest["crisis_description"])

            st.caption(
                f"Day {15 - latest['days_left']}"
            )

        else:

            st.info("No crisis detected yet.")

    with right:

        st.subheader("🤖 AI Strategy Recommendation")

        if game["history"]:

            latest = game["history"][-1]

            st.success("AI analysis completed")

            st.markdown("### 🧠 Selected Strategy")

            st.info(latest["ai_action"])

            st.markdown("### 💡 AI Reasoning")

            st.write(latest["ai_reason"])

        else:

            st.info("AI agent is waiting for the first simulation.")

        st.divider()

        st.subheader("⚠️ Overall Risk")

        show_risk()

    st.divider()

    st.subheader("🎮 Simulation Control")

    a, b, c = st.columns(3)

    with a:

        if st.button(
            "🚀 Advance One Day",
            disabled=game["status"] != "Running",
            type="primary"
        ):

            st.session_state.game = advance_day(
                st.session_state.game
            )

            st.rerun()

    with b:

        if st.button(
            "🤖 Run Full Simulation",
            disabled=game["status"] != "Running"
        ):

            while st.session_state.game["status"] == "Running":

                st.session_state.game = advance_day(
                    st.session_state.game
                )

            st.rerun()

    with c:

        if st.button("🔄 Reset Simulation"):

            st.session_state.game = create_initial_state()

            st.rerun()

    st.divider()

    st.subheader("🏟️ Event Overview")

    if game["history"]:

        latest = game["history"][-1]

        st.markdown(
            f"### Latest Update – Day {15 - latest['days_left']}"
        )

        st.write(f"🚨 Crisis: {latest['crisis']}")

        st.write(f"🤖 Strategy: {latest['ai_action']}")

        st.write(f"💡 Reason: {latest['ai_reason']}")

    else:

        st.info("Start your simulation to see event updates.")


# =====================================================
# SCENARIO PLANNER
# =====================================================

elif page == "Scenario Planner":

    st.subheader("🧠 Scenario Intelligence Center")

    st.write(
        "Compare different event conditions and discover "
        "which scenario provides the best resource health."
    )

    st.divider()

    st.subheader("🎛️ Select Scenario")

    selected = st.selectbox(
        "Choose an event scenario",
        list(SCENARIOS.keys()),
        key="scenario_preview"
    )

    projection = calculate_projection(selected)

    st.info(projection["Description"])

    a, b, c = st.columns(3)

    a.metric("💰 Projected Budget", f"₹{projection['Budget']:,}")

    b.metric("🎉 Crowd Hype", f"{projection['Crowd Hype']}%")

    c.metric("⚡ Team Energy", f"{projection['Team Energy']}%")

    st.divider()

    st.subheader("⚠️ Scenario Risk Assessment")

    st.metric(
        "Risk Index",
        f"{projection['Risk Score']}/100",
        risk_label(projection["Risk Score"]),
        delta_color="off"
    )

    st.progress(projection["Risk Score"] / 100)

    st.divider()

    st.subheader("📊 Scenario Comparison")

    comparison = pd.DataFrame(get_all_projections())

    st.dataframe(
        comparison[
            [
                "Scenario",
                "Budget",
                "Crowd Hype",
                "Team Energy",
                "Risk Score"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.subheader("📈 Risk Comparison")

    st.bar_chart(
        comparison.set_index("Scenario")["Risk Score"],
        color="#ff4fd8"
    )

    st.divider()

    st.subheader("🤖 AI Scenario Recommendation")

    recommendation = get_recommendation()

    st.success(
        f"Recommended: {recommendation['Scenario']}"
    )

    st.write(
        f"Projected Risk: {recommendation['Risk Score']}/100"
    )

    st.write(recommendation["Description"])

    st.caption(
        "Scenario projections do not change the actual simulation."
    )


# =====================================================
# AI AGENT
# =====================================================

elif page == "AI Agent":

    st.subheader("🤖 Autonomous AI Decision Center")

    st.write(
        "The AI agent analyzes event resources and chooses "
        "strategic responses to unexpected crises."
    )

    st.divider()

    if game["history"]:

        latest = game["history"][-1]

        st.success("AI analysis completed")

        st.subheader("🧠 Selected AI Strategy")

        st.info(latest["ai_action"])

        st.subheader("💡 AI Reasoning")

        st.write(latest["ai_reason"])

        st.divider()

        a, b, c = st.columns(3)

        a.metric("💰 Budget", f"₹{latest['budget']:,}")

        b.metric("🎉 Crowd Hype", f"{latest['crowd_hype']}%")

        c.metric("⚡ Team Energy", f"{latest['team_energy']}%")

        st.subheader("⚠️ Risk Assessment")

        show_risk()

    else:

        st.info("AI agent is waiting for the first simulation round.")

    st.divider()

    st.subheader("⚙️ AI Agent Capabilities")

    st.markdown("""
    - 🔍 Crisis identification
    - 💰 Budget recovery
    - 🎉 Crowd engagement optimization
    - ⚡ Team energy management
    - 🧠 Strategic action selection
    - ⚠️ Risk assessment
    """)


# =====================================================
# CRISIS MONITOR
# =====================================================

elif page == "Crisis Monitor":

    st.subheader("🚨 Crisis Monitoring Center")

    st.write(
        "Monitor unexpected incidents and examine the "
        "AI response to every crisis."
    )

    st.divider()

    if game["history"]:

        for record in reversed(game["history"]):

            day = 15 - record["days_left"]

            with st.expander(
                f"🚨 Day {day} – {record['crisis']}"
            ):

                st.markdown("### 📋 Crisis Description")

                st.write(record["crisis_description"])

                st.markdown("### 🤖 AI Selected Action")

                st.success(record["ai_action"])

                st.markdown("### 💡 AI Reasoning")

                st.write(record["ai_reason"])

                a, b, c = st.columns(3)

                a.metric("💰 Budget", f"₹{record['budget']:,}")

                b.metric("🎉 Crowd Hype", f"{record['crowd_hype']}%")

                c.metric("⚡ Team Energy", f"{record['team_energy']}%")

    else:

        st.info("No crises have been recorded yet.")

    st.divider()

    if game["history"]:

        st.subheader("📊 Crisis Statistics")

        counts = pd.Series(
            [r["crisis"] for r in game["history"]]
        ).value_counts()

        st.bar_chart(counts, color="#21e6ff")

        st.metric("Total Crises", len(game["history"]))


# =====================================================
# ANALYTICS
# =====================================================

elif page == "Analytics":

    st.subheader("📈 Event Performance Analytics")

    st.write(
        "Track the performance of your event throughout "
        "the 15-day simulation."
    )

    st.divider()

    if game["history"]:

        df = pd.DataFrame([
            {
                "Day": 15 - r["days_left"],
                "Budget": r["budget"],
                "Crowd Hype": r["crowd_hype"],
                "Team Energy": r["team_energy"]
            }
            for r in game["history"]
        ])

        st.subheader("💰 Budget Performance")

        st.line_chart(
            df.set_index("Day")["Budget"],
            color="#21e6ff"
        )

        st.subheader("🎉 Crowd Hype Performance")

        st.line_chart(
            df.set_index("Day")["Crowd Hype"],
            color="#ff4fd8"
        )

        st.subheader("⚡ Team Energy Performance")

        st.line_chart(
            df.set_index("Day")["Team Energy"],
            color="#ffb020"
        )

        st.divider()

        st.subheader("📋 Complete Event Report")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Download Event Report",
            data=df.to_csv(index=False),
            file_name="FESTIQ_Event_Report.csv",
            mime="text/csv"
        )

    else:

        st.info("Analytics will appear after simulation begins.")


# =====================================================
# BACK / NEXT BUTTONS
# =====================================================

st.divider()

index = PAGES.index(page)
back_col, _, next_col = st.columns([1, 2, 1])

if index > 0:
    back_col.button(
        f"⬅️ {PAGES[index - 1]}",
        on_click=go_to,
        args=(PAGES[index - 1],)
    )

if index < len(PAGES) - 1:
    next_col.button(
        f"{PAGES[index + 1]} ➡️",
        on_click=go_to,
        args=(PAGES[index + 1],)
    )


# =====================================================
# FOOTER
# =====================================================

st.divider()

st.markdown(
    "<div class='footer'><h3>🎯 FESTIQ</h3>"
    "<p>Autonomous AI Event Management System</p>"
    "<p>✦ Intelligent Decisions | Crisis Management | "
    "Scenario Intelligence ✦</p></div>",
    unsafe_allow_html=True
)


# Open the new page from the top after Back / Next
if st.session_state.get("scroll_top"):
    components.html(
        f"""<script>
        // {st.session_state.scroll_top}
        const main = window.parent.document.querySelector('[data-testid="stMain"]');
        if (main) main.scrollTo(0, 0);
        </script>""",
        height=0
    )


# =====================================================
# CURSOR DOT EFFECT
# =====================================================

DOTS_JS = """
(function () {
    const canvas = document.createElement('canvas');
    canvas.id = 'festiq-dots';
    canvas.style.cssText =
        'position:fixed;inset:0;width:100vw;height:100vh;' +
        'pointer-events:none;z-index:999999';
    document.body.appendChild(canvas);
    const ctx = canvas.getContext('2d');

    function resize() {
        const r = window.devicePixelRatio || 1;
        canvas.width = innerWidth * r;
        canvas.height = innerHeight * r;
        ctx.setTransform(r, 0, 0, r, 0, 0);
    }
    resize();
    addEventListener('resize', resize);

    let mx = innerWidth / 2, my = innerHeight / 2, x = mx, y = my;
    addEventListener('pointermove', e => { mx = e.clientX; my = e.clientY; });

    // Rings of dots around the cursor
    const dots = [];
    for (let ring = 1; ring <= 11; ring++) {
        const count = 10 + ring * 6;
        for (let i = 0; i < count; i++) {
            dots.push({
                a: (i / count) * Math.PI * 2 + Math.random() * 0.15,
                d: ring * 34 + Math.random() * 14,
                p: Math.random() * Math.PI * 2
            });
        }
    }

    function draw(t) {
        x += (mx - x) * 0.08;    // smooth following
        y += (my - y) * 0.08;
        ctx.clearRect(0, 0, innerWidth, innerHeight);
        ctx.lineCap = 'round';
        for (const dot of dots) {
            const wave = Math.sin(t / 600 - dot.d / 45 + dot.p * 0.3);
            const d = dot.d + wave * 9;
            const px = x + Math.cos(dot.a) * d;
            const py = y + Math.sin(dot.a) * d;
            // blue at the top, purple in the middle, red at the bottom
            const hue = 220 + (Math.sin(dot.a) + 1) * 67;
            const fade = Math.max(0, 1 - d / 420);
            const size = 1.5 + 2.5 * fade + wave * 0.6;
            ctx.strokeStyle = 'hsla(' + hue + ',95%,68%,' + Math.min(1, fade * 1.5) + ')';
            ctx.lineWidth = Math.max(1, size);
            ctx.beginPath();
            ctx.moveTo(px, py);
            ctx.lineTo(px + Math.cos(dot.a) * size * 1.4, py + Math.sin(dot.a) * size * 1.4);
            ctx.stroke();
        }
        requestAnimationFrame(draw);
    }
    requestAnimationFrame(draw);
})();
"""

# Added to the main page once, so it survives Streamlit reruns
components.html(
    f"""<script>
    const doc = window.parent.document;
    if (!doc.getElementById('festiq-dots')) {{
        const s = doc.createElement('script');
        s.textContent = {json.dumps(DOTS_JS)};
        doc.body.appendChild(s);
    }}
    </script>""",
    height=0
)
