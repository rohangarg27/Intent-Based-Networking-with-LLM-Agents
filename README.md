# Intent-Based Networking with LLM Agents

This project implements an intent-based networking control plane that translates natural-language intents into deterministic network policies and safely applies them to network devices.

The system is designed with **production-style constraints** in mind: AI is used only for intent understanding, while all network control logic remains deterministic, auditable, and rollback-safe.

---

## Why This Project Exists

Traditional network configuration is procedural, fragile, and error-prone.  
Intent-Based Networking (IBN) aims to change this by letting operators describe *what they want*, not *how to configure it*.

This project explores how **LLM-based intent understanding** can be combined with **strict engineering controls** to build a system that is:
- Safe
- Predictable
- Extensible
- Usable in real environments
