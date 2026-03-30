from typing import Any, Dict

from context_framework.models import AgentContext


def context_to_dict(context: AgentContext) -> Dict[str, Any]:
    return {
        "intent": context.intent,
        "user_query": context.user_query,
        "session": {
            "user_id": context.session.user_id,
            "session_id": context.session.session_id,
            "channel": context.session.channel,
            "permissions": context.session.permissions,
            "metadata": context.session.metadata,
        },
        "prompt_metadata": {
            "prompt_id": context.prompt_metadata.prompt_id,
            "prompt_version": context.prompt_metadata.prompt_version,
            "prompt_name": context.prompt_metadata.prompt_name,
        },
        "prior_messages": context.prior_messages,
        "retrieved_docs": [
            {
                "doc_id": doc.doc_id,
                "source": doc.source,
                "content_preview": doc.content[:120],
                "score": doc.score,
                "metadata": doc.metadata,
            }
            for doc in context.retrieved_docs
        ],
        "tool_outputs": [
            {
                "tool_name": tool.tool_name,
                "output": tool.output,
                "success": tool.success,
                "metadata": tool.metadata,
            }
            for tool in context.tool_outputs
        ],
        "intermediate_state": context.intermediate_state,
        "memory": context.memory,
    }