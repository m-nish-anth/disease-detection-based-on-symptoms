<div align="center">

# MediAI Symptom Checker

### Explore possible conditions from symptoms with NLP and a neural network.

An educational Flask application that matches symptom descriptions, lets you review the matches, and ranks possible conditions with a bundled model.

[Get started](#-get-started) · [How it works](#-how-it-works) · [API](#-api) · [Safety](#-important-safety-notice)

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-web%20app-000000?logo=flask&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-model-FF6F00?logo=tensorflow&logoColor=white)
![Status](https://img.shields.io/badge/status-educational-informational)

</div>

---

## ✨ What it does

- **Understands symptom descriptions:** tokenizes and lemmatizes text, then expands matches with WordNet synonyms.
- **Keeps you in the loop:** review detected symptoms and remove incorrect matches before requesting predictions.
- **Ranks possible conditions:** uses the included Keras model to return its top predictions and scores.
- **Offers optional AI-generated details:** uses Gemini for additional condition information when `GEMINI_API_KEY` is configured.

## 🔎 How it works

```text
Describe symptoms  →  Review matched symptoms  →  See ranked predictions  →  Optionally request details
```

The Flask app loads the processed symptom dataset and saved model, matches the submitted text to the dataset's symptom vocabulary, and passes the confirmed symptoms to the model.

## 🚀 Get started

### Requirements

- Python and pip
- The project datasets and saved model included in this repository
- A Gemini API key only for the optional condition-details feature

### 1. Set up the environment

From the project directory, create and activate a virtual environment.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```sh
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```sh
python -m pip install -r requirements.txt
```

### 3. (Optional) Configure Gemini

The symptom matching and prediction flow does not require a Gemini key. To enable Gemini-generated condition details, set `GEMINI_API_KEY` in your shell.

**Windows PowerShell**

```powershell
$env:GEMINI_API_KEY = "your-api-key"
```

**macOS / Linux**

```sh
export GEMINI_API_KEY="your-api-key"
```

Use your own key, keep it out of source control, and never paste it into an issue or chat. `.env` files are ignored by Git; `.env.example` documents the variable name.

### 4. Start the app

```sh
python app.py
```

Visit **http://127.0.0.1:5000**. On first startup, the app may download the NLTK corpora it needs.

## 🧭 API

All endpoints accept and return JSON.

| Method | Endpoint | Request body | Purpose |
| --- | --- | --- | --- |
| `POST` | `/analyze_symptoms` | `{"symptoms": "headache, nausea"}` | Return symptom matches for review. |
| `POST` | `/predict` | `{"final_symptoms": ["symptom name"]}` | Return ranked condition predictions. |
| `POST` | `/consult_doctor` | `{"disease": "condition name"}` | Return Gemini-generated details; requires `GEMINI_API_KEY`. |

Example:

```sh
curl -X POST http://127.0.0.1:5000/analyze_symptoms \
  -H "Content-Type: application/json" \
  -d "{\"symptoms\":\"headache, nausea\"}"
```

## 🧪 Run the checks

Check that both bundled datasets are present and readable:

```sh
python test_csv.py
```

The GitHub Actions workflow also compiles the Python files and runs this dataset check on pushes and pull requests to `main`.

## 🗂️ Project structure

```text
.
├── app.py                         # Flask app, symptom matching, and predictions
├── Treatment.py                   # Optional Gemini condition details
├── models_gemini.py               # Gemini model-listing utility
├── model_brain.keras              # Saved prediction model
├── data_files/
│   ├── processed_data/            # Processed symptom datasets
│   └── scraped_data/              # Symptom dictionary
├── static/                        # Front-end CSS and JavaScript
├── templates/                     # Flask HTML template
├── test_csv.py                    # Dataset validation
├── requirements.txt               # Python dependencies
└── .env.example                   # Example environment variable
```

## ⚠️ Important safety notice

This project is for **educational purposes only**. Its predictions and AI-generated text are not a medical diagnosis, treatment recommendation, or substitute for a qualified healthcare professional. Do not use it to make medical decisions. If you have health concerns or an emergency, contact a qualified clinician or local emergency services.

Avoid entering personal or sensitive health information. Symptom text is sent to the app server; a condition name is sent to Gemini only when the optional details endpoint is used.

## 📄 License

No license is currently included. Please obtain the rights holder's permission and choose a license before redistributing this project.
