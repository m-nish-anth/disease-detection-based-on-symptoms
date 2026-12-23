# MediAI Symptom Checker

A Flask web application that matches user-described symptoms against a symptom dataset and uses a saved neural-network model to rank possible conditions. Optional condition details are generated with the Gemini API.

> **Medical disclaimer:** This project is for educational purposes only. Its predictions and generated information are not a diagnosis or a substitute for professional medical advice. Seek a qualified clinician for medical concerns or emergencies.

## Features

- Matches free-text symptoms to the project's symptom vocabulary using tokenization, lemmatization, and WordNet synonyms.
- Lets users confirm or remove matched symptoms before prediction.
- Returns the model's top condition predictions with scores.
- Optionally retrieves condition information from Gemini.

## Project layout

```text
app.py                         Flask application and prediction endpoints
Treatment.py                   Optional Gemini condition details
models_gemini.py               Gemini model-listing utility
model_brain.keras              Saved prediction model
data_files/processed_data/     Processed model datasets
data_files/scraped_data/       Symptom dictionary data
static/                        CSS and JavaScript
templates/                     Flask HTML templates
test_csv.py                    Dataset file check
requirements.txt               Python dependencies
.env.example                   Gemini environment variable name
```

## Requirements

- Python with versions supported by the packages in `requirements.txt`
- The bundled model and data files (included in this repository)
- A Gemini API key only if you want to use the optional condition-details feature

## Setup and run

Create and activate a virtual environment, then install the dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, activate the environment with:

```sh
source .venv/bin/activate
```

Set `GEMINI_API_KEY` in the environment to enable Gemini details. In PowerShell:

```powershell
$env:GEMINI_API_KEY = "your-gemini-api-key"
```

On macOS or Linux:

```sh
export GEMINI_API_KEY="your-gemini-api-key"
```

Start the application:

```sh
python app.py
```

Open <http://127.0.0.1:5000> in a browser. On its first run, the application may download the NLTK corpora it needs.

## API endpoints

- `POST /analyze_symptoms` accepts `{"symptoms": "headache, nausea"}` and returns matched symptoms.
- `POST /predict` accepts `{"final_symptoms": ["symptom name"]}` and returns ranked predictions.
- `POST /consult_doctor` accepts `{"disease": "condition name"}` and returns Gemini-generated details. `GEMINI_API_KEY` must be set for this feature.

## Checks

Run the dataset check from the project directory:

```sh
python test_csv.py
```

## Security and privacy

Never commit a real API key. Keep it in the `GEMINI_API_KEY` environment variable; `.env` files and common local secrets are ignored by Git. Symptom text is sent to this application's server, and a condition name is sent to Gemini only when the optional details endpoint is used. Do not submit personal or sensitive health information.

## License

No license is currently included. Please obtain the rights holder's permission and choose a license before redistributing this project.
