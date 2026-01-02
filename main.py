import streamlit as st
import requests
import time

# Set Streamlit theme to light and wide mode
st.set_page_config(
    page_title="Herbal Vision-Leaf Disease Detection",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Initialize session state for page navigation
if "show_welcome" not in st.session_state:
    st.session_state.show_welcome = True


# Enhanced modern CSS
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #e3f2fd 0%, #f7f9fa 100%);
    }
    .result-card {
        background: rgba(255,255,255,0.95);
        border-radius: 18px;
        box-shadow: 0 4px 24px rgba(44,62,80,0.10);
        padding: 2.5em 2em;
        margin-top: 1.5em;
        margin-bottom: 1.5em;
        transition: box-shadow 0.3s;
    }
    .result-card:hover {
        box-shadow: 0 8px 32px rgba(44,62,80,0.18);
    }
    .disease-title {
        color: #1b5e20;
        font-size: 2.2em;
        font-weight: 700;
        margin-bottom: 0.5em;
        letter-spacing: 1px;
        text-shadow: 0 2px 8px #e0e0e0;
    }
    .section-title {
        color: #1976d2;
        font-size: 1.25em;
        margin-top: 1.2em;
        margin-bottom: 0.5em;
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    .timestamp {
        color: #616161;
        font-size: 0.95em;
        margin-top: 1.2em;
        text-align: right;
    }
    .info-badge {
        display: inline-block;
        background: #e3f2fd;
        color: #1976d2;
        border-radius: 8px;
        padding: 0.3em 0.8em;
        font-size: 1em;
        margin-right: 0.5em;
        margin-bottom: 0.3em;
    }
    .symptom-list, .cause-list, .treatment-list {
        margin-left: 1em;
        margin-bottom: 0.5em;
    }
    </style>
""", unsafe_allow_html=True)


# Welcome page
if st.session_state.show_welcome:
    st.markdown("""
        <div style='text-align: center; margin-top: 2em; margin-bottom: 2em;'>
            <span style='font-size:4em;'>🌿</span>
            <h1 style='color: #1565c0; margin-bottom:0.5em; font-size: 3em;'>Welcome to Herbal Vision</h1>
            <p style='color: #616161; font-size:1.5em; margin-bottom: 2em;'>Your AI-powered plant health assistant</p>
            <p style='color: #424242; font-size:1.2em; margin-bottom: 2em;'>Identify leaf diseases, get expert recommendations, and chat with our AI assistant about plant care.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Get Started", use_container_width=True, type="primary"):
            st.session_state.show_welcome = False
            st.rerun()

    st.markdown("""
        <div style='text-align: center; margin-top: 3em;'>
            <h2 style='color: #1565c0; margin-bottom: 1em;'>Quick Features Overview</h2>
        </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
            <div style='text-align: center; padding: 1em; background: rgba(255,255,255,0.8); border-radius: 10px; margin: 0.5em;'>
                <span style='font-size: 2em;'>🔍</span>
                <h4>Disease Detection</h4>
                <p>Upload leaf images for instant AI-powered analysis</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div style='text-align: center; padding: 1em; background: rgba(255,255,255,0.8); border-radius: 10px; margin: 0.5em;'>
                <span style='font-size: 2em;'>💬</span>
                <h4>Plant Health Chatbot</h4>
                <p>Ask questions about symptoms, treatments, and care</p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div style='text-align: center; padding: 1em; background: rgba(255,255,255,0.8); border-radius: 10px; margin: 0.5em;'>
                <span style='font-size: 2em;'>ℹ️</span>
                <h4>Learn & Explore</h4>
                <p>Access detailed information and expert guidance</p>
            </div>
        """, unsafe_allow_html=True)

else:
    st.markdown("""
        <div style='text-align: center; margin-top: 1em;'>
            <span style='font-size:2.5em;'>🌿</span>
            <h1 style='color: #1565c0; margin-bottom:0;'>Leaf Disease Detection</h1>
            <p style='color: #616161; font-size:1.15em;'>Upload a leaf image to detect diseases and get expert recommendations.</p>
        </div>
    """, unsafe_allow_html=True)

    # Add tabs for different functionalities
    tab1, tab2, tab3 = st.tabs(["ℹ️ About", "💬 Plant Health Chatbot", "🔍 Disease Detection"])

    api_url = "http://localhost:8000"

    # Function to check server status
    def check_server_status():
        try:
            response = requests.get(f"{api_url}/", timeout=5)
            return response.status_code == 200
        except:
            return False

    # Check server status once and cache it
    if "server_status" not in st.session_state:
        st.session_state.server_status = check_server_status()

    with tab1:
        st.markdown("### ℹ️ About Herbal Vision")
        st.markdown("""
        **Herbal Vision** is an AI-powered plant health assistant designed to help farmers, gardeners, and plant enthusiasts identify and manage leaf diseases effectively.

        #### 🌟 Features

        **🔍 Disease Detection**
        - Upload leaf images for instant disease analysis
        - AI-powered identification using advanced vision models
        - Detailed reports with symptoms, causes, and treatments
        - Support for fungal, bacterial, viral, and pest-related diseases

        **💬 Plant Health Chatbot**
        - Ask questions about plant diseases and care
        - Get expert advice on symptoms and treatments
        - Learn about prevention and best practices
        - 24/7 availability for plant health queries

        #### 🛠️ Technology Stack

        - **Frontend**: Streamlit for interactive web interface
        - **Backend**: FastAPI for robust API services
        - **AI Engine**: Groq API with Llama models for intelligent analysis
        - **Image Processing**: Base64 encoding for secure image handling

        #### 📋 How to Use

        1. **Disease Detection**: Upload a clear photo of a plant leaf and click "Detect Disease"
        2. **Chatbot**: Ask questions about plant health in natural language
        3. **Results**: Review detailed analysis and follow treatment recommendations

        #### 📞 Support

        For questions or feedback, please contact our support team.

        ---
        *Built with ❤️ for healthier plants and sustainable agriculture*
        """)

    with tab2:
        st.markdown("### 💬 Plant Health Chatbot")
        if not st.session_state.server_status:
            st.warning("⚠️ **Backend Server Not Running**")
            st.markdown("""
            The chatbot requires the FastAPI backend server to be running. Please start the server using:

            ```bash
            uvicorn app:app --host 0.0.0.0 --port 8000 --reload
            ```

            Or run the provided startup script if available.
            """)
            st.markdown("**Note:** Make sure you have set up your `GROQ_API_KEY` in a `.env` file.")
        else:
            st.markdown("Ask me anything about leaf diseases, symptoms, treatments, or plant care!")

            # Initialize chat history
            if "chat_history" not in st.session_state:
                st.session_state.chat_history = []

            # Display chat history
            for message in st.session_state.chat_history:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])

            # Chat input
            if prompt := st.chat_input("Ask about plant diseases..."):
                # Add user message to history
                st.session_state.chat_history.append({"role": "user", "content": prompt})

                # Display user message
                with st.chat_message("user"):
                    st.markdown(prompt)

                # Get bot response
                with st.chat_message("assistant"):
                    with st.spinner("Thinking..."):
                        try:
                            response = requests.post(f"{api_url}/chat", json={"message": prompt})
                            if response.status_code == 200:
                                bot_response = response.json().get("response", "Sorry, I couldn't process your request.")
                            else:
                                bot_response = f"Error: {response.status_code} - {response.text}"
                        except Exception as e:
                            bot_response = f"Error connecting to chatbot: {str(e)}"

                    st.markdown(bot_response)

                # Add bot response to history
                st.session_state.chat_history.append({"role": "assistant", "content": bot_response})

    with tab3:
        if not st.session_state.server_status:
            st.warning("⚠️ **Backend Server Not Running**")
            st.markdown("""
            The disease detection feature requires the FastAPI backend server to be running. Please start the server using:

            ```bash
            uvicorn app:app --host 0.0.0.0 --port 8000 --reload
            ```

            Or run the provided startup script if available.
            """)
            st.markdown("**Note:** Make sure you have set up your `GROQ_API_KEY` in a `.env` file.")
        else:
            col1, col2 = st.columns([1, 2])
            with col1:
                uploaded_file = st.file_uploader(
                    "Upload Leaf Image", type=["jpg", "jpeg", "png"])
                if uploaded_file is not None:
                    st.image(uploaded_file, caption="Preview")

            with col2:
                if uploaded_file is not None:
                    if st.button("🔍 Detect Disease", use_container_width=True):
                        with st.spinner("Analyzing image and contacting API..."):
                            try:
                                files = {
                                    "file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                                response = requests.post(
                                    f"{api_url}/disease-detection-file", files=files)
                                if response.status_code == 200:
                                    result = response.json()

                                    # Check if it's an invalid image
                                    if result.get("disease_type") == "invalid_image":
                                        st.markdown("<div class='result-card'>",
                                                    unsafe_allow_html=True)
                                        st.markdown(
                                            "<div class='disease-title'>⚠️ Invalid Image</div>", unsafe_allow_html=True)
                                        st.markdown(
                                            "<div style='color: #ff5722; font-size: 1.1em; margin-bottom: 1em;'>Please upload a clear image of a plant leaf for accurate disease detection.</div>", unsafe_allow_html=True)

                                        # Show the symptoms (which contain the error message)
                                        if result.get("symptoms"):
                                            st.markdown(
                                                "<div class='section-title'>Issue</div>", unsafe_allow_html=True)
                                            st.markdown("<ul class='symptom-list'>",
                                                        unsafe_allow_html=True)
                                            for symptom in result.get("symptoms", []):
                                                st.markdown(
                                                    f"<li>{symptom}</li>", unsafe_allow_html=True)
                                            st.markdown("</ul>", unsafe_allow_html=True)

                                        # Show treatment recommendations
                                        if result.get("treatment"):
                                            st.markdown(
                                                "<div class='section-title'>What to do</div>", unsafe_allow_html=True)
                                            st.markdown("<ul class='treatment-list'>",
                                                        unsafe_allow_html=True)
                                            for treat in result.get("treatment", []):
                                                st.markdown(
                                                    f"<li>{treat}</li>", unsafe_allow_html=True)
                                            st.markdown("</ul>", unsafe_allow_html=True)

                                        st.markdown("</div>", unsafe_allow_html=True)

                                    elif result.get("disease_detected"):
                                        st.markdown("<div class='result-card'>",
                                                    unsafe_allow_html=True)
                                        st.markdown(
                                            f"<div class='disease-title'>🦠 {result.get('disease_name', 'N/A')}</div>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<span class='info-badge'>Type: {result.get('disease_type', 'N/A')}</span>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<span class='info-badge'>Severity: {result.get('severity', 'N/A')}</span>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<span class='info-badge'>Confidence: {result.get('confidence', 'N/A')}%</span>", unsafe_allow_html=True)
                                        st.markdown(
                                            "<div class='section-title'>Symptoms</div>", unsafe_allow_html=True)
                                        st.markdown("<ul class='symptom-list'>",
                                                    unsafe_allow_html=True)
                                        for symptom in result.get("symptoms", []):
                                            st.markdown(
                                                f"<li>{symptom}</li>", unsafe_allow_html=True)
                                        st.markdown("</ul>", unsafe_allow_html=True)
                                        st.markdown(
                                            "<div class='section-title'>Possible Causes</div>", unsafe_allow_html=True)
                                        st.markdown("<ul class='cause-list'>",
                                                    unsafe_allow_html=True)
                                        for cause in result.get("possible_causes", []):
                                            st.markdown(
                                                f"<li>{cause}</li>", unsafe_allow_html=True)
                                        st.markdown("</ul>", unsafe_allow_html=True)
                                        st.markdown(
                                            "<div class='section-title'>Treatment</div>", unsafe_allow_html=True)
                                        st.markdown("<ul class='treatment-list'>",
                                                    unsafe_allow_html=True)
                                        for treat in result.get("treatment", []):
                                            st.markdown(
                                                f"<li>{treat}</li>", unsafe_allow_html=True)
                                        st.markdown("</ul>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<div class='timestamp'>🕒 {result.get('analysis_timestamp', 'N/A')}</div>", unsafe_allow_html=True)
                                        st.markdown("</div>", unsafe_allow_html=True)
                                    else:
                                        # Healthy leaf case
                                        st.markdown("<div class='result-card'>",
                                                    unsafe_allow_html=True)
                                        st.markdown(
                                            "<div class='disease-title'>✅ Healthy Leaf</div>", unsafe_allow_html=True)
                                        st.markdown(
                                            "<div style='color: #4caf50; font-size: 1.1em; margin-bottom: 1em;'>No disease detected in this leaf. The plant appears to be healthy!</div>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<span class='info-badge'>Status: {result.get('disease_type', 'healthy')}</span>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<span class='info-badge'>Confidence: {result.get('confidence', 'N/A')}%</span>", unsafe_allow_html=True)
                                        st.markdown(
                                            f"<div class='timestamp'>🕒 {result.get('analysis_timestamp', 'N/A')}</div>", unsafe_allow_html=True)
                                        st.markdown("</div>", unsafe_allow_html=True)
                                else:
                                    st.error(f"API Error: {response.status_code}")
                                    st.write(response.text)
                            except Exception as e:
                                st.error(f"Error: {str(e)}")
