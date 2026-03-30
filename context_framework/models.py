from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


@dataclass
class SessionContext:
    user_id: str
    session_id: str
    channel: str
    permissions: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class PromptMetadata:
    prompt_id: Optional[str] = None
    prompt_version: Optional[str] = None
    prompt_name: Optional[str] = None


@dataclass
class RetrievedDocument:
    doc_id: str
    source: str
    content: str
    score: Optional[float] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class ToolResponse:
    tool_name: str
    output: Dict[str, Any]
    success: bool = True
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class AgentContext:
    intent: str
    user_query: str
    session: SessionContext
    prompt_metadata: PromptMetadata = field(default_factory=PromptMetadata)
    prior_messages: List[Dict[str, str]] = field(default_factory=list)
    retrieved_docs: List[RetrievedDocument] = field(default_factory=list)
    tool_outputs: List[ToolResponse] = field(default_factory=list)
    intermediate_state: Dict[str, Any] = field(default_factory=dict)
    memory: Dict[str, Any] = field(default_factory=dict)

    def validate(self) -> None:
        if not self.intent:
            raise ValueError("intent is required")
        if not self.user_query:
            raise ValueError("user_query is required")
        if not self.session.user_id:
            raise ValueError("session.user_id is required")
        if not self.session.session_id:
            raise ValueError("session.session_id is required")
        if not self.session.channel:
            raise ValueError("session.channel is required")