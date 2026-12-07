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
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=DM+Serif+Display&display=swap');

    :root {
        --ink: #1d302d;
        --muted: #64736e;
        --paper: #f3f6f1;
        --surface: #ffffff;
        --line: #dce5dc;
        --green: #245c4e;
        --lime: #d7ed75;
        --coral: #c85e47;
        --action: #285D4F;
    }
    .stApp {
        color: var(--ink);
        background:
            radial-gradient(ellipse at 86% 4%, rgba(215, 237, 117, .22), transparent 28rem),
            linear-gradient(180deg, #f8faf6 0%, var(--paper) 62%, #eef3ed 100%);
        font-family: 'DM Sans', 'Avenir Next', sans-serif;
    }
    [data-testid="stHeader"] { background: transparent; }
    .block-container { max-width: 1240px; padding-top: 1.2rem; padding-bottom: 3rem; }
    h1, h2, h3 { color: var(--ink); }
    h1 { font-family: 'DM Serif Display', Georgia, serif; font-size: 3rem; line-height: 1.05; font-weight: 400; }
    h2, h3 { font-family: 'DM Sans', 'Avenir Next', sans-serif; }
    p, label, .stCaption { color: var(--muted); }
    .masthead { display: flex; align-items: center; gap: .75rem; padding: .2rem 0 1.2rem; border-bottom: 1px solid var(--line); }
    .brand-mark { display: grid; place-items: center; width: 2.3rem; height: 2.3rem; border-radius: 7px; background: var(--green); color: white; font-family: 'DM Serif Display', Georgia, serif; font-size: 1.35rem; }
    .brand-name { color: var(--ink); font-size: .95rem; font-weight: 700; line-height: 1.1; }
    .brand-kicker { color: var(--muted); font-size: .64rem; letter-spacing: .12em; }
    .masthead-note { margin-left: auto; color: var(--muted); font-size: .72rem; letter-spacing: .08em; }
    .hero { display: flex; align-items: end; justify-content: space-between; gap: 2rem; padding: 2.6rem 0 1.8rem; }
    .eyebrow { color: var(--green); font-size: .7rem; font-weight: 700; letter-spacing: .16em; margin: 0 0 .65rem; }
    .hero h1 { margin: 0; }
    .hero h1 span { color: var(--green); }
    .hero-copy { max-width: 40rem; margin: .8rem 0 0; font-size: .96rem; line-height: 1.6; }
    [data-testid="stVerticalBlockBorderWrapper"] { border-color: var(--line); background: rgba(255,255,255,.88); border-radius: 8px; }
    .section-label { color: var(--green); font-size: .7rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin-bottom: .35rem; }
    .section-title { color: var(--ink); font-family: 'DM Serif Display', Georgia, serif; font-size: 1.6rem; line-height: 1.15; margin: 0; }
    .section-copy { color: var(--muted); font-size: .82rem; margin: .4rem 0 1.2rem; }
    [data-testid="stFormSubmitButton"] > button { border-radius: 5px; border: 0; min-height: 3rem; background-color: var(--action); color: #FFFFFF; font-size: .95rem; font-weight: 700; }
    [data-testid="stFormSubmitButton"] > button:hover { background-color: #1F493E; color: #FFFFFF; border: 0; }
    [data-testid="stFormSubmitButton"] > button:focus-visible { outline: 3px solid var(--green); outline-offset: 3px; }
    .result-kicker { color: var(--green); font-size: .69rem; font-weight: 700; letter-spacing: .14em; text-transform: uppercase; }
    .result-category { color: var(--ink); font-family: 'DM Serif Display', Georgia, serif; font-size: 2.6rem; line-height: 1.05; margin: .35rem 0 .7rem; }
    .result-confidence { display: inline-block; padding: .3rem .6rem; border-radius: 4px; background: #edf4d0; color: #35592f; font-size: .78rem; font-weight: 700; }
    .empty-result { min-height: 18rem; display: flex; flex-direction: column; justify-content: center; padding: 1.5rem; border: 1px dashed #c9d6ca; border-radius: 8px; background: rgba(255,255,255,.42); }
    .empty-index { color: var(--coral); font-size: .72rem; font-weight: 700; letter-spacing: .14em; }
    .empty-title { color: var(--ink); font-family: 'DM Serif Display', Georgia, serif; font-size: 1.7rem; margin: .55rem 0; }
    .empty-copy { max-width: 21rem; color: var(--muted); font-size: .84rem; line-height: 1.55; }
    .fineprint { border-top: 1px solid var(--line); margin-top: 2rem; padding-top: 1rem; color: var(--muted); font-size: .72rem; line-height: 1.6; }
    @media (max-width: 760px) {
        .block-container { padding: .8rem 1rem 2rem; }
        h1 { font-size: 2.35rem; }
        .hero { display: block; padding: 1.8rem 0 1.2rem; }
        .masthead-note { font-size: .6rem; }
        .result-category { font-size: 2.1rem; }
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
    with st.container(border=True):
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

if submitted:
    st.session_state.prediction_result = None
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
    with st.container(border=True, height="stretch"):
        st.markdown('<div class="section-label">02 / Model output</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-title">Your estimate</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-copy">The result appears here after a profile is submitted.</div>', unsafe_allow_html=True)

        prediction = st.session_state.prediction_result
        if prediction:
            st.markdown('<div class="result-kicker">Predicted premium category</div>', unsafe_allow_html=True)
            st.markdown(f'<div class="result-category">{prediction["predicted_category"]}</div>', unsafe_allow_html=True)
            confidence = float(prediction.get("confidence", 0.0))
            st.markdown(f'<span class="result-confidence">Model confidence · {confidence:.0%}</span>', unsafe_allow_html=True)
            st.markdown("#### Probability by category")
            probabilities = prediction.get("class_probabilities", {})
            if probabilities:
                colors = {"High": "#c85e47", "Medium": "#d2a63e", "Low": "#4e8d70"}
                categories = list(probabilities)
                values = [float(probabilities[category]) for category in categories]
                chart = go.Figure(
                    go.Bar(
                        x=values,
                        y=categories,
                        orientation="h",
                        marker_color=[colors.get(category, "#49796b") for category in categories],
                        text=[f"{value:.0%}" for value in values],
                        textposition="outside",
                        cliponaxis=False,
                        hovertemplate="%{y}: %{x:.1%}<extra></extra>",
                    )
                )
                chart.update_layout(
                    height=190,
                    margin=dict(l=4, r=30, t=8, b=8),
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(0,0,0,0)",
                    font=dict(family="DM Sans, sans-serif", color="#1d302d", size=12),
                    xaxis=dict(range=[0, 1.08], tickformat=".0%", showgrid=True, gridcolor="#e6ece5", zeroline=False),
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
