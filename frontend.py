import html
import os
import streamlit as st
import requests
import plotly.graph_objects as go

API_URL = os.getenv("PREDICTION_API_URL", "http://127.0.0.1:8000/predict")

OCCUPATIONS = [
    "retired",
    "freelancer",
    "student",
    "government_job",
    "business_owner",
    "unemployed",
    "private_job",
]

st.set_page_config(
    page_title="Policy Lens | Premium category estimate",
    page_icon="P",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@500;600&family=Newsreader:opsz,wght@6..72,500;6..72,600&display=swap');

    :root {
        --ink: #141f1c;
        --muted: #465450;
        --paper: #f4f3ee;
        --surface: #ffffff;
        --surface-alt: #f9f8f4;
        --line: #cfd5d1;
        --border-dark: #182824;
        --accent: #0f5c4d;
        --accent-hover: #0a4237;
        --high: #b91c1c;
        --medium: #b45309;
        --low: #15803d;
    }
    .stApp {
        color: var(--ink);
        background: var(--paper);
        font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    [data-testid="stHeader"] { background: transparent; }
    .block-container { max-width: 1180px; padding-top: 1.4rem; padding-bottom: 3rem; }
    h1, h2, h3, h4 { color: var(--ink); }
    h1 {
        font-family: 'Newsreader', Georgia, serif;
        font-size: 2.85rem;
        line-height: 1.06;
        font-weight: 500;
        letter-spacing: -0.02em;
    }
    h2, h3, h4 { font-family: 'DM Sans', sans-serif; font-weight: 600; }
    p, .stCaption { color: var(--muted); }
    label, [data-testid="stWidgetLabel"] p {
        color: var(--ink) !important;
        font-weight: 600 !important;
        font-size: .84rem !important;
    }
    [data-testid="stForm"] [data-testid="stNumberInputContainer"],
    [data-testid="stForm"] [data-testid="stTextInput"] [data-baseweb="input"],
    [data-testid="stForm"] [data-testid="stSelectbox"] [data-baseweb="select"] > div {
        background-color: #ffffff !important;
        color: var(--ink) !important;
        border: 1.5px solid #3d4f49 !important;
        border-radius: 4px !important;
        box-shadow: none !important;
    }
    [data-testid="stForm"] [data-testid="stNumberInput"] [data-baseweb="input"],
    [data-testid="stForm"] [data-baseweb="base-input"],
    [data-testid="stForm"] [data-baseweb="input"] input,
    [data-testid="stForm"] [data-baseweb="select"] > div > div {
        background-color: transparent !important;
        color: var(--ink) !important;
        border: 0 !important;
        box-shadow: none !important;
    }
    [data-testid="stForm"] [data-baseweb="select"] span,
    [data-testid="stForm"] [data-testid="stRadio"] label p {
        color: var(--ink) !important;
    }
    [data-testid="InputInstructions"] {
        display: none !important;
    }
    [data-testid="stForm"] [data-testid="stNumberInputContainer"]:focus-within,
    [data-testid="stForm"] [data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
    [data-testid="stForm"] [data-testid="stSelectbox"] [data-baseweb="select"] > div:focus-within {
        border-color: var(--accent) !important;
        box-shadow: 0 0 0 2px rgba(15, 92, 77, .18) !important;
    }
    .masthead {
        display: flex;
        align-items: center;
        gap: .85rem;
        padding: 0 0 1rem;
        border-bottom: 1.5px solid var(--border-dark);
    }
    .brand-mark {
        display: grid;
        place-items: center;
        width: 2.1rem;
        height: 2.1rem;
        border-radius: 4px;
        background: var(--border-dark);
        color: #ffffff;
        font-family: 'Newsreader', Georgia, serif;
        font-size: 1.25rem;
        font-weight: 600;
    }
    .brand-name { color: var(--ink); font-size: .95rem; font-weight: 700; line-height: 1.1; }
    .brand-kicker {
        color: var(--muted);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .66rem;
        letter-spacing: .1em;
    }
    .masthead-note {
        margin-left: auto;
        color: var(--muted);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .72rem;
        letter-spacing: .06em;
    }
    .hero { padding: 1.8rem 0 1.5rem; }
    .eyebrow {
        color: var(--accent);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .72rem;
        font-weight: 600;
        letter-spacing: .12em;
        margin: 0 0 .5rem;
    }
    .hero h1 { margin: 0; color: var(--ink); }
    .hero h1 span { color: var(--accent); }
    .hero-copy {
        max-width: 40rem;
        margin: .75rem 0 0;
        color: var(--muted);
        font-size: .95rem;
        line-height: 1.55;
    }
    .st-key-member_card,
    .st-key-result_card,
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1.5px solid var(--border-dark) !important;
        background: var(--surface) !important;
        border-radius: 6px !important;
        box-shadow: none !important;
    }
    [data-testid="stForm"] {
        border: 0 !important;
        padding: 0 !important;
    }
    .section-label {
        color: var(--muted);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .72rem;
        font-weight: 600;
        letter-spacing: .1em;
        text-transform: uppercase;
        margin-bottom: .25rem;
    }
    .section-title {
        color: var(--ink);
        font-family: 'Newsreader', Georgia, serif;
        font-size: 1.55rem;
        font-weight: 600;
        line-height: 1.15;
        margin: 0;
    }
    .section-copy {
        color: var(--muted);
        font-size: .84rem;
        margin: .35rem 0 1.1rem;
        padding-bottom: .85rem;
        border-bottom: 1px solid var(--line);
    }
    [data-testid="stFormSubmitButton"] > button {
        border-radius: 4px;
        border: 1px solid var(--border-dark);
        min-height: 2.9rem;
        background: var(--accent);
        color: #ffffff !important;
        font-size: .92rem;
        font-weight: 600;
        letter-spacing: .01em;
        box-shadow: none;
    }
    [data-testid="stFormSubmitButton"] > button:hover {
        background: var(--accent-hover);
        color: #ffffff !important;
    }
    [data-testid="stFormSubmitButton"] > button:focus-visible {
        outline: 2px solid var(--border-dark);
        outline-offset: 2px;
    }
    [data-testid="stFormSubmitButton"] > button p {
        color: #ffffff !important;
        font-weight: 600 !important;
    }
    .result-banner {
        padding: .95rem 1.1rem;
        border: 1px solid var(--line);
        border-left: 4px solid var(--accent);
        border-radius: 4px;
        background: var(--surface-alt);
        margin-bottom: .9rem;
    }
    .result-banner.tone-high { border-left-color: var(--high); }
    .result-banner.tone-medium { border-left-color: var(--medium); }
    .result-banner.tone-low { border-left-color: var(--low); }
    .result-kicker {
        color: var(--muted);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .7rem;
        font-weight: 600;
        letter-spacing: .1em;
        text-transform: uppercase;
    }
    .result-row {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        gap: 1rem;
        margin-top: .3rem;
        flex-wrap: wrap;
    }
    .result-category {
        color: var(--ink);
        font-family: 'Newsreader', Georgia, serif;
        font-size: 2.4rem;
        font-weight: 600;
        line-height: 1.05;
    }
    .result-confidence {
        font-family: 'IBM Plex Mono', monospace;
        font-size: .82rem;
        font-weight: 600;
        color: var(--ink);
    }
    .profile-grid {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        border: 1px solid var(--line);
        border-radius: 4px;
        margin: .75rem 0 1.1rem;
        background: var(--surface);
    }
    .profile-cell {
        padding: .55rem .7rem;
        border-right: 1px solid var(--line);
    }
    .profile-cell:last-child { border-right: 0; }
    .profile-cell-label {
        color: var(--muted);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .65rem;
        letter-spacing: .08em;
        text-transform: uppercase;
    }
    .profile-cell-value {
        color: var(--ink);
        font-size: .86rem;
        font-weight: 600;
        margin-top: .15rem;
    }
    .empty-result {
        min-height: 18rem;
        display: flex;
        flex-direction: column;
        justify-content: center;
        padding: 1.5rem;
        border: 1px dashed #8c9994;
        border-radius: 4px;
        background: var(--surface-alt);
    }
    .empty-index {
        color: var(--accent);
        font-family: 'IBM Plex Mono', monospace;
        font-size: .72rem;
        font-weight: 600;
        letter-spacing: .1em;
    }
    .empty-title {
        color: var(--ink);
        font-family: 'Newsreader', Georgia, serif;
        font-size: 1.65rem;
        font-weight: 600;
        margin: .45rem 0 .4rem;
    }
    .empty-copy {
        max-width: 24rem;
        color: var(--muted);
        font-size: .86rem;
        line-height: 1.55;
    }
    .fineprint {
        border-top: 1px solid var(--line);
        margin-top: 2rem;
        padding-top: .9rem;
        color: var(--muted);
        font-size: .76rem;
        line-height: 1.55;
    }
    @media (max-width: 760px) {
        .block-container { padding: .8rem 1rem 2rem; }
        h1 { font-size: 2.2rem; }
        .hero { padding: 1.4rem 0 1.1rem; }
        .masthead-note { display: none; }
        .profile-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
        .profile-cell:nth-child(2) { border-right: 0; }
        .profile-cell:nth-child(1),
        .profile-cell:nth-child(2) { border-bottom: 1px solid var(--line); }
        .result-category { font-size: 2rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


st.markdown(
    """
    <div class="masthead">
      <div class="brand-mark">P</div>
      <div>
        <div class="brand-name">Policy Lens</div>
        <div class="brand-kicker">INSURANCE INTELLIGENCE</div>
      </div>
      <div class="masthead-note">MEMBER PROFILE / INDIA</div>
    </div>
    <div class="hero">
      <div>
        <p class="eyebrow">PREMIUM CATEGORY ESTIMATE</p>
        <h1>See the profile.<br><span>Understand the category.</span></h1>
        <p class="hero-copy">Explore a model-based insurance premium category estimate using a member profile. Enter the details below to see the estimate and its class probabilities.</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

form_column, result_column = st.columns([1, 1], gap="large")

with form_column:
    with st.container(border=True, key="member_card"):
        st.markdown('<div class="section-label">01 / Member details</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Build a profile</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-copy">Fields marked by the API are validated before prediction.</div>', unsafe_allow_html=True)

        with st.form("member_profile"):
            first_row, second_row = st.columns(2)
            with first_row:
                age = st.number_input("Age", min_value=1, max_value=119, value=30, step=1)
                height = st.number_input("Height (m)", min_value=0.5, max_value=2.49, value=1.7, step=0.01, format="%.2f")
                income_lpa = st.number_input("Annual income (LPA)", min_value=0.1, value=10.0, step=0.5)
            with second_row:
                city = st.text_input("City", value="Mumbai", max_chars=80, help="Use an Indian city name.")
                weight = st.number_input("Weight (kg)", min_value=1.0, max_value=119.9, value=65.0, step=0.5)
                occupation = st.selectbox(
                    "Occupation",
                    OCCUPATIONS,
                    format_func=lambda value: value.replace("_", " ").title(),
                )
            smoker = st.radio(
                "Smoker",
                options=[False, True],
                format_func=lambda value: "Yes" if value else "No",
                horizontal=True,
            )
            submitted = st.form_submit_button("Estimate category", type="primary", use_container_width=True)

if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None
if "submitted_profile" not in st.session_state:
    st.session_state.submitted_profile = None

if submitted:
    st.session_state.prediction_result = None
    st.session_state.submitted_profile = None
    if not city.strip():
        st.error("Enter a city to continue.")
    else:
        input_data = {
            "age": age,
            "height": height,
            "weight": weight,
            "income_lpa": income_lpa,
            "smoker": smoker,
            "city": city.strip(),
            "occupation": occupation,
        }
        try:
            response = requests.post(API_URL, json=input_data, timeout=10)
            result = response.json()
            if not response.ok:
                detail = result.get("detail", result) if isinstance(result, dict) else result
                st.error(f"Prediction request failed ({response.status_code}).")
                st.write(detail)
            elif isinstance(result, dict):
                prediction = result.get("response", result)
                if isinstance(prediction, dict) and prediction.get("predicted_category"):
                    st.session_state.prediction_result = prediction
                    st.session_state.submitted_profile = input_data
                else:
                    st.error("The API response did not include a predicted category.")
            else:
                st.error("The API returned an unexpected response.")
        except requests.exceptions.ConnectionError:
            st.error("Could not connect to the prediction API. Check that the backend is running.")
        except requests.exceptions.Timeout:
            st.error("The prediction API did not respond in time.")
        except requests.exceptions.RequestException as error:
            st.error(f"Could not complete the prediction request: {error}")
        except ValueError:
            st.error("The prediction API returned invalid JSON.")

with result_column:
    with st.container(border=True, height="stretch", key="result_card"):
        st.markdown('<div class="section-label">02 / Model output</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Your estimate</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-copy">The result appears here after a profile is submitted.</div>', unsafe_allow_html=True)

        prediction = st.session_state.prediction_result
        profile = st.session_state.submitted_profile
        if prediction:
            category = str(prediction["predicted_category"])
            tone_map = {"High": "tone-high", "Medium": "tone-medium", "Low": "tone-low"}
            tone_class = tone_map.get(category, "")
            confidence = float(prediction.get("confidence", 0.0))

            st.markdown(
                f"""
                <div class="result-banner {tone_class}">
                  <div class="result-kicker">Predicted premium category</div>
                  <div class="result-row">
                    <div class="result-category">{html.escape(category)}</div>
                    <div class="result-confidence">CONFIDENCE {confidence:.0%}</div>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if profile:
                bmi = round(profile["weight"] / (profile["height"] ** 2), 1)
                smoker_label = "Yes" if profile["smoker"] else "No"
                safe_city = html.escape(profile["city"].title())
                st.markdown(
                    f"""
                    <div class="profile-grid">
                      <div class="profile-cell">
                        <div class="profile-cell-label">BMI</div>
                        <div class="profile-cell-value">{bmi}</div>
                      </div>
                      <div class="profile-cell">
                        <div class="profile-cell-label">Age</div>
                        <div class="profile-cell-value">{profile["age"]} yrs</div>
                      </div>
                      <div class="profile-cell">
                        <div class="profile-cell-label">City</div>
                        <div class="profile-cell-value">{safe_city}</div>
                      </div>
                      <div class="profile-cell">
                        <div class="profile-cell-label">Smoker</div>
                        <div class="profile-cell-value">{smoker_label}</div>
                      </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            st.markdown("#### Probability by category")
            probabilities = prediction.get("class_probabilities", {})
            if probabilities:
                colors = {"High": "#dc2626", "Medium": "#d97706", "Low": "#16a34a"}
                categories = list(probabilities)
                values = [float(probabilities[cat]) for cat in categories]
                chart = go.Figure(
                    go.Bar(
                        x=values,
                        y=categories,
                        orientation="h",
                        marker_color=[colors.get(cat, "#0f766e") for cat in categories],
                        text=[f"{value:.0%}" for value in values],
                        textposition="outside",
                        textfont=dict(color="#11221e", size=12),
                        cliponaxis=False,
                        hovertemplate="%{y}: %{x:.1%}<extra></extra>",
                    )
                )
                chart.update_layout(
                    height=195,
                    margin=dict(l=4, r=48, t=8, b=8),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(family="DM Sans, sans-serif", color="#11221e", size=13),
                    xaxis=dict(range=[0, 1.12], tickformat=".0%", showgrid=True, gridcolor="#dce5df", zeroline=False),
                    yaxis=dict(autorange="reversed", showgrid=False, title=None),
                    showlegend=False,
                )
                st.plotly_chart(chart, width="stretch", config={"displayModeBar": False})
            st.caption("Probabilities describe the model's relative class estimates; they are not a guarantee of price or eligibility.")
        else:
            st.markdown(
                """
                <div class="empty-result">
                  <div class="empty-index">READY WHEN YOU ARE</div>
                  <div class="empty-title">A clearer first read.</div>
                  <div class="empty-copy">Submit a member profile to see the most likely category and how the model distributes its probabilities.</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

st.markdown(
    '<div class="fineprint">This tool provides an estimate from a machine-learning model for informational use only. It does not calculate a monetary premium or replace review by a qualified insurance professional.</div>',
    unsafe_allow_html=True,
)
