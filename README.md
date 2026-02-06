# Gemini Key Verification

A Python project that compares Google's Gemini AI models (Flash vs Pro) by sending the same prompt to both and analyzing their responses.

## Project Structure

- `compare_model.py` - Main script that compares Gemini 2.5 Flash and Gemini 2.5 Pro models
- `test_key.py` - Utility script to test the API connection
- `.env` - Environment variables file (contains your API key - not committed to git)
- `requirements.txt` - Python package dependencies
- `.gitignore` - Files excluded from git repository

## Prerequisites

- Python 3.8 or higher
- A Google Gemini API key

## Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd gemini-key-verification
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Get Your API Key
1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Click "Create API key"
3. Copy your API key

### 4. Configure the .env File
Create a `.env` file in the project root (or update the existing one) with your API key:

```
MY_API_KEY=your_api_key_here
```

**⚠️ Important:** The `.env` file is listed in `.gitignore` and will NOT be committed to git. This ensures your API key stays private.

## Usage

### Run the Model Comparison
```bash
python compare_model.py
```

This will send a test prompt to both Gemini 2.5 Flash and Gemini 2.5 Pro models and display their responses side-by-side with response times.

### Test Your API Connection
```bash
python test_key.py
```

This script verifies that your API key is correctly configured and the connection to Google's API is working.

## Environment Variables

The project uses the following environment variable:

- `MY_API_KEY` - Your Google Gemini API key (loaded from `.env`)

## Security Notes

- Never commit your `.env` file to git
- Never share your API key publicly
- If your key is accidentally exposed, regenerate it in [Google AI Studio](https://aistudio.google.com/app/apikey)

## Troubleshooting

### "API Key not found" Error
Make sure your `.env` file exists and contains the `MY_API_KEY` variable with your actual API key.

### "Quota Exceeded" Error
Some free tier models have usage limits. If you encounter quota errors:
1. Check your usage in [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Try switching to a different model like `gemini-2.0-flash-lite`
3. Wait for your quota to reset

## License

MIT
