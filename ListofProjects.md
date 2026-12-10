Projects:


| # | Prototype | Pattern | Difficulty |
|---|---|---|---|
| 1 | Router | **Orchestrator** | ⭐ |
| 2 | Researcher + Writer | **Sequential agents** | ⭐ |
| 3 | Manager + Specialists | **Coordinator / hub-and-spoke** | ⭐⭐ |
| 4 | Planner + Executor | **Planning/execution** | ⭐⭐ |
| 5 | Critic + Generator | **Evaluator loop** | ⭐⭐ |
| 6 | Parallel Researchers | **Fan-out / fan-in** | ⭐⭐ |
| 7 | Supervisor | **Hierarchical agents** | ⭐⭐⭐ |
| 8 | Stateful workflow | **Agent state machine** | ⭐⭐⭐ |
| 9 | Tool-using agents | **Agent + tools** | ⭐⭐⭐ |
| 10 | Full mini-project | **Multi-agent system** | ⭐⭐⭐⭐ |

Here’s the list with the project number and name substituted:

1. **Using this response, create a step by step coding tutorial in Python I can use to execute project 1: Router:**
2. **Using this response, create a step by step coding tutorial in Python I can use to execute project 2: Researcher + Writer:**
3. **Using this response, create a step by step coding tutorial in Python I can use to execute project 3: Manager + Specialists:**
4. **Using this response, create a step by step coding tutorial in Python I can use to execute project 4: Planner + Executor:**
5. **Using this response, create a step by step coding tutorial in Python I can use to execute project 5: Critic + Generator:**
6. **Using this response, create a step by step coding tutorial in Python I can use to execute project 6: Parallel Researchers:**
7. **Using this response, create a step by step coding tutorial in Python I can use to execute project 7: Supervisor:**
8. **Using this response, create a step by step coding tutorial in Python I can use to execute project 8: Stateful workflow:**
9. **Using this response, create a step by step coding tutorial in Python I can use to execute project 9: Tool-using agents:**
10. **Using this response, create a step by step coding tutorial in Python I can use to execute project 10: Full mini-project:**


***ORIGINAL TEXT***

Absolutely. Given your setup—**local Ollama + M5 MacBook + VS Code + Claude Code**—you have a very good environment for building small agentic prototypes without needing cloud infrastructure.

I will start with assuming that you have defined an ollama_client python file that outputs results in string in one function and json in another, with a valid parser used for responses.

The key is to **avoid starting with “build an agent.”** Instead, build tiny systems that demonstrate one architectural pattern each. You can then keep the repositories around as a personal “agent architecture cookbook.”

## A good progression

I'd build these in roughly this order:

| # | Prototype | Pattern | Difficulty |
|---|---|---|---|
| 1 | Router | **Orchestrator** | ⭐ |
| 2 | Researcher + Writer | **Sequential agents** | ⭐ |
| 3 | Manager + Specialists | **Coordinator / hub-and-spoke** | ⭐⭐ |
| 4 | Planner + Executor | **Planning/execution** | ⭐⭐ |
| 5 | Critic + Generator | **Evaluator loop** | ⭐⭐ |
| 6 | Parallel Researchers | **Fan-out / fan-in** | ⭐⭐ |
| 7 | Supervisor | **Hierarchical agents** | ⭐⭐⭐ |
| 8 | Stateful workflow | **Agent state machine** | ⭐⭐⭐ |
| 9 | Tool-using agents | **Agent + tools** | ⭐⭐⭐ |
| 10 | Full mini-project | **Multi-agent system** | ⭐⭐⭐⭐ |

The important thing is that **each should be ~50–200 lines**, not a giant framework.

---

# 1. The Router

Probably the best first project.

### Goal

Give the system a request and have an orchestrator decide which specialist should handle it.

```text
                  ┌──────────────┐
                  │     USER     │
                  └──────┬───────┘
                         │
                         ▼
                  ┌──────────────┐
                  │    ROUTER    │
                  └──────┬───────┘
                         │
             ┌───────────┼───────────┐
             ▼           ▼           ▼
        ┌─────────┐ ┌─────────┐ ┌─────────┐
        │ Finance │ │  Tech   │ │ General │
        │  Agent  │ │  Agent  │ │  Agent  │
        └─────────┘ └─────────┘ └─────────┘
```

Example:

```text
"What is an ETF?"
        ↓
    ROUTER
        ↓
Finance Agent
        ↓
answer
```

Then try:

```text
"Explain Kubernetes"
        ↓
Technology Agent
```

### What you learn

- Classification
- Routing
- Agent specialization
- Structured outputs
- Calling another model from an agent
- Separation between orchestration and execution

This is probably the **single most useful 100-line prototype** to have in your back pocket.

---

# 2. Researcher → Writer

Now make the agents cooperate.

