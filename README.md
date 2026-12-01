# Day 15 – Supervisor Agent Using LangGraph

## 1. Project Overview

This project implements a multi-agent Supervisor Architecture using LangGraph and Gemini.

A Supervisor Agent receives user requests, identifies the type of task, and delegates it to the appropriate specialist worker.

The implementation contains two specialist workers:

- Researcher Agent – Handles research-oriented questions and explanations.
- Math Agent – Handles mathematical problems and calculations.

The Supervisor can route a request to the Researcher, Math Agent, or both agents when a task requires combined execution.

## 2. Project Structure

```text
day15-supervisor-agent/
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

The complete implementation is contained in `main.py`, including the agent definitions, supervisor routing, LangGraph workflow, and test scenarios.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangGraph | Agent workflow and task routing |
| Gemini | AI reasoning and response generation |
| Python-dotenv | Environment variable management |

## 4. System Architecture

```text
              USER QUERY
                   |
                   v
            SUPERVISOR AGENT
                   |
            Analyze the task
                   |
          Select worker agent(s)
                   |
          +--------+--------+
          |        |        |
          v        v        |
      RESEARCHER   MATH      |
          |        |        |
          v        v        |
      Research   Calculate  |
          |        |        |
          +--------+--------+
                   |
                   v
             COMBINE RESULTS
                   |
                   v
              FINAL ANSWER
```

## 5. Implementation Details

### Step 1 – Environment Configuration

The project reuses the Gemini API key stored in the existing Day 14 environment file.

Environment file:

`C:\Users\Poojitha\Documents\day14_agents\.env`

The application loads this file using Python-dotenv and retrieves the `GEMINI_API_KEY` variable.

The API key is not stored in the source code or uploaded to GitHub.

### Step 2 – Specialist Agents

**Researcher Agent**

- Handles research-based queries.
- Generates explanations and relevant information.
- Returns its output to the supervisor.

**Math Agent**

- Handles numerical and mathematical queries.
- Performs calculations.
- Returns its result to the supervisor.

### Step 3 – Supervisor Agent

The Supervisor acts as the central controller.

Its responsibilities are:

1. Receive the user query.
2. Analyze the task.
3. Select the Researcher, Math Agent, or both.
4. Delegate the task.
5. Collect worker responses.
6. Combine responses when necessary.
7. Return the final answer.

### Step 4 – LangGraph Workflow

The workflow is implemented using LangGraph StateGraph.

The main workflow nodes are:

- `supervisor` – Determines which worker should execute the task.
- `researcher` – Handles research tasks.
- `math` – Handles mathematical tasks.
- `combine` – Combines specialist responses.

The workflow uses shared state to pass the user request, routing decision, and worker results between nodes.

### Step 5 – Execution Logging

Worker execution information is displayed during testing to verify which agents were selected and executed.

This helps evaluate the supervisor's routing decisions.

## 6. Test Scenarios and Results

Three test scenarios were executed.

| Test | Task | Expected Agent |
|---|---|---|
| Test 1 | Explain Machine Learning | Researcher |
| Test 2 | Calculate compound interest | Math |
| Test 3 | Research-based question requiring a mathematical calculation | Both |

### Result Interpretation

- Research questions were routed to the Researcher Agent.
- Mathematical questions were routed to the Math Agent.
- Combined questions involved both specialist agents.

All three routing scenarios executed successfully.

## 7. Installation and Execution

### Prerequisites

- Python installed.
- Gemini API key configured in the Day 14 environment file.
- Internet connection for Gemini API access.

### Step 1 – Clone the repository

```powershell
git clone https://github.com/poojithadonthala/day15-supervisor-agent.git

cd day15-supervisor-agent
```

### Step 2 – Create a virtual environment

```powershell
python -m venv .venv
```

### Step 3 – Activate the environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4 – Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 5 – Configure the Gemini API key

The original development setup loads the API key from:

`C:\Users\Poojitha\Documents\day14_agents\.env`

For execution on another computer, configure a valid Gemini API key in an environment file and update the environment file path in `main.py` if necessary.

The required variable name is:

`GEMINI_API_KEY`

### Step 6 – Run the application

```powershell
python main.py
```

## 8. Key Learning Outcomes

- Understanding multi-agent AI architecture.
- Implementing supervisor-based task delegation.
- Creating specialized AI worker agents.
- Managing workflows using LangGraph.
- Routing tasks based on user requirements.
- Combining outputs from multiple agents.

## 9. Conclusion

The Day 15 Supervisor Agent demonstrates how multiple specialized AI agents can collaborate through a central supervisor.

The implementation successfully demonstrates researcher routing, mathematical task routing, and combined execution using LangGraph.

This provides a practical foundation for developing coordinated multi-agent AI applications.
