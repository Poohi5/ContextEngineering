from context_framework.models import AgentContext
from context_framework.config import AGENT_SCOPES


class ContextRouter:
    """
    Scopes context for a downstream agent.
    """

    def route(self, context: AgentContext, agent_name: str) -> AgentContext:
        if agent_name not in AGENT_SCOPES:
            raise ValueError(f"Unknown agent: {agent_name}")

        scope = AGENT_SCOPES[agent_name]

        scoped_memory = {
            key: value
            for key, value in context.memory.items()
            if key in scope["include_memory_keys"]
        }

        scoped_docs = [
            doc for doc in context.retrieved_docs
            if doc.source in scope["include_doc_sources"]
        ]

        scoped_tools = [
            tool for tool in context.tool_outputs
            if tool.tool_name in scope["include_tool_names"]
        ]

        max_messages = scope.get("max_messages", 3)

        routed_context = AgentContext(
            intent=context.intent,
            user_query=context.user_query,
            session=context.session,
            prompt_metadata=context.prompt_metadata,
            prior_messages=context.prior_messages[-max_messages:],
            retrieved_docs=scoped_docs,
            tool_outputs=scoped_tools,
            intermediate_state=context.intermediate_state,
            memory=scoped_memory,
        )
        routed_context.validate()
        return routed_context