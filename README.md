# 🌍 Language Translator using Google Gemini API and gTTS

## Overview

The **Language Translator** is a Streamlit-based web application that translates text and documents into multiple languages using the **Google Gemini API**. It also converts the translated text into speech using the **Google Text-to-Speech (gTTS)** library, allowing users to listen to and download the translated audio.

The application supports manual text entry as well as file uploads, making it suitable for translating documents in different formats.

---

## Features

* Translate text between multiple languages using the Google Gemini API.
* Select both **Input Language** and **Target Language**.
* Upload and translate files in the following formats:

  * TXT
  * PDF
  * CSV
  * Excel (.xlsx)
* Convert translated text into speech using gTTS.
* Play translated audio within the application.
* Download translated text as a `.txt` file.
* Download translated speech as an `.mp3` file.
* User-friendly interface built with Streamlit.
* Error handling for invalid inputs, unsupported file formats, and API-related issues.

---

## Technologies Used

* Python 3.x
* Streamlit
* Google Gemini API (`google-genai`)
* gTTS (Google Text-to-Speech)
* Pandas
* PyPDF2
* OpenPyXL
* Python Dotenv

---

## Project Structure

```text
CapstoneProjectILTPGPge_B1/
│
├── .venv/
├── app.py
├── translator.py
├── tts.py
├── file_reader.py
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd CapstoneProjectILTPGPge_B1
```

---

### 2. Create a Virtual Environment

**Windows**

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.venv\Scripts\Activate.ps1
```

---

### 3. Install Required Packages

```bash
    pip install -r requirements.txt
```

---

## Configure Gemini API

Create a file named `.env` in the project root.

Add your Gemini API key:

```text
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Replace `YOUR_GEMINI_API_KEY` with your actual API key.

---

## Running the Application

Run the following command from the project directory:

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

## How to Use

1. Launch the application.
2. Select the **Input Language**.
3. Select the **Target Language**.
4. Enter text or upload a supported file.
5. Click **Translate**.
6. View the translated text.
7. Click **Generate Audio** to create speech from the translated text.
8. Listen to the generated audio.
9. Download:

   * Translated text (`.txt`)
   * Translated audio (`.mp3`)
10. Click **Clear** to reset the application for a new translation.

---

## Supported File Types

| File Type     | Supported |
| ------------- | --------- |
| TXT           | Yes       |
| PDF           | Yes       |
| CSV           | Yes       |
| Excel (.xlsx) | Yes       |

---

## Supported Languages

The application currently supports:

* English
* French
* German
* Spanish
* Hindi
* Tamil
* Telugu
* Japanese
* Chinese
* Arabic
* Italian
* Portuguese
* Russian
* Korean

Additional languages can be added by updating the language dictionary in `app.py`.

---

## Output Files

### Translated Text

Example:

```text
translation_text_English_to_French.txt
```

### Translated Audio

Example:

```text
translation_audio_English_to_French.mp3
```

---

## Error Handling

The application provides user-friendly messages for:

* Empty input
* Unsupported file formats
* Invalid Gemini API key
* API quota exceeded
* Network or connection issues
* Translation failures
* Audio generation failures

---

## Testing

The application has been tested for:

* English to French
* English to Hindi
* English to Tamil
* English to Telugu
* TXT file upload
* PDF file upload
* CSV file upload
* Excel file upload
* Audio generation
* MP3 download
* Text download
* Invalid input handling

---

## Deployment

The application can be deployed using:

* Streamlit Community Cloud
* Heroku

For deployment with Streamlit Community Cloud:

* Add all project files to a GitHub repository.
* Ensure `requirements.txt` is included.
* Store the Gemini API key securely using environment variables or Streamlit Secrets.
* Deploy the application following the hosting platform's instructions.
* share.streamlit.io - create userid with github.com
* Create app and select repo "https://github.com/tgreddy1/CapstoneProjectILTPGPge_B10_GT"
* From app.py, comment out the code `API_KEY = os.getenv("GEMINI_API_KEY")` & uncomment the code `API_KEY = st.secrets["GEMINI_API_KEY"]`
* select app.py and deploy

* currently this code is designed for local machine.
---

## Future Enhancements

* Automatic source language detection
* Translation history
* Multiple file translation
* Download translated documents as PDF
* Speech-to-text input
* Translation analytics and usage statistics

---

## Author

**Capstone Project – Language Translator**

Developed using Python, Streamlit, Google Gemini API, and gTTS with the help of ChatGPT, CoPilot.
