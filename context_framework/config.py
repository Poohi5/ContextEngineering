AGENT_SCOPES = {
    "product_agent": {
        "include_memory_keys": ["product_preferences", "risk_profile"],
        "include_doc_sources": ["product_catalog", "knowledge_base"],
        "include_tool_names": [],
        "max_messages": 3,
    },
    "forms_agent": {
        "include_memory_keys": ["customer_profile", "application_status"],
        "include_doc_sources": ["forms_repo", "compliance_docs"],
        "include_tool_names": ["forms_lookup"],
        "max_messages": 3,
    },
    "quick_quote_agent": {
        "include_memory_keys": ["customer_profile", "eligibility_data"],
        "include_doc_sources": ["rate_cards"],
        "include_tool_names": ["quote_api"],
        "max_messages": 3,
    },
    "book_of_business_agent": {
        "include_memory_keys": ["advisor_profile", "client_accounts"],
        "include_doc_sources": ["crm_knowledge"],
        "include_tool_names": ["crm_api"],
        "max_messages": 3,
    },
}