```text
USER
 │
 ▼
RESEARCHER
 │
 │ research notes
 ▼
WRITER
 │
 ▼
FINAL ANSWER
```

Give the researcher a question:

> "What are the advantages and disadvantages of microservices?"

The researcher produces structured notes:

```json
{
  "claims": [...],
  "pros": [...],
  "cons": [...],
  "sources_needed": [...]
}
```

Then the writer gets that output and turns it into a polished response.

### Important lesson

Don't let the writer independently redo the research.

You're experimenting with **information flow between agents**.

---

# 3. Hub-and-Spoke

This one is particularly relevant to the terminology you're talking about.

Create a **Manager Agent** with three specialists:

```text
                         ┌───────────────┐
                         │    MANAGER    │
                         └───────┬───────┘
                                 │
              ┌──────────────────┼──────────────────┐
              │                  │                  │
              ▼                  ▼                  ▼
        ┌──────────┐       ┌──────────┐       ┌──────────┐
        │ ARCHITECT│       │ SECURITY │       │   CODE   │
        │  AGENT   │       │  AGENT   │       │  AGENT   │
        └──────────┘       └──────────┘       └──────────┘
```

Give it something like:

> "Review this fictional SaaS architecture."

The manager determines:

```text
Architecture question → Architect
Security question → Security
Code quality question → Code
```

Then aggregates everything.

### Make it deliberately stupid

Don't build sophisticated autonomous agents.

Hard-code the manager's decision initially:

```python
if "security" in task:
    return security_agent(task)

if "architecture" in task:
    return architecture_agent(task)
```

Then replace the `if` statements with an LLM router.

That transition is **extremely educational**.

---

# 4. Fan-out / Fan-in

This is another pattern I'd absolutely keep in your cookbook.

Instead of:

```text
Manager
   ↓
Agent
   ↓
Agent
   ↓
Agent
```

do:

```text
                 ┌──► Agent A ──┐
                 │              │
USER ──► MANAGER ├──► Agent B ──┼──► SYNTHESIZER
                 │              │
                 └──► Agent C ──┘
```

For example:

> "Analyze this fictional company's technology."

Three agents independently analyze:

- Architecture
- Security
- Operations

Then a synthesizer combines them.

### What you're practicing

This is essentially **parallelizable work decomposition**.

It's also where you start learning an important real-world concept:

> **Not everything needs to be an agent.**

Your orchestrator might simply execute three deterministic functions concurrently.

---

# 5. Planner → Executor

Now introduce planning.

```text
USER
 │
 ▼
PLANNER
 │
 ▼
┌───────────────────────┐
│ 1. Gather information │
│ 2. Analyze             │
│ 3. Check assumptions   │
│ 4. Write report        │
└───────────┬───────────┘
            │
            ▼
         EXECUTOR
            │
       ┌────┼────┐
       ▼    ▼    ▼
      A     B    C
```

The planner outputs:

```json
{
  "tasks": [
    "Analyze architecture",
    "Analyze security",
    "Analyze infrastructure",
    "Summarize findings"
  ]
}
```

The executor works through those tasks.

### Then introduce failure

Have one task randomly fail.

Now ask:

> Should the planner regenerate the entire plan, retry the task, or ask another agent?

That's where agent orchestration starts getting interesting.

---

# 6. Critic / Generator

This is one of my favorites for learning agentic loops.

```text
             ┌───────────────┐
             │   GENERATOR   │
             └───────┬───────┘
                     │
                     ▼
                  OUTPUT
                     │
                     ▼
             ┌───────────────┐
             │    CRITIC     │
             └───────┬───────┘
                     │
              ┌──────┴──────┐
              │             │
            PASS           FAIL
              │             │
              ▼             ▼
             DONE       GENERATOR
```

Example:

> Generate five software diligence questions.

Critic evaluates:

```json
{
  "score": 6,
  "issues": [
    "Question 3 duplicates question 1",
    "Question 5 is infrastructure rather than architecture"
  ]
}
```

Generator revises.

Stop after:

```text
score >= 8
```

or:

```text
max_iterations = 3
```

This teaches you **feedback loops and termination conditions**, which are much more important than simply making an LLM call.

---

# 7. The "Senior Consultant" Agent

This one would be especially relevant to your work.

Create a fictional company and give the system:

```text
company.txt
architecture.txt
security.txt
infrastructure.txt
transcript.txt
```

Then build:

```text
                 MANAGER
                    │
       ┌────────────┼────────────┐
       ▼            ▼            ▼
   ARCHITECT      SECURITY     SDLC
      AGENT        AGENT       AGENT
       │            │            │
       └────────────┼────────────┘
                    ▼
                SYNTHESIZER
                    │
                    ▼
              FLASH REPORT
```

Have the output be:

```markdown
## Key Findings

### Architecture
- ...

### Security
- ...

### SDLC
- ...

## Key Risks
- ...

## Questions for Management
- ...
```

