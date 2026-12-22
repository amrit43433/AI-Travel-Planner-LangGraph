# AI Travel Planner with LangGraph

A Python travel planning assistant that coordinates four agents with LangGraph. It retrieves flight records, searches the web for hotel information, and uses GPT-4o to draft an itinerary and generate a final travel response.

The workflow saves checkpoints to PostgreSQL.

**Current limitation:** Flight search does not yet filter by route or date. The returned records may not match the requested trip. The system does not book flights or hotels.

## How it works

```text
Travel request
      |
      v
Flight Agent      → AviationStack API
      |
      v
Hotel Agent       → Tavily web search
      |
      v
Itinerary Agent   → GPT-4o
      |
      v
Final Agent       → GPT-4o
      |
      v
Travel response
```

| Agent | Responsibility |
|---|---|
| Flight Agent | Retrieves up to five flight records and extracts the airline, departure airport, arrival airport, and status. |
| Hotel Agent | Searches the web using the travel request and returns titles, URLs, and short excerpts. |
| Itinerary Agent | Drafts an itinerary using the request and retrieved information. |
| Final Agent | Combines the flight records, hotel research, and draft itinerary into a final response. |

## Project structure

```text
AI-Travel-Planner-LangGraph/
├── tools/
│   ├── flight_tool.py
│   └── tavily_tool.py
├── main.py
├── .env.example
├── .gitignore
└── README.md
```

- `main.py` defines the agents, shared state, graph, and command-line interface.
- `tools/flight_tool.py` retrieves flight records from AviationStack.
- `tools/tavily_tool.py` searches the web through Tavily.
- `.env.example` lists the required environment variables without storing credentials.

Create `.env.example` before publishing. Keep your real `.env`, virtual environment, and generated cache files out of Git.

## Getting started

### 1. Prerequisites

- Python 3.10 or later
- A running PostgreSQL database
- An OpenAI API key with access to GPT-4o
- An AviationStack API key
- A Tavily API key

API usage may incur charges.

### 2. Clone the repository

Replace `YOUR_USERNAME` with the repository owner’s GitHub username.

```bash
git clone https://github.com/YOUR_USERNAME/AI-Travel-Planner-LangGraph.git
cd AI-Travel-Planner-LangGraph
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install langgraph langgraph-checkpoint-postgres langchain-core langchain-openai langchain-groq "psycopg[binary,pool]" requests tavily-python python-dotenv
```

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
AVIATIONSTACK_API_KEY=your_aviationstack_api_key
TAVILY_API_KEY=your_tavily_api_key
DATABASE_URL=postgresql://username:password@localhost:5432/travel_planner
```

Replace the placeholders with your credentials and database connection details. URL-encode any special characters in the database password.

Save the same placeholder values in `.env.example` so others can see which variables they need. Never put real credentials in that file.

Make sure `.gitignore` includes:

```gitignore
.env
.venv/
__pycache__/
*.pyc
```

### 6. Set up PostgreSQL

Create a database named `travel_planner`, or use an existing database and update `DATABASE_URL`.

On startup, the application calls `checkpointer.setup()` to create the checkpoint tables. The database user must have permission to create them.

### 7. Run the application

```bash
python main.py
```

Enter a travel request when prompted:

```text
Enter travel request: Plan a 3-day trip to Goa from Hyderabad.
```

The application runs the four agents and prints their messages under `FINAL RESPONSE`.

## State and checkpointing

LangGraph passes a `TravelState` object between agents.

| State field | Purpose |
|---|---|
| `messages` | Accumulates messages from the workflow |
| `user_query` | Stores the original travel request |
| `flight_results` | Stores the retrieved flight records |
| `hotel_results` | Stores the web search results |
| `itinerary` | Stores the generated itinerary |
| `llm_calls` | Tracks the number of LLM calls in the current run |

The `messages` field uses an additive reducer, so each agent can append messages without replacing the existing history.

PostgreSQL stores checkpoints under a `thread_id`. The CLI currently uses a fixed thread ID and resets the trip fields for each new request. Use a separate thread ID for each user or trip before supporting multiple users.

## Tech stack

- **Python:** Application logic
- **LangGraph:** Agent orchestration, shared state, and checkpointing
- **LangChain:** LLM integration and message handling
- **OpenAI GPT-4o:** Itinerary and final response generation
- **AviationStack:** Flight data
- **Tavily:** Hotel and travel web search
- **PostgreSQL and Psycopg:** Persistent checkpoints and database connectivity
- **Requests and python-dotenv:** HTTP requests and environment variable loading

## Future improvements

- Extract origin, destination, and travel dates from the request and use them to filter flight results.
- Tailor hotel searches to the destination and budget.
- Add API timeouts, retries, and clearer error messages.
- Support follow-up requests with separate conversation threads.
- Add automated tests for the tools, agents, and graph.