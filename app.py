import streamlit as st
import sys
import os

# Add the current directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import load_config
from core.enhancer import ResumeEnhancer
from ui.layout import create_header, create_footer, apply_custom_css

# Temporary debug - remove after testing
#from config.settings import load_config
config = load_config()
#print(f"API Key loaded: {config.openrouter_api_key[:10]}..." if config.openrouter_api_key else "No API key found")

def main():
    """Main application entry point"""
    # Page configuration
    st.set_page_config(
        page_title="AI Resume Enhancer",
        page_icon="📄",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Apply custom CSS
    apply_custom_css()
    
    # Load configuration
    config = load_config()
    
    # Initialize the resume enhancer
    enhancer = ResumeEnhancer(config)
    
    # Create header
    create_header()
    
    # Main content area
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📝 Original Resume Line")
        original_line = st.text_area(
            "Enter your resume line:",
            placeholder="e.g., Worked on various projects using Python and databases",
            height=120,
            key="original_line"
        )
        
        st.subheader("💼 Job Description")
        job_description = st.text_area(
            "Paste the job description:",
            placeholder="Paste the complete job description here...",
            height=200,
            key="job_description"
        )
        
        # Enhancement options
        st.subheader("⚙️ Enhancement Options")
        tone = st.selectbox(
            "Select tone:",
            ["Professional", "Technical", "Creative", "Leadership"],
            key="tone"
        )
        
        focus_areas = st.multiselect(
            "Focus areas:",
            ["Technical Skills", "Achievements", "Impact", "Leadership", "Innovation"],
            default=["Technical Skills", "Achievements"],
            key="focus_areas"
        )
        
        enhance_button = st.button("🚀 Enhance Resume Line", type="primary", use_container_width=True)
    
    with col2:
        st.subheader("✨ Enhanced Resume Line")
        
        if enhance_button:
            if not original_line.strip():
                st.error("Please enter a resume line to enhance.")
            elif not job_description.strip():
                st.error("Please provide a job description.")
            else:
                with st.spinner("🤖 AI is enhancing your resume line..."):
                    try:
                        enhanced_line = enhancer.enhance_resume_line(
                            original_line=original_line,
                            job_description=job_description,
                            tone=tone.lower(),
                            focus_areas=focus_areas
                        )
                        
                        if enhanced_line:
                            st.success("✅ Enhancement complete!")
                            
                            # Display enhanced line
                            st.text_area(
                                "Enhanced line:",
                                value=enhanced_line,
                                height=150,
                                key="enhanced_result"
                            )
                            
                            # Comparison section
                            st.subheader("📊 Before vs After")
                            
                            with st.expander("View Comparison", expanded=True):
                                st.markdown("**Original:**")
                                st.info(original_line)
                                
                                st.markdown("**Enhanced:**")
                                st.success(enhanced_line)
                            
                            # Copy button
                            st.code(enhanced_line, language=None)
                            st.caption("👆 Click to select and copy the enhanced text")
                            
                        else:
                            st.error("Failed to enhance the resume line. Please try again.")
                            
                    except Exception as e:
                        st.error(f"An error occurred: {str(e)}")
                        st.info("Please check your API configuration and try again.")
        
        else:
            st.info("👈 Enter your resume line and job description, then click 'Enhance' to get started!")
    
    # Tips section
    st.markdown("---")
    st.subheader("💡 Tips for Better Results")
    
    tips_col1, tips_col2, tips_col3 = st.columns(3)
    
    with tips_col1:
        st.markdown("""
        **📝 Writing Tips:**
        - Be specific about your role
        - Include quantifiable results
        - Use action verbs
        - Mention relevant technologies
        """)
    
    with tips_col2:
        st.markdown("""
        **🎯 Job Description:**
        - Include complete job posting
        - Focus on requirements section
        - Note key skills mentioned
        - Include company context
        """)
    
    with tips_col3:
        st.markdown("""
        **⚡ Enhancement Focus:**
        - Choose relevant focus areas
        - Match tone to industry
        - Highlight transferable skills
        - Emphasize impact and results
        """)
    
    # Create footer
    create_footer()

if __name__ == "__main__":
    main()