# InsightIQ — AI-Powered Data Analytics Platform

<p align="center">

  **Discover More. Expose Less.**

  *Transform raw datasets into meaningful insights with intelligent, automated data analysis.*

</p>

---

## Overview

**InsightIQ** is an AI-powered data analytics platform designed to simplify exploratory data analysis and make data-driven insights more accessible.

Built with React and FastAPI, InsightIQ enables users to upload CSV datasets, automatically generate comprehensive statistical profiles, explore interactive visualizations, and obtain AI-generated analytical reports.

The platform combines deterministic Python-based data processing with Generative AI to turn complex datasets into understandable insights without requiring users to manually write analysis scripts.

### What makes InsightIQ useful?

- **Automated Exploratory Data Analysis:** Automatically evaluates datasets and generates meaningful statistical summaries.
- **Interactive Visualizations:** Converts dataset characteristics into interactive charts using Plotly.
- **AI-Powered Reporting:** Uses Google's Gemini models to generate natural-language analytical reports.
- **Separation of Analytics and AI:** Python computes the underlying statistics, while the AI interprets the resulting dataset profile.
- **Privacy-Conscious Design:** Processes uploaded CSV files in backend memory without writing them to persistent storage in the current implementation.

> **Project status:** InsightIQ is currently a local starter application. Authentication, persistent storage, session isolation, automated session cleanup, and production-grade security controls are not yet implemented. See [Data Handling & Security](#data-handling--security).

---

## Features

### 1. Automated Dataset Profiling

Upload a CSV file and automatically generate a comprehensive dataset profile, including:

- Total number of rows and columns.
- Duplicate row detection.
- Column data types.
- Missing-value counts and percentages.
- Unique-value counts.
- Numerical statistical summaries.
- Categorical frequency distributions.
- Numerical correlation analysis.

### 2. Interactive Data Visualization

InsightIQ automatically generates interactive visualizations based on the uploaded dataset.

Supported visualizations include:

- Missing-value distribution charts.
- Numerical distribution histograms.
- Categorical frequency charts.
- Pie charts for low-cardinality categorical columns.
- Numerical correlation heatmaps.

Chart generation is capped at 12 charts per dataset.

### 3. AI-Powered Data Analysis

InsightIQ integrates Google's Gemini API to transform computed dataset statistics into human-readable analytical reports.

The AI-generated report can help users understand:

- Important dataset characteristics.
- Potential data-quality issues.
- Numerical and categorical patterns.
- Relationships between numerical variables.
- Potential analytical observations.
- Areas that may require further investigation.

**Analytical approach:** Python performs statistical computations, while Gemini generates the narrative report using the computed dataset profile. The application does not execute model-generated code.

### 4. Interactive Dashboard

The React frontend provides two primary sections:

| Section | Functionality |
|---|---|
| Overview | Dataset metrics, data-quality summaries, and interactive charts |
| Data Analysis | AI-generated analytical report rendered in Markdown |

### 5. Backend API Documentation

FastAPI provides automatically generated interactive API documentation through Swagger UI.

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, Vite |
| API Communication | Axios |
| Backend | Python, FastAPI, Uvicorn |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly, Plotly Express |
| Generative AI | Google Gen AI SDK, Gemini |
| Report Rendering | React Markdown |
| Configuration | Pydantic Settings, Environment Variables |

---

## System Architecture

InsightIQ follows a frontend-backend architecture with a dedicated analytics layer and an external Generative AI integration.

### High-Level Architecture

```mermaid
flowchart TD
    U[User] --> FE[React Frontend]
    FE -->|CSV Upload| API[FastAPI Backend]

    API --> V[File Validation]
    V --> P[Pandas Analytics Engine]

    P --> PR[Dataset Profile]
    P --> CH[Plotly Chart Specifications]

    PR --> S[In-Memory Session Store]
    CH --> S

    S --> API
    API -->|Profile and Charts| FE

    FE -->|Session ID| API
    API -->|Computed Profile| AI[Gemini API]

    AI -->|Markdown Report| API
    API --> FE

    FE --> D[Interactive Dashboard]
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| React Frontend | File upload, dashboard navigation, chart rendering, and report presentation |
| FastAPI Backend | API routing, request validation, CORS configuration, and application health |
| Upload & Analysis Routes | CSV processing, session creation, and report generation |
| Analytics Profiler | Statistical calculations and Plotly chart generation |
| Session Store | Temporary in-memory storage of DataFrames, profiles, and charts |
| Gemini Service | AI-powered interpretation and Markdown report generation |

### Data Processing Workflow

```mermaid
sequenceDiagram
    actor User
    participant UI as React Frontend
    participant API as FastAPI
    participant Engine as Pandas Analytics
    participant Store as Session Store
    participant AI as Gemini

    User->>UI: Upload CSV
    UI->>API: POST /api/upload
    API->>API: Validate file
    API->>Engine: Parse and profile dataset
    Engine-->>API: Statistics and chart specifications
    API->>Store: Store analysis session
    API-->>UI: Session ID, profile and charts

    UI->>API: POST /api/analyze/{session_id}
    API->>Store: Retrieve dataset profile
    Store-->>API: Computed profile
    API->>AI: Generate analytical report
    AI-->>API: Markdown report
    API-->>UI: Analysis response
    UI-->>User: Display AI-generated insights
```

---

## Project Structure

```text
InsightIQ/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── analysis.py
│   │   │
│   │   ├── analytics/
│   │   │   └── profiler.py
│   │   │
│   │   ├── services/
│   │   │   └── gemini_service.py
│   │   │
│   │   └── core/
│   │       └── config.py
│   │
│   ├── .env.example
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   └── App.jsx
│   │
│   ├── .env.example
│   └── package.json
│
└── README.md
```

---

## API Documentation

The backend exposes RESTful endpoints through FastAPI.

Base URL (local development):

```text
http://localhost:8000
```

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Basic application status |
| GET | `/health` | Backend health check |
| POST | `/api/upload` | Upload and profile a CSV dataset |
| POST | `/api/analyze/{session_id}` | Generate an AI-powered analytical report |

### 1. Upload Dataset

**Endpoint**

```http
POST /api/upload
```

**Request:** `multipart/form-data`

| Parameter | Type | Description |
|---|---|---|
| file | File | CSV dataset to analyze |

**Successful Response**

```json
{
  "session_id": "uuid",
  "profile": {
    "filename": "dataset.csv",
    "rows": 100,
    "columns": 5,
    "duplicate_rows": 0,
    "numeric_column_count": 3,
    "categorical_column_count": 2,
    "columns_profile": [],
    "numeric_summary": {},
    "categorical_top_values": {},
    "correlations": {}
  },
  "charts": []
}
```

The response contains a session identifier, computed dataset profile, and chart specifications.

### 2. Generate Analytical Report

**Endpoint**

```http
POST /api/analyze/{session_id}
```

**Successful Response**

```json
{
  "session_id": "uuid",
  "report": "Markdown report text"
}
```

The endpoint retrieves the computed profile associated with the session and submits it to Gemini for report generation.

The raw DataFrame is not passed to the Gemini service.

### 3. Error Responses

| HTTP Status | Description |
|---|---|
| 400 | Invalid CSV filename, empty file, unusable data, or parsing failure |
| 404 | Requested session does not exist in the current backend process |
| 413 | Uploaded file exceeds the configured size limit |
| 500 | Unexpected backend, chart serialization, or external provider error |

---

## Configuration

InsightIQ uses environment variables to manage application configuration and external service credentials.

### Backend Configuration

Create a `.env` file inside the `backend` directory.

```dotenv
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
FRONTEND_ORIGIN=http://localhost:5173
MAX_UPLOAD_MB=25
```

| Variable | Description | Default |
|---|---|---|
| `GEMINI_API_KEY` | Google Gemini API credential | Empty |
| `GEMINI_MODEL` | Gemini model identifier | `gemini-3.5-flash-lite` |
| `FRONTEND_ORIGIN` | Permitted frontend origin | `http://localhost:5173` |
| `MAX_UPLOAD_MB` | Maximum accepted upload size | `25` |

**Important:** Replace the example model identifier with a currently supported Gemini model if necessary.

### Frontend Configuration

Create a `.env` file inside the `frontend` directory.

```dotenv
VITE_API_BASE_URL=http://localhost:8000
```

| Variable | Description | Default |
|---|---|---|
| `VITE_API_BASE_URL` | Backend API base URL | `http://localhost:8000` |

Never expose API credentials through frontend environment variables. Variables prefixed with `VITE_` are exposed to the browser.

---

## Getting Started

Follow these instructions to run InsightIQ locally.

### Prerequisites

Ensure the following software is installed:

- Python 3.11 or newer.
- Node.js 20 or newer.
- npm.
- Google Gemini API key for AI-generated reports.

### 1. Clone the Repository

```powershell
git clone https://github.com/Mahul22/InsightIQ.git

cd InsightIQ
```

### 2. Configure the Backend

Navigate to the backend directory:

```powershell
cd backend
```

Create and activate a Python virtual environment:

```powershell
py -3.11 -m venv .venv

.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

Create the environment configuration:

```powershell
Copy-Item .env.example .env
```

Open the `.env` file and configure your Gemini API key:

```powershell
notepad .env
```

Start the backend server:

```powershell
uvicorn app.main:app --reload --port 8000
```

The backend will be available at:

```text
http://localhost:8000
```

If PowerShell blocks virtual environment activation, execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### 3. Configure the Frontend

Open a second PowerShell terminal from the repository root.

Navigate to the frontend directory:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

Create the frontend environment file:

```powershell
Copy-Item .env.example .env
```

Start the development server:

```powershell
npm run dev
```

The frontend will be available at:

```text
http://localhost:5173
```

### 4. Access the Application

Once both servers are running:

| Service | URL |
|---|---|
| InsightIQ Frontend | http://localhost:5173 |
| Backend API | http://localhost:8000 |
| Swagger Documentation | http://localhost:8000/docs |
| Backend Health Check | http://localhost:8000/health |

---

## Data Handling & Security

InsightIQ follows a data-conscious processing approach in its current implementation.

### Current Data Handling

- Uploaded CSV files are processed by the FastAPI backend.
- Uploaded files are not written to persistent storage by the current application.
- DataFrames, computed profiles, and chart specifications are held in backend process memory.
- Dataset profiling and statistical calculations are performed locally by Python.
- Only the computed dataset profile is sent to Gemini for AI report generation.
- Gemini credentials are maintained in backend environment configuration.
- Frontend configuration does not require external AI credentials.

### Important Security Considerations

The current implementation is a development starter and should not be considered production-ready for sensitive or confidential datasets.

The following limitations currently apply:

- No authentication or authorization.
- No user-level session ownership or isolation.
- No persistent session management.
- No automatic session expiration or cleanup.
- No application-level rate limiting or request quotas.
- Uploaded content is read into memory before the configured size limit is checked.
- Dataset profiles sent to Gemini may contain sensitive information, including filenames and summary values.
- External AI provider errors are not yet handled through a dedicated application error strategy.
- CORS configuration does not replace authentication or authorization.

**Responsible usage:** Avoid uploading clinical, personal, financial, regulated, or confidential datasets unless you have the required organizational approval and an appropriate data-processing arrangement.

---

## Current Limitations & Future Enhancements

InsightIQ is being developed with a focus on making automated data analysis more accessible while maintaining a clear separation between statistical computation and AI-generated interpretation.

Potential engineering improvements include:

| Area | Planned Enhancement |
|---|---|
| Authentication | Secure user authentication and authorization |
| Session Management | Session ownership, expiration, and cleanup |
| Storage | Access-controlled persistent storage |
| Data Security | Stronger upload validation and processing isolation |
| API Protection | Rate limiting, quotas, and request-level size restrictions |
| AI Integration | Improved timeout, retry, and error handling |
| Analytics | Additional statistical analysis and advanced data-quality checks |
| Visualization | More chart types and enhanced visualization controls |
| Reporting | Downloadable analytical reports and export options |
| Deployment | Production deployment configuration and monitoring |
| Observability | Structured logging and application monitoring |

These are potential improvements, not currently implemented capabilities.

---

## Analytical Philosophy

InsightIQ follows a simple principle:

**Statistics should be computed, not hallucinated. Insights should be explained, not merely displayed.**

The platform separates deterministic statistical calculations from AI-generated interpretations.

- Python and Pandas are responsible for calculating dataset statistics.
- Plotly translates analytical results into interactive visualizations.
- Gemini uses the computed profile to generate human-readable explanations.
- AI-generated interpretations should be reviewed before being used for important decisions.

Correlation does not necessarily imply causation, and analytical observations should not be treated as proof of causal relationships.

---

## Contributing

Contributions, suggestions, and constructive feedback are welcome.

If you would like to contribute:

1. Fork the repository.
2. Create a feature branch.
3. Implement your changes.
4. Test the changes locally.
5. Submit a pull request with a clear description of the improvements.

For significant changes, consider opening an issue first to discuss the proposed implementation.

---

## License

No license has been specified for this repository yet.

Until a license is added, the project should not be assumed to permit unrestricted redistribution or modification.

---

<p align="center">

  **InsightIQ**

  *Discover More. Expose Less.*

  Built with curiosity, engineered with intelligence. 

</p>
