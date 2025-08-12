# LLM Ice Breaking App

A Python learning project focused on Large Language Model (LLM) development using LangChain framework. This application creates personalized ice breakers by analyzing LinkedIn profiles and generating summaries with interesting facts.

## Project Structure

```
llm-udemy/
├── ice_breaking_app/           # Main application
│   ├── app.py                 # Flask web application
│   ├── ice_breaker.py         # Main ice breaker logic
│   ├── agents/                # AI agents for data lookup
│   │   └── linkedin_lookup.py # LinkedIn profile URL finder
│   ├── templates/             # HTML templates for web interface
│   │   └── index.html         # Main web page template
│   └── third_parties/         # External service integrations
│       ├── __init__.py
│       └── linkedin.py        # LinkedIn profile scraping
├── setup_learning/            # Learning examples
│   └── main.py               # Basic LangChain example
├── env/                      # Python virtual environment
├── requirements.txt          # Project dependencies
└── CLAUDE.md                # Project documentation
```

## Features

- **Web Interface**: Flask-based web application for easy interaction
- **LinkedIn Profile Analysis**: Scrapes LinkedIn profiles using the Scrapin.io API
- **Intelligent Profile Lookup**: AI agent finds LinkedIn and social media profiles by name
- **AI-Powered Summaries**: Uses Azure OpenAI or Ollama models to generate detailed summaries
- **Structured Output**: Returns parsed summary with five interesting facts
- **Profile Photos**: Displays profile photos when available
- **Mock Mode**: Supports testing with sample data

## Prerequisites

- Python 3.13+
- Azure OpenAI or Ollama with Gemma 3 12B model installed
- Scrapin.io API key (for LinkedIn scraping)
- Tavily API key (for profile URL search)

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd llm-udemy
   ```

2. **Set up virtual environment**:
   ```bash
   python -m venv env
   source env/bin/activate  # On macOS/Linux
   # or
   env\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment setup**:
   Copy the sample environment file and configure your API keys:
   ```bash
   cp .env.sample .env
   ```
   
   Edit the `.env` file with your actual API keys:
   - `SCRAPIN_API_KEY`: Required for LinkedIn profile scraping
   - `OPENAI_API_KEY`: Optional, if using OpenAI models instead of Ollama
   - `ANTHROPIC_API_KEY`: Optional, if using Anthropic models
   - `LANGCHAIN_API_KEY`: Optional, for LangSmith tracing and monitoring
   - `AZURE_OPENAI_*`: Optional, if using Azure OpenAI services

5. **Install and run Ollama**:
   - Install Ollama from [ollama.ai](https://ollama.ai)
   - Pull the Gemma 3 model:
     ```bash
     ollama pull gemma3:12b
     ```

## Usage

### Web Application

Start the Flask web server:

```bash
cd ice_breaking_app
python app.py
```

Then open your browser to `http://localhost:5000` to access the web interface.

### Command Line Interface

Run the ice breaker directly from command line:

```bash
cd ice_breaking_app
python ice_breaker.py
```

The app will:
1. Use AI agent to find the person's LinkedIn profile by name
2. Scrape the LinkedIn profile data
3. Generate a detailed AI-powered summary
4. Extract five interesting facts about the person
5. Return profile photo URL if available

### Learning Examples

Explore basic LangChain concepts:

```bash
cd setup_learning
python main.py
```

### LinkedIn Scraper (Standalone)

Test the LinkedIn scraper with mock data:

```bash
cd ice_breaking_app/third_parties
python linkedin.py
```

## Key Dependencies

- **Flask** (3.1.1): Web framework for the user interface
- **LangChain** (0.3.27): Core framework for LLM applications
- **LangChain OpenAI** (0.3.29): Azure OpenAI integration
- **LangChain Ollama** (0.3.6): Ollama integration for local LLMs
- **Pydantic** (2.11.7): Data validation and structured output parsing
- **Requests** (2.32.4): HTTP library for API calls
- **Python-dotenv** (1.1.1): Environment variable management

## Configuration

The application uses environment variables for configuration. All available options are documented in `.env.sample`:

### Required
- `SCRAPIN_API_KEY`: API key for Scrapin.io LinkedIn scraping service
- `TAVILY_API_KEY`: API key for Tavily search service (profile URL lookup)

### Optional (choose based on your LLM provider)
- `OPENAI_API_KEY`: For using OpenAI models (GPT-4, GPT-3.5-turbo)
- `ANTHROPIC_API_KEY`: For using Anthropic models (Claude)
- `AZURE_OPENAI_*`: For using Azure OpenAI services
- `GOOGLE_API_KEY`: For using Google's models
- `COHERE_API_KEY`: For using Cohere models
- `HUGGINGFACE_API_TOKEN`: For using Hugging Face models

### Monitoring & Debugging
- `LANGCHAIN_API_KEY`: For LangSmith tracing and monitoring
- `LANGCHAIN_TRACING_V2`: Enable/disable LangSmith tracing (true/false)
- `LANGCHAIN_PROJECT`: LangSmith project name

## Example Output

The ice breaker generates structured output like:
```
Summary: [Detailed summary of the person's professional background and achievements]

Facts:
1. [First interesting fact about the person]
2. [Second interesting fact about the person]
3. [Third interesting fact about the person]
4. [Fourth interesting fact about the person]
5. [Fifth interesting fact about the person]
```

The web interface displays this information in a user-friendly format with the person's profile photo when available.

## Development

This is a learning project demonstrating:

- **Web Development**: Flask-based web applications with HTML templates
- **LangChain Framework**: Building LLM-powered applications
- **AI Agents**: ReAct agents for intelligent profile lookup
- **Structured Output**: Pydantic models for reliable data parsing
- **Prompt Engineering**: Creating effective prompts for AI models
- **External API Integration**: Working with multiple third-party services
- **Local LLM Usage**: Using Ollama for privacy-focused AI applications
- **Data Processing**: Parsing and filtering LinkedIn profile data

## API Services

- **Scrapin.io**: Used for LinkedIn profile scraping
- **Tavily**: Used for intelligent profile URL search
- **Azure OpenAI**: Cloud-based LLM inference
- **Ollama**: Local LLM inference with Gemma 3 model (alternative)

## License

This is a learning project. Please ensure you comply with LinkedIn's terms of service and Scrapin.io's usage policies when using this application.

## Contributing

This is a personal learning project, but feedback and suggestions are welcome through issues and pull requests.