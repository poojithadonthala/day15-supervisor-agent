# Day 15 – Supervisor Agent Using LangGraph

## 1. Project Overview

This project implements a multi-agent system using **LangGraph Supervisor Architecture**.

Instead of handling every user request with a single agent, a Supervisor Agent analyzes the request and delegates tasks to specialized worker agents.

The implementation contains two specialist agents:

- **Researcher Agent:** Handles research-oriented questions and provides explanations.
- **Math Agent:** Handles mathematical calculations and numerical problems.

The Supervisor coordinates the workers, collects their responses, and returns a combined answer when a request requires multiple specialists.

## 2. Problem Statement

A single AI agent may need to handle different types of tasks, such as research, explanations, and mathematical calculations.

Handling all these tasks through one agent can make the workflow difficult to organize.

This project addresses the problem by using a supervisor that intelligently routes requests to specialized agents.

## 3. System Architecture

```text
                 USER QUERY
                      |
                      v
              SUPERVISOR AGENT
                      |
              Analyze the request
                      |
             Select suitable worker
                      |
          +-----------+-----------+
          |                       |
          v                       v
    RESEARCHER AGENT          MATH AGENT
          |                       |
    Research and explain     Perform calculations
          |                       |
          +-----------+-----------+
                      |
                      v
             SUPERVISOR AGENT
                      |
             Combine responses
                      |
                      v
                FINAL ANSWER
```

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangGraph | Multi-agent workflow and routing |
| Gemini | Language model for agent reasoning |
| Python-dotenv | Loading environment variables |
| Logging | Recording worker execution |

## 5. Implementation Workflow

### Step 1 – Initialize the project

A separate Python project was created for the Supervisor Agent to keep this activity independent of the existing Day 14 Guardrails and Memory project.

A virtual environment was created to manage project dependencies.

### Step 2 – Configure the environment

The project reuses the Gemini API key from the existing Day 14 environment file.

Environment file location:

`C:\Users\Poojitha\Documents\day14_agents\.env`

The project loads the existing environment variables using Python-dotenv.

**Important:** The `.env` file remains outside this repository. API keys are not committed to GitHub.

### Step 3 – Create specialist agents

Two specialist agents are implemented:

**Researcher Agent**
- Handles research-based questions.
- Generates explanations and relevant information.
- Returns its response to the supervisor.

**Math Agent**
- Handles mathematical questions.
- Performs calculations.
- Returns numerical results to the supervisor.

### Step 4 – Implement the Supervisor

The Supervisor Agent acts as the central controller.

Its responsibilities include:

1. Receiving the user query.
2. Understanding the task requirements.
3. Selecting the appropriate specialist agent.
4. Delegating the task.
5. Collecting worker responses.
6. Combining results when multiple workers are required.
7. Returning the final response.

### Step 5 – Implement the LangGraph workflow

LangGraph manages the flow between the supervisor and specialist agents.

The workflow supports:
- Researcher-only execution.
- Math-only execution.
- Combined execution using both specialists.

### Step 6 – Add worker execution logging

Worker execution is logged to observe which specialist handles each request.

These logs help verify that the supervisor selects the correct worker or workers.

## 6. Test Cases and Results

Three test scenarios were used to evaluate the supervisor workflow.

| Test | User Query Type | Expected Routing |
|---|---|---|
| Test 1 | Explain Machine Learning | Researcher |
| Test 2 | Calculate compound interest | Math |
| Test 3 | Healthcare research with a percentage calculation | Both agents |

### Result Interpretation

- Test 1 verifies that research-oriented requests are delegated to the Researcher Agent.
- Test 2 verifies that mathematical requests are delegated to the Math Agent.
- Test 3 verifies that a combined request can involve both specialist agents.

The worker execution logs provide evidence of task delegation.

## 7. Project Setup and Execution

### Prerequisites
- Python installed.
- Gemini API key configured in the existing Day 14 `.env` file.
- Required Python packages installed.

### Step 1 – Navigate to the project

```powershell
cd $HOME\Documents\day15-supervisor-agent
```

### Step 2 – Activate the virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 3 – Install dependencies

```powershell
pip install -r requirements.txt
```

### Step 4 – Run the application

Run the Python entry-point file containing the supervisor workflow.

Use the filename provided in the project.

## 8. Environment Configuration

This project reuses the environment configuration from the Day 14 project:

`C:\Users\Poojitha\Documents\day14_agents\.env`

The environment file is not included in this GitHub repository because it contains sensitive API credentials.

When running the project on another computer, configure a valid Gemini API key and update the environment file path in the application if necessary.

## 9. Key Learning Outcomes

- Understanding multi-agent architecture.
- Implementing supervisor-based task delegation.
- Creating specialized worker agents.
- Managing agent workflows using LangGraph.
- Handling requests that require multiple specialists.
- Logging and evaluating agent execution.

## 10. Conclusion

The Day 15 Supervisor Agent demonstrates how multiple specialized AI agents can work together under a central supervisor.

The implementation successfully demonstrates research-based routing, mathematical task routing, and combined execution for requests requiring both specialists.

This architecture provides a structured approach to building scalable and organized AI agent workflows.
