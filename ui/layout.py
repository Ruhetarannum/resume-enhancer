import streamlit as st
from datetime import datetime

def apply_custom_css():
    """Apply custom CSS styling to the Streamlit app"""
    st.markdown("""
    <style>
    /* Main app styling */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Header styling */
    .header-container {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        padding: 2rem 1rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    
    .header-title {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .header-subtitle {
        font-size: 1.2rem;
        opacity: 0.9;
        font-weight: 300;
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: bold;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    /* Text area styling */
    .stTextArea > div > div > textarea {
        border-radius: 10px;
        border: 2px solid #e0e6ed;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    
    .stTextArea > div > div > textarea:focus {
        border-color: #667eea;
        box-shadow: 0 0 10px rgba(102, 126, 234, 0.3);
    }
    
    /* Success/Error message styling */
    .stSuccess {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        border-radius: 10px;
        padding: 1rem;
    }
    
    .stError {
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        border-radius: 10px;
        padding: 1rem;
    }
    
    .stInfo {
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        border-radius: 10px;
        padding: 1rem;
    }
    
    /* Footer styling */
    .footer-container {
        background: #2c3e50;
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        margin-top: 3rem;
    }
    
    /* Tips section styling */
    .tips-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    /* Spinner styling */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Expander styling */
    .streamlit-expander {
        border: 1px solid #e0e6ed;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .streamlit-expander > summary {
        background: #f8f9fa;
        border-radius: 10px 10px 0 0;
        padding: 1rem;
        font-weight: bold;
    }
    
    /* Code block styling */
    .stCode > div {
        border-radius: 10px;
        border: 2px solid #e0e6ed;
    }
    
    /* Selectbox styling */
    .stSelectbox > div > div {
        border-radius: 10px;
    }
    
    /* Multiselect styling */
    .stMultiSelect > div > div {
        border-radius: 10px;
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Custom animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(20px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .fade-in {
        animation: fadeIn 0.6s ease-out;
    }
    </style>
    """, unsafe_allow_html=True)

def create_header():
    """Create the application header"""
    st.markdown("""
    <div class="header-container fade-in">
        <div class="header-title">🚀 AI Resume Enhancer</div>
        <div class="header-subtitle">Transform your resume lines with AI-powered enhancement</div>
    </div>
    """, unsafe_allow_html=True)

def create_footer():
    """Create the application footer"""
    current_year = datetime.now().year
    
    st.markdown("""
    <div class="footer-container">
        <div style="margin-bottom: 1rem;">
            <strong>🤖 AI Resume Enhancer</strong> - Powered by GPT-3.5 via OpenRouter
        </div>
        <div style="font-size: 0.9rem; opacity: 0.8;">
            Built with ❤️ using Streamlit | © {year} | 
            <a href="https://openrouter.ai" target="_blank" style="color: #74b9ff;">OpenRouter API</a> | 
            <a href="https://huggingface.co/spaces" target="_blank" style="color: #74b9ff;">Hugging Face Spaces</a>
        </div>
        <div style="margin-top: 1rem; font-size: 0.8rem; opacity: 0.6;">
            💡 Tip: For best results, provide detailed job descriptions and specific resume lines
        </div>
    </div>
    """.format(year=current_year), unsafe_allow_html=True)

def create_sidebar():
    """Create sidebar with additional options (if needed)"""
    with st.sidebar:
        st.markdown("### ⚙️ Settings")
        
        st.markdown("### 📊 Statistics")
        if 'enhancement_count' not in st.session_state:
            st.session_state.enhancement_count = 0
        
        st.metric("Enhancements Made", st.session_state.enhancement_count)
        
        st.markdown("### ℹ️ About")
        st.markdown("""
        This app uses AI to enhance your resume lines by:
        - Analyzing job descriptions
        - Identifying key requirements
        - Optimizing language and keywords
        - Improving impact and clarity
        """)
        
        st.markdown("### 🔑 API Configuration")
        st.info("Configure your OpenRouter API key in the secrets or environment variables.")

def show_loading_animation():
    """Show a custom loading animation"""
    return st.spinner("🤖 AI is analyzing and enhancing your resume line...")

def create_comparison_view(original: str, enhanced: str):
    """Create a side-by-side comparison view"""
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**📝 Original**")
        st.info(original)
        
        # Analysis of original
        original_words = len(original.split())
        st.caption(f"Word count: {original_words}")
    
    with col2:
        st.markdown("**✨ Enhanced**")
        st.success(enhanced)
        
        # Analysis of enhanced
        enhanced_words = len(enhanced.split())
        st.caption(f"Word count: {enhanced_words}")
    
    # Improvement metrics
    improvement_ratio = enhanced_words / original_words if original_words > 0 else 1
    if improvement_ratio > 1.2:
        st.info("📈 Expansion: Added more detail and impact")
    elif improvement_ratio < 0.8:
        st.info("🎯 Concision: Made more focused and concise")
    else:
        st.info("🔄 Optimization: Improved language and keywords")

def create_tips_section():
    """Create a tips and best practices section"""
    st.markdown("### 💡 Enhancement Tips")
    
    with st.expander("📝 Writing Effective Resume Lines", expanded=False):
        st.markdown("""
        **Do:**
        - Start with strong action verbs (Led, Developed, Implemented, Optimized)
        - Include specific technologies and tools
        - Quantify results where possible (%, $, time saved)
        - Use industry-specific keywords
        
        **Don't:**
        - Use vague terms like "various" or "multiple"
        - Include personal pronouns (I, we, my)
        - Make unverifiable claims
        - Use passive voice
        """)
    
    with st.expander("🎯 Job Description Analysis", expanded=False):
        st.markdown("""
        **Key Elements to Look For:**
        - Required technical skills and tools
        - Preferred experience levels
        - Company culture and values
        - Specific responsibilities mentioned
        - Industry-specific terminology
        
        **How the AI Uses This:**
        - Matches your experience to requirements
        - Incorporates relevant keywords naturally
        - Adjusts tone to match company culture
        - Highlights transferable skills
        """)

def display_api_status(config):
    """Display API configuration status"""
    if config.is_valid():
        st.success("✅ API Configuration: Connected")
    else:
        st.error("❌ API Configuration: Missing API Key")
        st.info("""
        To use this app, you need to configure your OpenRouter API key:
        1. Get an API key from https://openrouter.ai/keys
        2. Add it to your environment variables as `OPENROUTER_API_KEY`
        3. Or add it to Streamlit secrets if deploying on Streamlit Cloud
        """)

def increment_usage_counter():
    """Increment the usage counter"""
    if 'enhancement_count' not in st.session_state:
        st.session_state.enhancement_count = 0
    st.session_state.enhancement_count += 1