Now you've basically created a **tiny technology diligence system**.

This would be a fantastic portfolio/example project because it demonstrates an actual business application rather than a toy chatbot.

---

# 8. Add tools

Once you've done the above, start giving agents tools.

For example:

```text
                    AGENT
                      │
          ┌───────────┼───────────┐
          ▼           ▼           ▼
       read_file   search_web   calculator
```

But make the tools extremely primitive.

```python
def read_file(path):
    return open(path).read()

def calculator(expression):
    return eval(expression)

def count_lines(path):
    ...
```

Then ask:

> "How many security findings are there per million lines of code?"

The agent has to:

1. Read the findings
2. Read LOC
3. Calculate
4. Explain the result

Now you're learning **tool calling**, which is substantially more useful than simply creating multiple personalities.

---

# 9. Stateful Agent

Then experiment with state.

Instead of:

```text
request → response
```

build:

```text
             ┌──────────────┐
             │    STATE     │
             │              │
             │ task         │
             │ findings     │
             │ decisions    │
             │ outstanding  │
             └──────┬───────┘
                    │
                    ▼
                 AGENT
                    │
                    ▼
              update state
```

For example:

```json
{
  "objective": "Review application",
  "completed": [
    "architecture",
    "security"
  ],
  "remaining": [
    "SDLC"
  ],
  "findings": [],
  "iteration": 3
}
```

Now you're getting into **workflow engines/state machines**, which is much closer to production agent architecture.

---

# 10. Build one "everything" example

Finally, combine the concepts:

```text
                       USER
                        │
                        ▼
                   ORCHESTRATOR
                        │
              ┌─────────┴─────────┐
              │                   │
              ▼                   ▼
           PLANNER             ROUTER
                                  │
                  ┌───────────────┼───────────────┐
                  ▼               ▼               ▼
             ARCHITECT         SECURITY         SDLC
                AGENT            AGENT           AGENT
                  │               │               │
                  └───────────────┼───────────────┘
                                  ▼
                              CRITIC
                                  │
                              ┌───┴───┐
                              │       │
                             FAIL    PASS
                              │       │
                              ▼       ▼
                           REWORK    FINAL
```

That one repository becomes your **reference architecture**.

---

# I'd organize your VS Code folder like this

```text
agent-lab/
│
├── 01-router/
│   └── main.py
│
├── 02-sequential/
│   └── main.py
│
├── 03-hub-spoke/
│   └── main.py
│
├── 04-fanout-fanin/
│   └── main.py
│
├── 05-planner-executor/
│   └── main.py
│
├── 06-critic-loop/
│   └── main.py
│
├── 07-tool-calling/
│   └── main.py
│
├── 08-state-machine/
│   └── main.py
│
└── 09-diligence-agent/
    ├── main.py
    ├── data/
    └── prompts/
```

And I'd deliberately make each one **self-contained**.

No LangChain.

No elaborate UI.

No database.

No Docker.

No vector database.

No Kubernetes.

Initially, you should be able to open:

```text
03-hub-spoke/main.py
```

and understand the entire architecture in **two minutes**.

---

## One particularly useful exercise: build each twice

For each pattern, make:

**Version A — deterministic**

```python
if task_type == "security":
    security_agent()
```

**Version B — LLM-driven**

```text
              LLM
               ↓
        "Which agent?"
          ↙    ↓    ↘
      security arch  sdlc
```

Then compare them.

You'll start seeing an important distinction:

> **Agentic architecture isn't synonymous with using an LLM everywhere.**

A good orchestrator might use normal Python for:

- routing
- retries
- concurrency
- state management
- validation
- termination
- permissions

…and use LLMs only where reasoning is actually necessary.

That's a very valuable mental model to develop.

---

## Your M5 + Ollama setup is particularly good for this

I'd make **Ollama the model abstraction** and keep your orchestration code model-agnostic:

```text
             ┌───────────────┐
             │ Agent System  │
             └───────┬───────┘
                     │
              model interface
                     │
             ┌───────▼───────┐
             │    Ollama     │
             └───────────────┘
```

Then you can swap models without changing the architecture:

```text
small local model
      ↓
larger local model
      ↓
Claude
```

That lets you distinguish **agent architecture** from **model capability**, which is another useful skill for the kind of work you're anticipating.

### The five I'd personally build first

If you only have a weekend, I'd do:

1. **Router** — 50–100 lines
2. **Hub & spoke** — ~100 lines
3. **Fan-out/fan-in** — ~100 lines
4. **Planner/executor** — ~150 lines
5. **Critic/revision loop** — ~150 lines

Then build the **technology diligence multi-agent system** as your capstone.

That gives you a compact mental library of the major patterns you can refer back to when someone says *"let's have an orchestrator coordinate several specialized agents"* in a future project.