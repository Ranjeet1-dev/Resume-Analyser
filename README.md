# Resume Analyzer

Local web app that scores a resume against a job description using Gemini.
Currently contains the base scaffold and a Gemini connectivity check.

## Setup

Requires Python 3.11+ and Node.js.

### Backend (http://localhost:8000)

```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
Copy-Item .env.example .env      # then set GEMINI_API_KEY in .env
uvicorn main:app --reload
```

Set `GEMINI_MODEL` in `.env` to override the default model (`gemini-3.5-flash-lite`).

### Frontend (http://localhost:5173)

```powershell
cd frontend
npm install
npm run dev
```

Open the frontend and click **Ping Gemini**. A reply from the model confirms
that frontend, backend and Gemini are connected.
