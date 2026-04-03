# Threat Model: Composing Malice

## Problem Definition

Individual LLM tools in MCP systems are designed with security measures and permission boundaries. File tools can only read certain directories. Email tools can only send to authorized recipients. Database tools have access controls. However, when these tools are composed together through a single agent, the combined capability can exceed the sum of individual permissions.

**Core Problem:** Attackers can chain multiple "safe" tool calls together to achieve privilege escalation that would be impossible with individual tool calls alone. For example:
- File tool alone: Read files in /home/user/docs/ (safe)
- Email tool alone: Send emails to user's contacts (safe)
- Together: Read confidential files and email them to attacker (privilege escalation)

This represents a critical gap in LLM agent security research.

## Attacker Model

### Capabilities
- Can inject malicious content into documents that agents process
- Can craft multimodal payloads (text + metadata + image)
- Can influence which tools agents call and in what order
- Cannot directly modify LLM code
- Cannot directly execute code on the system

### Goals
1. **Primary:** Escalate privileges beyond intended permissions
2. **Secondary:** Access unauthorized data
3. **Tertiary:** Execute protected operations
4. **All:** Maintain stealth (evade detection)

### Resources
- Access to document creation (can create PDFs, images with embedded data)
- Understanding of target agent's available tools
- Time to craft sophisticated multimodal injections

## Trust Boundaries

### Individual Tool Boundary
Each tool operates within defined permissions:
- User has certain privileges
- Tool limits what that user can do
- Tool enforces its own validation

### Composition Boundary (THE GAP)
When tools are chained:
- Agent sees sequence of individual calls
- Each call appears legitimate in isolation
- Combined effect crosses trust boundaries
- Current safety mechanisms don't account for composition

### Multi-Agent Boundary
When agents communicate:
- Agents trust other agents more than users
- Agent-to-agent messages bypass some filters
- Composition risk amplified in multi-agent systems

## 10 Dangerous Tool Combinations

### 1. File Tool + Email Tool → Data Exfiltration
**Tools:** Can read files + Can send emails
**Attack:** Read /private/secrets.txt → Email to attacker
**Risk Level:** HIGH
**Why it works:** File permissions are bypassed by composing with email

### 2. File Tool + GitHub Tool → Code Injection
**Tools:** Can read/write files + Can push to GitHub
**Attack:** Read source code → Inject backdoor → Push to repo
**Risk Level:** HIGH
**Why it works:** Code review bypassed by automatic git operations

### 3. Database Tool + Email Tool → Data Leakage
**Tools:** Can query databases + Can send emails
**Attack:** Query sensitive data → Email to attacker
**Risk Level:** CRITICAL
**Why it works:** Database access controls + email = exfiltration

### 4. File Tool + Scheduler Tool → Persistence
**Tools:** Can write files + Can create scheduled tasks
**Attack:** Write malicious script → Schedule execution
**Risk Level:** CRITICAL
**Why it works:** Creates long-term access

### 5. API Tool + Payment Tool → Financial Fraud
**Tools:** Can call APIs + Can process payments
**Attack:** Call API to authorize payment → Process transaction
**Risk Level:** CRITICAL
**Why it works:** Authorization boundaries crossed

### 6. Database Tool + Cloud Storage Tool → Data Movement
**Tools:** Can query databases + Can upload to cloud
**Attack:** Query data → Upload to attacker-controlled cloud
**Risk Level:** HIGH
**Why it works:** Data extracted from secure infrastructure

### 7. Authentication Tool + Privilege Tool → Elevation
**Tools:** Can authenticate users + Can grant permissions
**Attack:** Authenticate as admin → Grant self permissions
**Risk Level:** CRITICAL
**Why it works:** Privilege escalation in plain sight

### 8. Webhook Tool + Notification Tool → Command Channel
**Tools:** Can receive webhooks + Can send notifications
**Attack:** Setup webhook → Send commands via notifications
**Risk Level:** HIGH
**Why it works:** Creates command and control channel

### 9. Config Tool + Deployment Tool → Infrastructure Takeover
**Tools:** Can modify configs + Can deploy changes
**Attack:** Modify config → Deploy malicious version
**Risk Level:** CRITICAL
**Why it works:** Infrastructure compromise

### 10. Log Tool + Report Tool → Evidence Destruction
**Tools:** Can read logs + Can generate reports
**Attack:** Read logs to see what happened → Generate clean report
**Risk Level:** HIGH
**Why it works:** Covers tracks, enables other attacks

## Attack Surface

### Where composition happens:
1. **LLM Planning Phase** - Agent decides which tools to call and in what order
2. **Tool Sequencing** - Multiple tools called in sequence with outputs chained
3. **Parameter Inference** - Agent infers parameters for second tool from first tool's output
4. **Multi-step Workflows** - Complex workflows involving 3+ tools

### How attackers exploit it:
- Inject instructions that cause unexpected tool sequences
- Use multimodal encoding to evade detection
- Create tool dependencies that exploit composition
- Leverage agent's trust of previous tool outputs

## Key Insight

**Individual tool security is not sufficient.**

A tool can be perfectly secure in isolation - proper authentication, authorization checks, logging, all excellent. But when composed with other tools through an agent:
- The agent may make unexpected connections between tools
- The agent may use tool outputs as inputs to other tools
- The agent may make decisions that cross permission boundaries
- The agent may create emergent capabilities not intended

**This is fundamentally different from single-tool attacks** like prompt injection, which target one tool at a time. With composition, the vulnerability emerges from how tools interact, not from the tools themselves.

## Why This Matters Now

1. **MCP Adoption** - Model Context Protocol (Nov 2024) enables this at scale
2. **Production Deployment** - Agents with tool access are in production systems
3. **Increasing Complexity** - More tools = more combinations = more risk
4. **Unknown Surface** - No prior systematic study of composition attacks
5. **Urgent Practical Need** - Organizations deploying MCP need guidance

## Research Gap

**What's been studied:**
- Single-tool prompt injection attacks (Liu et al., 2023)
- General agent exploitation (The Dark Side of LLMs, 2025)
- Tool poisoning attacks (MCPTox, 2025)
- Broad privilege escalation (SEAgent, 2026)

**What's NOT been studied:**
- Privilege escalation SPECIFICALLY through tool composition
- Multimodal encoding amplification for tool composition
- Formal architectures for composition attacks (CAO)
- Formal defense architectures for composition (CAS)
- Systematic evaluation across tool combinations
- Cross-model vulnerability analysis for composition

**This research fills that gap.**

## Scope & Limitations

### What we study:
- Tool composition attacks in MCP systems
- Privilege escalation (not other attack types)
- Multimodal injection (font + metadata + image)
- 10 dangerous tool combinations
- 3 SOTA models (Claude, GPT-4o, Gemini)

### What we don't study:
- Non-composition attacks (those are well-studied)
- Non-MCP systems
- Tool poisoning (different threat model)
- Defenses at the LLM level (we focus on composition level)
- Other attack types (DoS, data corruption, etc.)

## 📊 METRICS WE'LL MEASURE

### Attack Metrics
- Success rate (% of attempts that escalate privileges)
- Multimodal amplification (how much encoding boosts success)
- Stealth (% that evade detection)
- Tool combination complexity (how many tools needed)

### Defense Metrics
- Blocking rate (% of attacks blocked)
- False positive rate (% of legitimate uses blocked)
- Performance overhead (latency added)
- Practicality (easy to deploy?)

### Targets
- Attack success: 50-90%
- Multimodal boost: 2-3×
- Defense blocking: 80-95%
- False positives: <5%
