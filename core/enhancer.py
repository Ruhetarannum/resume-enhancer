import requests
import json
import time
from typing import List, Optional
import streamlit as st

class ResumeEnhancer:
    """Core class for AI-powered resume enhancement"""
    
    def __init__(self, config):
        self.config = config
        self.api_key = config.openrouter_api_key
        self.base_url = config.openrouter_base_url
        self.model_name = config.model_name
        self.max_tokens = config.max_tokens
        self.temperature = config.temperature
        self.timeout = config.timeout
    
    def _create_prompt(self, original_line: str, job_description: str, 
                      tone: str, focus_areas: List[str]) -> str:
        """Create an optimized prompt for resume enhancement"""
        
        focus_instructions = {
            "Technical Skills": "emphasize specific technologies, programming languages, and technical competencies",
            "Achievements": "highlight quantifiable results, metrics, and accomplishments",
            "Impact": "focus on business impact, value delivered, and outcomes achieved",
            "Leadership": "emphasize team leadership, mentorship, and cross-functional collaboration",
            "Innovation": "highlight creative problem-solving, process improvements, and innovative solutions"
        }
        
        focus_text = ", ".join([focus_instructions.get(area, area.lower()) for area in focus_areas])
        
        prompt = f"""
You are an expert resume writer and career coach. Your task is to enhance a resume line to better match a job description while maintaining truthfulness and professionalism.

ORIGINAL RESUME LINE:
"{original_line}"

JOB DESCRIPTION:
{job_description}

ENHANCEMENT REQUIREMENTS:
- Tone: {tone.capitalize()}
- Focus areas: {focus_text}
- Keep the enhanced line concise (1-2 sentences maximum)
- Use strong action verbs and industry-specific keywords from the job description
- Include quantifiable metrics where possible (even if estimated)
- Ensure the enhancement is truthful and doesn't exaggerate beyond reasonable interpretation
- Make it ATS-friendly with relevant keywords
- Match the language and terminology used in the job description

INSTRUCTIONS:
1. Analyze the job description to identify key skills, technologies, and requirements
2. Enhance the original resume line to better align with these requirements
3. Incorporate relevant keywords naturally
4. Improve the impact and professionalism of the statement
5. Ensure the enhancement feels authentic and believable

Provide ONLY the enhanced resume line without explanations or additional text.
"""
        return prompt
    
    def _make_api_request(self, prompt: str) -> Optional[str]:
        """Make API request to OpenRouter"""
        if not self.config.is_valid():
            st.error("⚠️ OpenRouter API key not configured. Please add your API key to continue.")
            st.info("Get your API key from: https://openrouter.ai/keys")
            return None
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://huggingface.co/spaces",
            "X-Title": "AI Resume Enhancer"
        }
        
        payload = {
            "model": self.model_name,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
        }
        
        try:
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=payload,
                timeout=self.timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                enhanced_line = result['choices'][0]['message']['content'].strip()
                
                # Clean up the response
                enhanced_line = enhanced_line.replace('"', '').replace("'", "'")
                enhanced_line = enhanced_line.strip('.')
                
                return enhanced_line
            
            elif response.status_code == 401:
                st.error("❌ Invalid API key. Please check your OpenRouter API key.")
                return None
            elif response.status_code == 429:
                st.error("⏱️ Rate limit exceeded. Please wait a moment and try again.")
                return None
            else:
                st.error(f"❌ API request failed with status code: {response.status_code}")
                return None
                
        except requests.exceptions.Timeout:
            st.error("⏱️ Request timed out. Please try again.")
            return None
        except requests.exceptions.ConnectionError:
            st.error("🔌 Connection error. Please check your internet connection.")
            return None
        except Exception as e:
            st.error(f"❌ Unexpected error: {str(e)}")
            return None
    
    def enhance_resume_line(self, original_line: str, job_description: str, 
                          tone: str = "professional", 
                          focus_areas: Optional[List[str]] = None) -> Optional[str]:
        """
        Enhance a single resume line based on job description
        
        Args:
            original_line: The original resume line to enhance
            job_description: The target job description
            tone: Desired tone (professional, technical, creative, leadership)
            focus_areas: List of areas to focus on during enhancement
            
        Returns:
            Enhanced resume line or None if enhancement fails
        """
        if focus_areas is None:
            focus_areas = ["Technical Skills", "Achievements"]
        
        # Input validation
        if not original_line or not original_line.strip():
            st.error("Original resume line cannot be empty.")
            return None
        
        if not job_description or not job_description.strip():
            st.error("Job description cannot be empty.")
            return None
        
        # Create the prompt
        prompt = self._create_prompt(original_line, job_description, tone, focus_areas)
        
        # Make API request
        enhanced_line = self._make_api_request(prompt)
        
        if enhanced_line:
            # Additional post-processing
            enhanced_line = self._post_process_enhancement(enhanced_line, original_line)
        
        return enhanced_line
    
    def _post_process_enhancement(self, enhanced_line: str, original_line: str) -> str:
        """Post-process the enhanced line for quality"""
        # Remove any unwanted prefixes or suffixes
        unwanted_prefixes = [
            "enhanced:", "enhanced line:", "here's the enhanced line:",
            "improved:", "improved line:", "here's the improved line:",
            "enhanced resume line:", "improved resume line:"
        ]
        
        enhanced_lower = enhanced_line.lower()
        for prefix in unwanted_prefixes:
            if enhanced_lower.startswith(prefix):
                enhanced_line = enhanced_line[len(prefix):].strip()
                break
        
        # Ensure the line doesn't start with lowercase unless it's intentional
        if enhanced_line and enhanced_line[0].islower():
            enhanced_line = enhanced_line[0].upper() + enhanced_line[1:]
        
        # Remove multiple consecutive spaces
        enhanced_line = ' '.join(enhanced_line.split())
        
        return enhanced_line
    
    def validate_enhancement(self, original: str, enhanced: str) -> bool:
        """Validate that the enhancement is reasonable"""
        if not enhanced or len(enhanced.strip()) < 10:
            return False
        
        # Check if enhanced line is too similar to original
        if enhanced.lower().strip() == original.lower().strip():
            return False
        
        # Check if enhanced line is reasonable in length
        if len(enhanced) > len(original) * 3:  # Too much expansion
            return False
        
        return True