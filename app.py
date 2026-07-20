import streamlit as st

from translator import translate_text
from tts import text_to_speech
from file_reader import read_uploaded_file

MAX_TEXT_LENGTH = 5000
# -------------------------------
# Initialize Session State
# -------------------------------
if "translation" not in st.session_state:
    st.session_state.translation = ""
if "source_language" not in st.session_state:
    st.session_state.source_language = ""
if "target_language" not in st.session_state:
    st.session_state.target_language = ""
if "target_language_code" not in st.session_state:
    st.session_state.target_language_code = ""

def clear_all():
    st.session_state.input_text = ""
    st.session_state.translation = ""
    st.session_state.source_language = ""
    st.session_state.target_language = ""
    st.session_state.target_language_code = ""
    if "audio_file" in st.session_state:
        del st.session_state.audio_file

def clear_text():
    st.session_state.input_text = ""
# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Language Translator for CapstoneProject",
    page_icon="🌍"
)

st.title("🌍 Language Translator for CapstoneProject")
st.write(
"""
Translate text or documents using Google Gemini API.

Supported files:
- TXT
- PDF
- CSV
- Excel

You can also listen to the translated result.
"""
)

# -------------------------------
# Language Selection
# -------------------------------
languages = {
    "English": "en",
    "French": "fr",
    "German": "de",
    "Spanish": "es",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Arabic": "ar",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Korean": "ko"
}

# Input Language
source_language = st.selectbox("Select Input Language",list(languages.keys()),index=0)
# Target Language

target_language = st.selectbox("Select Target Language",list(languages.keys()),index=1)
source_language_code = languages[source_language]
target_language_code = languages[target_language]
#st.button("Clear Text", on_click=clear_text)
st.button("Clear", on_click=clear_all)
# # -------------------------------
# Input Section
# -------------------------------
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

text_input = st.text_area(
    "Enter text to translate",
    key="input_text"
)
uploaded_file = st.file_uploader(
    "OR upload a file",
    type=[
        "txt",
        "pdf",
        "csv",
        "xlsx"
    ]
)
source_text = ""

# -------------------------------
# Read File
# -------------------------------
if uploaded_file:
    try:
        source_text = read_uploaded_file(uploaded_file)
        st.success(
            "File loaded successfully."
        )
    except Exception as e:
        st.error(str(e))
elif text_input:
    source_text = text_input
# -------------------------------
# Translation
# -------------------------------
if st.button("Translate"):
    if not source_text.strip():
        st.warning("Please enter text or upload a file.")
    else:
        try:
            with st.spinner("Translating..." ):
                translated_text = translate_text(
                    source_text,
                    source_language,
                    target_language
                )
            st.session_state["translation"] = translated_text
            st.session_state["source_language"] = source_language
            st.session_state["target_language"] = target_language
            st.session_state["target_language_code"] = target_language_code
#            st.subheader("Translated Text" )
#            st.text_area( "Translated Text",st.session_state.translation, height=200,key="translated_text_output")

            # Save translation for audio
            st.session_state["translation"] = translated_text
            st.session_state.clear_after_translation = True
        except Exception as e:
        #    if "retry" in str(e).lower():
        #        st.warning("Translation service is busy. Please wait a few seconds and try again.")
        #    else:
                error_message = str(e)
                if "RESOURCE_EXHAUSTED" in error_message or "429" in error_message:
                    st.warning(
                        """
                        ⚠️ Gemini API quota exceeded.
                        Please wait for the quota reset or check your API usage limits.
                        """)
                elif "API key" in error_message:
                    st.error("Invalid Gemini API key. Please check your .env file." )
                else:
                    st.error(f"Translation error: {error_message}" )
# -------------------------------
if "translation" in st.session_state:
    st.subheader("Translated Text")
    st.text_area(
        "Result",
        st.session_state["translation"],
        height=200
    )

# -------------------------------
# Download Translated Text
# -------------------------------
if st.button("📄 Download Translated Text"):
    if st.session_state.translation.strip():
        text_filename = (
            f"translation_text_"
            f"{st.session_state.source_language}_to_"
            f"{st.session_state.target_language}.txt"
        ).replace(" ", "_")
        st.download_button(
            label="Click here to download",
            data=st.session_state.translation,
            file_name=text_filename,
            mime="text/plain",
            key="download_translation"
        )
    else:
        st.warning("No translated text available to download.")
# -------------------------------
# Text To Speech
# -------------------------------
if "translation" in st.session_state:
    if st.button("Generate Audio"):
        try:
            audio_file = text_to_speech(
                st.session_state["translation"],
                st.session_state["target_language_code"],
                st.session_state["source_language"],
                st.session_state["target_language"]
            )
            st.audio(audio_file,format="audio/mp3" )
            with open(audio_file,"rb") as file:
                st.download_button(
                    label="Download MP3",
                    data=file,
                    file_name=audio_file,
                    mime="audio/mp3"
                )

        except Exception as e:
            st.error(
                f"Audio generation error: {e}"
            )