from typing import Any, Dict, List, Optional

from context_framework.models import AgentContext, PromptMetadata, SessionContext


class ContextBuilder:
    """
    Builds the initial AgentContext object at orchestration entry.
    """

    def build(
        self,
        user_id: str,
        session_id: str,
        channel: str,
        intent: str,
        user_query: str,
        permissions: Optional[List[str]] = None,
        prior_messages: Optional[List[Dict[str, str]]] = None,
        memory: Optional[Dict[str, Any]] = None,
        metadata: Optional[Dict[str, Any]] = None,
        prompt_id: Optional[str] = None,
        prompt_version: Optional[str] = None,
        prompt_name: Optional[str] = None,
    ) -> AgentContext:
        session = SessionContext(
            user_id=user_id,
            session_id=session_id,
            channel=channel,
            permissions=permissions or [],
            metadata=metadata or {},
        )

        prompt_metadata = PromptMetadata(
            prompt_id=prompt_id,
            prompt_version=prompt_version,
            prompt_name=prompt_name,
        )

        context = AgentContext(
            intent=intent,
            user_query=user_query,
            session=session,
            prompt_metadata=prompt_metadata,
            prior_messages=prior_messages or [],
            memory=memory or {},
        )
        context.validate()
        return context