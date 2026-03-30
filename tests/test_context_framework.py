import unittest

from context_framework.builder import ContextBuilder
from context_framework.compressor import ContextCompressor
from context_framework.models import RetrievedDocument
from context_framework.router import ContextRouter


class TestContextFramework(unittest.TestCase):
    def setUp(self):
        self.builder = ContextBuilder()
        self.router = ContextRouter()
        self.compressor = ContextCompressor()

        self.context = self.builder.build(
            user_id="u1",
            session_id="s1",
            channel="ui",
            intent="generate_quote",
            user_query="Need a quote",
            memory={
                "customer_profile": {"age": 55},
                "eligibility_data": {"eligible": True},
                "risk_profile": "moderate",
            },
            prior_messages=[
                {"role": "user", "content": "hello"},
                {"role": "assistant", "content": "hi"},
                {"role": "user", "content": "need quote"},
                {"role": "assistant", "content": "details?"},
            ],
        )

        self.context.retrieved_docs = [
            RetrievedDocument(
                doc_id="d1",
                source="rate_cards",
                content="A" * 1000,
                score=0.9,
            ),
            RetrievedDocument(
                doc_id="d2",
                source="product_catalog",
                content="B" * 1000,
                score=0.8,
            ),
        ]

    def test_builder_creates_valid_context(self):
        self.assertEqual(self.context.intent, "generate_quote")
        self.assertEqual(self.context.session.user_id, "u1")

    def test_router_filters_memory_for_quote_agent(self):
        routed = self.router.route(self.context, "quick_quote_agent")
        self.assertIn("customer_profile", routed.memory)
        self.assertIn("eligibility_data", routed.memory)
        self.assertNotIn("risk_profile", routed.memory)

    def test_router_filters_docs_for_quote_agent(self):
        routed = self.router.route(self.context, "quick_quote_agent")
        self.assertEqual(len(routed.retrieved_docs), 1)
        self.assertEqual(routed.retrieved_docs[0].source, "rate_cards")

    def test_compressor_truncates_docs(self):
        routed = self.router.route(self.context, "quick_quote_agent")
        compressed = self.compressor.compress_context(routed, max_doc_chars=100)
        self.assertTrue(len(compressed.retrieved_docs[0].content) <= 100)

    def test_compressor_limits_messages(self):
        routed = self.router.route(self.context, "quick_quote_agent")
        compressed = self.compressor.compress_context(routed, keep_last_n_messages=2)
        self.assertEqual(len(compressed.prior_messages), 2)


if __name__ == "__main__":
    unittest.main()