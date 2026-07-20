import pandas as pd
import PyPDF2

def read_uploaded_file(uploaded_file):

    """
    Extract text from uploaded files:
    TXT
    PDF
    CSV
    Excel
    """

    file_type = uploaded_file.name.split(".")[-1].lower()

    # TXT File
    if file_type == "txt":

        return uploaded_file.read().decode("utf-8")

    # PDF File
    elif file_type == "pdf":

        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        return text

    # CSV File
    elif file_type == "csv":
        dataframe = pd.read_csv(uploaded_file)
        return dataframe.to_string()

    # Excel File
    elif file_type in ["xlsx", "xls"]:
        dataframe = pd.read_excel(uploaded_file)
        return dataframe.to_string()
    else:
        raise Exception(
            "Unsupported file format. Upload TXT, PDF, CSV or Excel files."
        )