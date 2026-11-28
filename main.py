import os
from dotenv import load_dotenv


def main() -> None:
    """Load configuration from .env and print startup details."""
    load_dotenv()

    app_name = os.getenv("APP_NAME", "SampleApp")
    app_env = os.getenv("APP_ENV", "development")
    port = int(os.getenv("PORT") or "8080")
    api_key = os.getenv("API_KEY")

    print(f"Starting {app_name} in {app_env} mode on port {port}")

    if api_key:
        masked_key = f"{api_key[:4]}...{api_key[-4:]}" if len(api_key) > 8 else "****"
        print(f"API key loaded: {masked_key}")
    else:
        print("Warning: API_KEY is not set.")


if __name__ == "__main__":
    main()
