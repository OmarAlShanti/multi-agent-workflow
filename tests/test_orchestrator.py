import unittest

from orchestrator import DeliverAgent, ResearchAgent, SummarizeAgent, run_pipeline


class TestOrchestrator(unittest.TestCase):
    def test_pipeline_returns_full_context(self):
        ctx = run_pipeline("ai support agents")
        self.assertIn("facts", ctx)
        self.assertIn("summary", ctx)
        self.assertIn("brief", ctx)

    def test_research_populates_facts(self):
        ctx = ResearchAgent().run({"topic": "ai support agents"})
        self.assertGreaterEqual(len(ctx["facts"]), 3)

    def test_summary_is_condensed(self):
        ctx = SummarizeAgent().run({"topic": "x", "facts": ["a", "b", "c", "d"]})
        self.assertEqual(len(ctx["summary"]), 3)

    def test_deliver_builds_brief(self):
        ctx = DeliverAgent().run({"topic": "x", "summary": ["one"]})
        self.assertEqual(ctx["brief"]["title"], "Brief: x")
        self.assertGreaterEqual(len(ctx["brief"]["next_steps"]), 2)


if __name__ == "__main__":
    unittest.main()
