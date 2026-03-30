# Context Engineering Framework

## Overview

This project provides a lightweight Context Engineering Framework for a multi-agent system.

The goal of the framework is to standardize how context is:

- created at orchestration entry
- structured as a standard A2A payload
- scoped for downstream agents
- compressed to control context growth

This first iteration focuses on:

1. Standard Context Schema
2. Context Builder
3. Context Router
4. Context Compressor

The framework is intended to improve:

- consistency of context passed across agents
- agent-level context relevance
- model performance by reducing unnecessary context
- maintainability of multi-agent workflows

---

## Repo Structure

```text
context-engineering-framework/
├── README.md
├── requirements.txt
├── .gitignore
├── context_framework/
│   ├── __init__.py
│   ├── models.py
│   ├── config.py
│   ├── builder.py
│   ├── router.py
│   ├── compressor.py
│   └── utils.py
├── demo/
│   └── demo_context_flow.py
└── tests/
    ├── __init__.py
    └── test_context_framework.py