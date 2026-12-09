
import os
import streamlit as st
from dotenv import load_dotenv
from sarvamai import SarvamAI

# -----------------------------
# Configuration
# -----------------------------

load_dotenv()

st.set_page_config(
    page_title="తెలుగు కవితా ప్రపంచం",
    page_icon="🪷",
    layout="centered"
)

API_KEY = os.getenv("SARVAM_API_KEY")
MODEL = "sarvam-105b"

# -----------------------------
# Sarvam client
# -----------------------------

@st.cache_resource
def get_client():
    return SarvamAI(api_subscription_key=API_KEY)


def ask_sarvam(messages, temperature=0.8):
    client = get_client()

    response = client.chat.completions_v2(
        model=MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=10000
    )

    print(response.json())

    content = response.choices[0].message.content

    if not content:
        raise RuntimeError("Sarvam returned an empty response.")

    return content.strip()


# -----------------------------
# Poetry generation
# -----------------------------

SYSTEM_PROMPT = """
You are an accomplished Telugu poet.

Write original and beautiful Telugu poetry.

Rules:
- Write in natural Telugu script.
- Use idiomatic Telugu vocabulary.
- Create meaningful imagery and metaphors.
- Give the poem emotional depth.
- Avoid repetitive and generic expressions.
- Follow the requested poetic form.
- Do not mix English into the poem unless requested.
- Do not falsely claim classical poetic meter.
- Return a suitable Telugu title and the poem.
"""


def generate_poem(theme, mood, style, form, length):
    prompt = f"""
Write an original Telugu poem.

Theme: {theme}
Mood: {mood}
Writing style: {style}
Poetic form: {form}
Length: {length}

Write an emotionally engaging poem in Telugu script.
Return only the title and poem.
"""

    return ask_sarvam([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt}
    ])


def refine_poem(poem, instruction):
    prompt = f"""
Improve the following Telugu poem according to the user's instruction.

Original poem:
{poem}

User's instruction:
{instruction}

Preserve the central meaning and write naturally in Telugu.
Return only the improved title and poem.
"""

    return ask_sarvam([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt}
    ])


# -----------------------------
# UI
# -----------------------------

st.title("🪷 తెలుగు కవితా ప్రపంచం")
st.subheader("మీ భావాలకు అక్షర రూపం")

st.markdown(
    "మీ మనసులోని ఆలోచనను చెప్పండి. "
    "దాన్ని అందమైన తెలుగు కవితగా మారుస్తాను."
)

if not API_KEY:
    st.error("SARVAM_API_KEY is missing. Add it to your .env file.")
    st.stop()

# Input section

st.markdown("### ✍️ మీ కవితకు కావలసిన వివరాలు")

theme = st.text_area(
    "కవితా అంశం",
    placeholder="ఉదా: అమ్మ ప్రేమ, నా పల్లెటూరు, వర్షం, స్నేహం...",
    height=110
)

col1, col2 = st.columns(2)

with col1:
    mood = st.selectbox(
        "భావం",
        [
            "ప్రేమ",
            "విషాదం",
            "ఆనందం",
            "విరహం",
            "నోస్టాల్జియా",
            "ప్రేరణ",
            "ప్రకృతి ప్రేమ",
            "తాత్వికత"
        ]
    )

    form = st.selectbox(
        "కవితా రూపం",
        [
            "వచన కవిత",
            "పాట",
            "పద్యము",
            "చిన్న కవిత",
            "శతకం-inspired శైలి"
        ]
    )

with col2:
    style = st.selectbox(
        "రచనా శైలి",
        [
            "సరళమైన తెలుగు",
            "సాహిత్యపరమైన తెలుగు",
            "భావోద్వేగభరితమైన శైలి",
            "ఆధునిక కవిత్వం",
            "సాంప్రదాయ శైలి"
        ]
    )

    length = st.selectbox(
        "కవిత నిడివి",
        ["చిన్నది", "మధ్యస్థం", "పెద్దది"]
    )

# Generate button

if st.button("✨ కవిత రాయండి", type="primary", use_container_width=True):

    if not theme.strip():
        st.warning("ముందుగా కవితా అంశాన్ని ఇవ్వండి.")
    else:
        try:
            with st.spinner("మీ కవితను రచిస్తున్నాను..."):
                poem = generate_poem(
                    theme, mood, style, form, length
                )

            st.session_state["poem"] = poem
            st.session_state["theme"] = theme
            st.success("మీ కవిత సిద్ధమైంది!")

        except Exception as e:
            st.error(f"కవిత రూపొందించడంలో సమస్య: {e}")


# Display generated poem

if st.session_state.get("poem"):

    st.divider()
    st.markdown("## 🌸 మీ కవిత")

    st.markdown(st.session_state["poem"])

    st.download_button(
        "⬇️ కవితను డౌన్‌లోడ్ చేయండి",
        data=st.session_state["poem"],
        file_name="naa_kavitha.txt",
        mime="text/plain",
        use_container_width=True
    )

    # Refinement section

    st.divider()
    st.markdown("### ✨ కవితను మరింత అందంగా మార్చండి")

    instruction = st.text_input(
        "ఏ మార్పు కావాలి?",
        placeholder="ఉదా: ఇంకా భావోద్వేగంగా రాయండి..."
    )

    if st.button("కవితను మెరుగుపరచండి"):

        if instruction.strip():
            try:
                with st.spinner("కవితను మెరుగుపరుస్తున్నాను..."):
                    improved = refine_poem(
                        st.session_state["poem"],
                        instruction
                    )

                st.session_state["poem"] = improved

                st.success("కవిత మెరుగుపరచబడింది!")
                st.rerun()

            except Exception as e:
                st.error(f"సమస్య: {e}")


st.divider()
st.caption("Powered by Sarvam AI ❤️ | తెలుగు భాషకు అంకితం")
