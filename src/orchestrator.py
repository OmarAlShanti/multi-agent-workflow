"""
Multi-agent workflow: Research -> Summarize -> Deliver.

Each agent is a class with run(context). The orchestrator chains them and
threads a shared context dict through the pipeline.
"""
import argparse
import json
import os
import urllib.request

KNOWLEDGE_BASE = {
    "ai support agents": [
        "Gartner predicts a majority of customer service interactions will be AI-assisted by 2028.",
        "Triage automation typically cuts first-response time from hours to under a minute.",
        "Rule-based tiers handle 60-70% of tickets; LLM drafting handles the long tail.",
        "Buyers report ROI within 2-3 months when scope is limited to high-volume categories.",
    ],
    "sales engineering": [
        "Solutions Engineers run discovery, demos, POCs, and technical validation.",
        "Demo-to-close rates rise when demos use the prospect's own data and use case.",
        "The role sits between sales, product, and engineering — requiring both depth and polish.",
    ],
}


def _llm(system: str, user: str) -> str:
    payload = {
        "model": os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "temperature": 0.3,
    }
    req = urllib.request.Request(
        os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1/chat/completions"),
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())["choices"][0]["message"]["content"]


class ResearchAgent:
    def run(self, ctx: dict) -> dict:
        topic = ctx["topic"].lower()
        if os.environ.get("OPENAI_API_KEY"):
            ctx["facts"] = _llm("You are a research analyst. Return 4 bullet facts.",
                                f"Topic: {topic}").splitlines()
        else:
            ctx["facts"] = KNOWLEDGE_BASE.get(topic, KNOWLEDGE_BASE["ai support agents"])
        return ctx


class SummarizeAgent:
    def run(self, ctx: dict) -> dict:
        facts = ctx["facts"][:3]
        ctx["summary"] = [f.strip("•- ") for f in facts]
        return ctx


class DeliverAgent:
    def run(self, ctx: dict) -> dict:
        ctx["brief"] = {
            "title": f"Brief: {ctx['topic']}",
            "key_points": ctx["summary"],
            "next_steps": [
                "Validate assumptions with a pilot on one high-volume category.",
                "Define success metrics before rollout (response time, deflection rate).",
                "Present ROI estimate to the economic buyer.",
            ],
        }
        return ctx


def run_pipeline(topic: str) -> dict:
    ctx = {"topic": topic}
    for agent in (ResearchAgent(), SummarizeAgent(), DeliverAgent()):
        ctx = agent.run(ctx)
    return ctx


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("topic", nargs="?", default="Why are enterprise teams adopting AI support agents?")
    args = ap.parse_args()
    print(json.dumps(run_pipeline(args.topic), indent=2, ensure_ascii=False))
