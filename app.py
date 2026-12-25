
import streamlit as st
from translator import translate_to_linkedin

# Page configuration
st.set_page_config(
    page_title="LinkedIn Translator",
    page_icon="💼",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: #f7f9fc;
    }

    .title {
        text-align: center;
        color: #0A66C2;
        font-size: 38px;
        font-weight: bold;
    }

    .subtitle {
        text-align: center;
        color: #666666;
        font-size: 16px;
    }

    .stButton button {
        background-color: #0A66C2;
        color: white;
        border-radius: 8px;
        width: 100%;
        border: none;
        padding: 12px;
        font-weight: bold;
    }

    .stButton button:hover {
        background-color: #004182;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# Application heading
st.markdown(
    '<div class="title">💼 LinkedIn Translator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Transform your everyday words into confident, '
    'professional LinkedIn language.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

# User input
st.subheader("✍️ Enter your text")

user_input = st.text_area(
    "Write your thoughts here:",
    placeholder="Example: I learned Python today and built my first project.",
    height=180
)

# Translation button
if st.button("✨ Translate to LinkedIn Style"):

    if not user_input.strip():
        st.warning("Please enter some text first.")

    else:
        try:
            with st.spinner("Creating your professional version..."):

                result = translate_to_linkedin(user_input)

            st.success("Your LinkedIn-style text is ready!")

            st.subheader("🚀 Professional Version")

            st.code(result, language=None)

        except Exception as e:
            st.error("Something went wrong. Please try again.")
            st.caption(f"Error details: {e}")


# Footer
st.divider()

st.markdown(
    "<center>Built with Python, LangChain and Gemini AI</center>",
    unsafe_allow_html=True
)
