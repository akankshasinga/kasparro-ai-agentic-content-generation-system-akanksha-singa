# Agentic Product Content Automation Pipeline

## Overview

This project implements a production-style, agent-driven automation system that transforms structured product data into multiple structured, machine-readable content pages.

The system is designed for scalability, clarity, and maintainability, with clear separation of concerns and autonomous execution.

---

## Design Principles

- Agent-based architecture with single responsibility per agent
- Explicit orchestration and execution order
- Stateless, reusable logic blocks
- Declarative templates with validation
- No hidden shared state
- Deterministic JSON outputs

---

## System Architecture (High Level)

Input Product Data  
→ Internal Data Model Agent  
→ Question Generation Agent  
→ Reusable Logic Blocks  
→ Template Engine  
→ Page Assembly Agents  
→ JSON Outputs

The orchestrator controls execution and handles all side effects.

---

## Key Design Decisions

### Agent Isolation

Each agent performs exactly one role and communicates only via explicit inputs and outputs. No agent directly accesses another agent’s internal state.

### Stateless Logic Blocks

All transformation logic is implemented as stateless, reusable functions to ensure composability and reuse across templates.

### Declarative Templates

Templates declare required fields and validation rules, ensuring incorrect or incomplete data fails fast.

### Orchestrator Ownership

All execution order, validation, and file I/O are centralized in the orchestrator to keep agents pure and testable.

---

## How to Run

From the project root:

```bash
python -m core.orchestrator
```
