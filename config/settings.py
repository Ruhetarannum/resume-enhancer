import os
import streamlit as st
from typing import Dict, Any

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # dotenv not installed, skip loading .env file
    pass

class Config:
    """Configuration class for the resume enhancer application"""
    
    def __init__(self):
        self.openrouter_api_key = self._get_api_key()
        self.openrouter_base_url = "https://openrouter.ai/api/v1"
        self.model_name = "openai/gpt-3.5-turbo"
        self.max_tokens = 300
        self.temperature = 0.7
        self.timeout = 30
    
    def _get_api_key(self) -> str:
        """Retrieve API key from environment variables or Streamlit secrets"""
        # Try to get from environment variables first
        api_key = os.getenv("OPENROUTER_API_KEY")
        
        # If not found in environment, try Streamlit secrets
        if not api_key:
            try:
                api_key = st.secrets.get("OPENROUTER_API_KEY", "")
            except Exception:
                api_key = ""
        
        return api_key
    
    def is_valid(self) -> bool:
        """Check if the configuration is valid"""
        return bool(self.openrouter_api_key and self.openrouter_api_key.strip())
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert configuration to dictionary"""
        return {
            "api_key": self.openrouter_api_key,
            "base_url": self.openrouter_base_url,
            "model_name": self.model_name,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "timeout": self.timeout
        }

def load_config() -> Config:
    """Load and return application configuration"""
    return Config()

# Environment-specific settings
DEVELOPMENT_MODE = os.getenv("DEVELOPMENT_MODE", "false").lower() == "true"
DEBUG_MODE = os.getenv("DEBUG_MODE", "false").lower() == "true"

# Application metadata
APP_VERSION = "1.0.0"
APP_NAME = "AI Resume Enhancer"
APP_DESCRIPTION = "Enhance your resume lines with AI-powered suggestions"