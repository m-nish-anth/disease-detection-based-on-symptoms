import os

import google.generativeai as genai


def main():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit("Set GEMINI_API_KEY before listing Gemini models.")

    genai.configure(api_key=api_key)
    print("Fetching available models...")
    for model in genai.list_models():
        if "generateContent" in model.supported_generation_methods:
            print(f"- {model.name}")


if __name__ == "__main__":
    main()