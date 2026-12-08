
import streamlit as st

from extractors import extract_document


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="RAG Document Extractor",
    page_icon="📚",
    layout="wide"
)


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .main-title {
        text-align: center;
        color: #4A90E2;
        font-size: 36px;
        font-weight: bold;
    }

    .sub-title {
        text-align: center;
        color: #888888;
        font-size: 16px;
    }

    div.stButton > button[kind="primary"] {
        background-color: #2563EB;
        color: white;
        font-size: 18px;
        font-weight: bold;
        border-radius: 10px;
        height: 50px;
        border: none;
    }

    div.stButton > button[kind="primary"]:hover {
        background-color: #1D4ED8;
        color: white;
        border: 1px solid #60A5FA;
    }

    .output-heading {
        color: #16A34A;
        font-size: 22px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# APPLICATION HEADER
# ==========================================

st.markdown(
    '<div class="main-title">📚 RAG Document Extraction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Upload documents and extract their text easily</div>',
    unsafe_allow_html=True
)

st.divider()


# ==========================================
# FILE UPLOADER
# ==========================================

st.subheader("📁 Upload Your Documents")

uploaded_files = st.file_uploader(
    "Choose PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)


# ==========================================
# EXTRACT BUTTON
# ==========================================

if uploaded_files:

    st.info(f"📄 {len(uploaded_files)} document(s) selected.")

    extract_button = st.button(
        "🚀 Extract Text",
        type="primary",
        use_container_width=True
    )

    # ======================================
    # PROCESS DOCUMENTS
    # ======================================

    if extract_button:

        st.subheader("📊 Extraction Results")

        for index, uploaded_file in enumerate(uploaded_files):

            st.divider()

            st.markdown(f"### 📄 {uploaded_file.name}")

            try:

                # Read uploaded file
                file_bytes = uploaded_file.getvalue()

                # Extract document
                with st.spinner(
                    f"Extracting text from {uploaded_file.name}..."
                ):

                    result = extract_document(
                        uploaded_file.name,
                        file_bytes
                    )

                extracted_text = result["text"]

                # ==================================
                # DOCUMENT STATISTICS
                # ==================================

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "File Type",
                        result["file_type"]
                    )

                with col2:
                    st.metric(
                        "Total Words",
                        len(extracted_text.split())
                    )

                with col3:

                    if result["file_type"] == "PDF":

                        st.metric(
                            "Total Pages",
                            len(result["pages"])
                        )

                    else:

                        st.metric(
                            "Total Characters",
                            len(extracted_text)
                        )

                # ==================================
                # EMPTY DOCUMENT CHECK
                # ==================================

                if not extracted_text.strip():

                    st.warning(
                        "No readable text found in this document."
                    )

                    continue

                st.success("✅ Text extraction completed successfully!")

                # ==================================
                # HIGHLIGHTED OUTPUT
                # ==================================

                st.markdown(
                    '<div class="output-heading">✨ Extracted Text Output</div>',
                    unsafe_allow_html=True
                )

                with st.container(border=True):

                    st.code(
                        extracted_text,
                        language=None,
                        wrap_lines=True
                    )

                # ==================================
                # PDF PAGE-WISE OUTPUT
                # ==================================

                if result["file_type"] == "PDF":

                    st.subheader("📖 Page-wise Extraction")

                    for page in result["pages"]:

                        with st.expander(
                            f"📄 Page {page['page_number']}"
                        ):

                            if page["text"].strip():

                                st.code(
                                    page["text"],
                                    language=None,
                                    wrap_lines=True
                                )

                            else:

                                st.warning(
                                    "No readable text on this page."
                                )

                # ==================================
                # DOWNLOAD BUTTON
                # ==================================

                st.download_button(
                    label="⬇️ Download Extracted Text",
                    data=extracted_text,
                    file_name=(
                        uploaded_file.name.rsplit(".", 1)[0]
                        + "_extracted.txt"
                    ),
                    mime="text/plain",
                    key=f"download_{index}"
                )

            except Exception as error:

                st.error(
                    f"❌ Error processing {uploaded_file.name}: {error}"
                )

else:

    st.info(
        "👆 Upload a PDF or TXT document to get started."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "RAG Document Processing | Python + PyMuPDF + Streamlit"
)
