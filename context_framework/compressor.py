from typing import Dict, List

from context_framework.models import AgentContext, RetrievedDocument


class ContextCompressor:
    """
    Compresses context before passing to downstream agents/tools.
    """

    def compress_documents(
        self,
        docs: List[RetrievedDocument],
        max_chars: int = 500,
    ) -> List[RetrievedDocument]:
        compressed_docs = []
        for doc in docs:
            compressed_docs.append(
                RetrievedDocument(
                    doc_id=doc.doc_id,
                    source=doc.source,
                    content=doc.content[:max_chars],
                    score=doc.score,
                    metadata=doc.metadata,
                )
            )
        return compressed_docs

    def compress_messages(
        self,
        messages: List[Dict[str, str]],
        keep_last_n: int = 3,
    ) -> List[Dict[str, str]]:
        return messages[-keep_last_n:]

    def compress_context(
        self,
        context: AgentContext,
        max_doc_chars: int = 500,
        keep_last_n_messages: int = 3,
    ) -> AgentContext:
        compressed_context = AgentContext(
            intent=context.intent,
            user_query=context.user_query,
            session=context.session,
            prompt_metadata=context.prompt_metadata,
            prior_messages=self.compress_messages(
                context.prior_messages,
                keep_last_n=keep_last_n_messages,
            ),
            retrieved_docs=self.compress_documents(
                context.retrieved_docs,
                max_chars=max_doc_chars,
            ),
            tool_outputs=context.tool_outputs,
            intermediate_state=context.intermediate_state,
            memory=context.memory,
        )
        compressed_context.validate()
        return compressed_context