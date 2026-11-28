# Practice - Simple Python `.env` Example

A minimal Python example showing how to load environment variables from a `.env` file using `python-dotenv`.

## Setup

1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Create your local `.env` file from the template:
   ```powershell
   Copy-Item .env.example .env
   ```
4. Run the script:
   ```powershell
   python main.py
   ```
