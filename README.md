# Multi-Agent Workflow — Research → Summarize → Deliver

A minimal, readable **agent orchestrator**: three specialized agents chained into a
pipeline, with a shared context object and a mock/real mode switch.

## Why this project

Multi-agent systems are where AI automation is heading, and this repo shows the
architecture cleanly: each agent has one job, agents share context through a
pipeline, and the whole thing runs deterministically without an API key (mock mode)
or with any OpenAI-compatible endpoint (real mode). This is the pattern I use to
scope agent workflows for clients at ANGELOS.

## How it works

```
pip install -r requirements.txt
python src/orchestrator.py "Why are enterprise teams adopting AI support agents?"
```

Pipeline:
1. **ResearchAgent** — gathers raw facts (mock: from a built-in knowledge base; real: LLM)
2. **SummarizeAgent** — condenses facts into a 3-bullet executive summary
3. **DeliverAgent** — formats the output as a customer-ready brief with next steps

Each agent is a plain class with `run(context)` — swap in richer implementations
without touching the orchestrator.

## Files

```
├── src/
│   └── orchestrator.py       # 3 agents + pipeline runner
├── tests/
│   └── test_orchestrator.py
├── requirements.txt
└── README.md
```

## Skills demonstrated

Python · agent architecture (orchestrator pattern) · context passing between agents ·
LLM API integration · testable pipeline design · prompt design
