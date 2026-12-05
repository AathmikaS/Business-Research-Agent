# Business Research Agent

Research a company and save a cited, one-page business brief as Markdown.

## Setup

1. Use Python 3.10 or newer.
2. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

3. Create a `.env` file in this folder and add your OpenAI API key:

   ```text
   OPENAI_API_KEY=your_api_key_here
   ```

The API project needs available credits and access to the Responses API web search tool.

## Run

With the included virtual environment on Windows:

```powershell
.\venv\Scripts\python.exe main.py "Microsoft"
```

Or activate your environment and run `python main.py "Microsoft"`. Replace the
company name with any business. The default output is
`business_research_report.md`; choose another path with `--output`:

```powershell
python main.py "Acme Bakery" --output reports/acme.md
```

The brief covers products and services, target customers, online presence, and
three growth ideas. It includes source citations and identifies details that
could not be verified.
