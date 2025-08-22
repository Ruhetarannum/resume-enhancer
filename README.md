# 🚀 AI Resume Enhancer

An AI-powered application that enhances resume lines to better match job descriptions using GPT-3.5 via OpenRouter API.

## ✨ Features

- **AI-Powered Enhancement**: Uses GPT-3.5 to improve resume lines
- **Job Description Matching**: Tailors enhancements based on specific job requirements
- **Multiple Tone Options**: Professional, Technical, Creative, Leadership
- **Focus Areas**: Technical Skills, Achievements, Impact, Leadership, Innovation
- **Real-time Processing**: Instant AI-powered suggestions
- **Clean UI**: Modern Streamlit interface with custom styling
- **Secure Configuration**: Environment-based API key management

## 🛠️ Tech Stack

- **Frontend**: Streamlit - Interactive web UI
- **Backend**: OpenRouter API (GPT-3.5) - AI processing
- **Deployment**: Hugging Face Spaces - Free hosting
- **Infrastructure**: Modular Python + Secure Config Handling

## 🚀 Skills Demonstrated

- Generative AI integration
- Prompt engineering and tuning
- Modular programming architecture
- Frontend development with Streamlit
- API security and key management
- Cloud deployment on Hugging Face

## 📁 Project Structure

```
resume-enhancer/
├── app.py                 # Main Streamlit application
├── config/
│   └── settings.py        # Configuration management
├── core/
│   └── enhancer.py        # AI enhancement logic
├── ui/
│   └── layout.py          # UI components and styling
├── requirements.txt       # Python dependencies
└── README.md             # Project documentation
```

## ⚙️ Setup Instructions

### Prerequisites

- Python 3.8 or higher
- OpenRouter API key (get from https://openrouter.ai/keys)

### Local Development

1. **Clone/Create the project structure**
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   Create a `.env` file or set environment variable:
   ```bash
   export OPENROUTER_API_KEY="your_api_key_here"
   ```

4. **Run the application**:
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** to `http://localhost:8501`

### Deployment on Hugging Face Spaces

1. **Create a new Space** on Hugging Face
2. **Upload all files** to your Space repository
3. **Add secrets** in your Space settings:
   - Key: `OPENROUTER_API_KEY`
   - Value: Your OpenRouter API key
4. **Set Space type** to Streamlit
5. **Deploy** and your app will be live!

## 🔧 Configuration

### Environment Variables

- `OPENROUTER_API_KEY`: Your OpenRouter API key (required)
- `DEVELOPMENT_MODE`: Set to "true" for development mode (optional)
- `DEBUG_MODE`: Set to "true" for debug logging (optional)

### Streamlit Secrets (for deployment)

Create a `.streamlit/secrets.toml` file:
```toml
OPENROUTER_API_KEY = "your_api_key_here"
```

## 🎯 Usage

1. **Enter your resume line** in the left column
2. **Paste the job description** you're targeting
3. **Select enhancement options**:
   - Choose tone (Professional, Technical, Creative, Leadership)
   - Select focus areas (Technical Skills, Achievements, etc.)
4. **Click "Enhance Resume Line"**
5. **Review the enhanced version** and copy it to your resume

## 📊 API Usage

The app uses OpenRouter API which provides access to GPT-3.5:
- **Model**: `openai/gpt-3.5-turbo`
- **Max Tokens**: 300
- **Temperature**: 0.7
- **Timeout**: 30 seconds

## 🔐 Security Features

- Secure API key handling through environment variables
- No API keys stored in code or logs
- Request timeout protection
- Error handling for API failures
- Rate limiting awareness

## 💡 Best Practices

### For Better Results:
- Provide specific, detailed resume lines
- Include complete job descriptions
- Choose relevant focus areas
- Match tone to industry expectations

### Resume Line Tips:
- Start with action verbs
- Include quantifiable results
- Use industry keywords
- Be specific about technologies used

## 🚨 Troubleshooting

### Common Issues:

1. **"API key not configured" error**:
   - Ensure `OPENROUTER_API_KEY` is set in environment or secrets
   - Check that the key is valid and active

2. **"Request timeout" error**:
   - Check your internet connection
   - Try again after a few moments

3. **"Rate limit exceeded" error**:
   - Wait a few minutes before making another request
   - OpenRouter has usage limits per time period

4. **Poor enhancement quality**:
   - Provide more detailed job descriptions
   - Use specific resume lines instead of vague statements
   - Try different focus areas and tones

## 🔄 Development

### Adding New Features:

1. **New enhancement options**: Modify `core/enhancer.py`
2. **UI improvements**: Update `ui/layout.py`
3. **Configuration changes**: Edit `config/settings.py`
4. **Main app logic**: Modify `app.py`

### Code Structure:

- **Modular design**: Each component has a specific responsibility
- **Error handling**: Comprehensive error catching and user feedback
- **Type hints**: Improved code documentation and IDE support
- **Configuration management**: Centralized settings handling

## 📈 Future Enhancements

- [ ] Bulk resume line processing
- [ ] Resume format detection and parsing
- [ ] Industry-specific enhancement templates
- [ ] A/B testing for different enhancement approaches
- [ ] Export to various resume formats
- [ ] Integration with job board APIs

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For issues and questions:
- Check the troubleshooting section above
- Review OpenRouter API documentation
- Check Streamlit documentation for UI issues

## 🙏 Acknowledgments

- OpenRouter for providing GPT-3.5 API access
- Streamlit for the excellent web framework
- Hugging Face for free hosting platform