# Architecture Overview

## Flow
1. Risk Controls fetched from ServiceNow
2. Supporting documents loaded
3. Text embedded into Vector DB
4. Agent retrieves relevant context
5. LLM generates Markdown evidence

## Design Patterns
- Agent + RAG
- Router per control domain
- Validator before final output