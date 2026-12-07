# AI Career Companion — Ready to Run

## Start
1. Extract this ZIP to a normal folder.
2. Double-click `RUN_PROJECT.bat`.
3. On first run, it creates a private `.venv`, installs dependencies and launches Streamlit.
4. Open the local URL shown in the terminal (normally http://localhost:8501).

No editing of `app.py`, API key, or manual database setup is required.

## Modules
- Resume Analyzer (PDF/TXT extraction, section checklist and heuristic feedback)
- Skill Gap Analyzer (role-based keyword comparison)
- Learning Roadmap (phased skills and portfolio project ideas)
- Mock Interview (question practice and answer-structure feedback)
- Cover Letter Generator (editable draft and TXT download)
- Career Assistant (offline curated guidance)
- Activity History (local SQLite log)

## Requirements
Windows 10/11, Python 3.10+ available as `python`, and internet access for first-time package installation.

## Important limitations
This is a local internship prototype, not a connected generative-AI product. Resume scoring is a heuristic checklist, not an employer ATS score. Skill matching is keyword-based and does not assess proficiency. Mock-interview feedback checks writing cues, not technical correctness. Career Assistant uses curated offline guidance. No API key is required and no resume text is sent to an external AI service.

The app creates `career_companion.db` in the project folder. Resume text is kept in the active app session, not stored in the activity database.
