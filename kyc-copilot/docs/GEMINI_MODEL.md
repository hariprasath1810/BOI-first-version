# Gemini Model Configuration

## Current Model: Gemini 2.5 Flash

### Model Details
- **Model ID**: `gemini-2.5-flash`
- **Provider**: Google AI
- **Integration**: Direct Google Generative AI SDK
- **Configuration File**: `backend/agents.py`

### Features
- ✅ Latest Gemini 2.5 Flash model
- ✅ Optimized for speed and quality
- ✅ Used for all AI operations:
  - Case summarization
  - Risk assessment
  - Customer letter generation

### Model Configuration Code
```python
# In backend/agents.py
genai.configure(api_key=api_key)
self.model = genai.GenerativeModel('gemini-2.5-flash')
```

### Changing the Model

To use a different Gemini model, edit `backend/agents.py` line 16:

**Available Models:**
- `gemini-2.5-flash` - Latest, fastest (current)
- `gemini-2.0-flash-exp` - Experimental 2.0
- `gemini-1.5-flash` - Stable 1.5
- `gemini-1.5-pro` - More capable, slower
- `gemini-2.0-pro-exp` - Experimental 2.0 Pro

**Example:**
```python
self.model = genai.GenerativeModel('gemini-1.5-pro')
```

The backend server will auto-reload when you save the file.

### API Key Requirements

Ensure your `.env` file has a valid Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

Get your API key from: https://makersuite.google.com/app/apikey

### Rate Limits

**Free Tier:**
- Gemini 1.5 Flash: Higher quota
- Gemini 2.5 Flash: May have lower quota
- Gemini 2.0 Flash Exp: Experimental, lower quota

**Paid Tier:**
- Higher rate limits for all models
- Better for production use

### Troubleshooting

**Rate Limit Error (429):**
- Wait for quota to reset
- Upgrade to paid tier
- Switch to Gemini 1.5 Flash temporarily

**Model Not Found Error:**
- Check model name spelling
- Ensure you're using a valid model ID
- Update `google-generativeai` package

**API Key Error:**
- Verify API key in `.env` file
- Check key is valid at Google AI Studio
- Ensure no extra spaces in key

---

**Last Updated**: 2025-11-27
**Current Model**: gemini-2.5-flash ✅
