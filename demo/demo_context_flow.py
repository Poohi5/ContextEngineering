import json

from context_framework.builder import ContextBuilder
from context_framework.compressor import ContextCompressor
from context_framework.models import RetrievedDocument, ToolResponse
from context_framework.router import ContextRouter
from context_framework.utils import context_to_dict


def print_section(title: str, payload: dict) -> None:
    print("\n" + "=" * 80)
    print(title)
    print("=" * 80)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    builder = ContextBuilder()
    router = ContextRouter()
    compressor = ContextCompressor()

    context = builder.build(
        user_id="advisor_123",
        session_id="sess_001",
        channel="pruxpress_ui",
        intent="generate_quote",
        user_query="Can you get me a quick quote for a retirement product for a 55-year-old client?",
        permissions=["quote_access", "product_access"],
        prior_messages=[
            {"role": "user", "content": "I need help with a retirement product."},
            {"role": "assistant", "content": "Sure, what kind of help do you need?"},
            {"role": "user", "content": "I want a quick quote."},
            {"role": "assistant", "content": "Please share client details."},
        ],
        memory={
            "customer_profile": {"age": 55, "state": "CA"},
            "eligibility_data": {"eligible": True},
            "risk_profile": "moderate",
            "account_number": "123456789",
            "advisor_profile": {"advisor_id": "A-100", "region": "West"},
        },
        metadata={"source_app": "Just Ask"},
        prompt_id="quick_quote_prompt",
        prompt_version="v1",
        prompt_name="quick_quote_default",
    )

    context.retrieved_docs = [
        RetrievedDocument(
            doc_id="doc_1",
            source="rate_cards",
            content="Retirement quote rules and premium calculation table. " * 25,
            score=0.94,
        ),
        RetrievedDocument(
            doc_id="doc_2",
            source="product_catalog",
            content="Catalog of supported retirement and annuity products. " * 20,
            score=0.88,
        ),
    ]

    context.tool_outputs = [
        ToolResponse(
            tool_name="quote_api",
            output={"status": "ready", "region": "CA"},
            success=True,
        ),
        ToolResponse(
            tool_name="crm_api",
            output={"advisor_name": "Pooja", "territory": "Bay Area"},
            success=True,
        ),
    ]

    print_section(
        "STEP 1: INITIAL CONTEXT BUILT AT ORCHESTRATION ENTRY",
        context_to_dict(context),
    )

    routed_context = router.route(context, "quick_quote_agent")
    print_section(
        "STEP 2: ROUTED CONTEXT FOR quick_quote_agent",
        context_to_dict(routed_context),
    )

    compressed_context = compressor.compress_context(
        routed_context,
        max_doc_chars=200,
        keep_last_n_messages=3,
    )
    print_section(
        "STEP 3: COMPRESSED CONTEXT",
        context_to_dict(compressed_context),
    )