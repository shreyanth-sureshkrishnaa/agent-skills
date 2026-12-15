---
name: ahmia-recon
description: Passive dark web threat-intel triage using pyahmia (Ahmia.fi index of Tor hidden services). Use when the user wants leads on onion sites tied to a brand, domain, leak, malware family, ransomware group, or keyword, or asks to "search the dark web", "find onion sites about X", or build pivots for an investigation. Search-index metadata only; never visits onion pages.
---

# darkweb-osint

Passive recon over the Ahmia index. Output is **leads for a human analyst**, not verdicts.

## Hard rules
1. **Index-only.** Never fetch, curl, or browse any `.onion` URL, and never log in to, register on, or interact with any hidden service. Everything comes from Ahmia's cached titles/descriptions.
2. **Child-exploitation material:** never surface, summarize, or pivot on it. The script drops matches automatically; if anything slips through, stop, don't repeat it, and point the user to reporting channels (NCMEC/IWF; in India, cybercrime.gov.in).
3. **Defensive/research framing only:** brand monitoring, leak exposure, threat actor tracking, journalism, academic study. Decline requests to locate illegal goods/services to obtain them, or to target a private individual.
4. Don't over-query Ahmia: batch queries in one invocation (script sleeps 3s between them), reuse cache, keep it to a handful of queries per task.

## Setup (once)
This skill directory is a uv project (`pyproject.toml` + `uv.lock`, pyahmia pinned). From the skill directory:
`uv sync`
If `uv` is missing: `pip install uv` (or `curl -LsSf https://astral.sh/uv/install.sh | sh` locally). Starting from scratch instead: `uv init --bare && uv add pyahmia`. Never use bare `pip install` or `python` here; always go through `uv run`.
Needs outbound access to `ahmia.fi`. If the sandbox blocks it (HTTP 403 from proxy), tell the user to allow the host or run the script locally. Don't try workarounds. `--tor` needs a local Tor daemon on 9050/9051; use only if the user has one.

## Workflow
1. **Scope.** Pin down the target: brand/domain/org names, product names, employee-email domains, malware/group names, leaked-data keywords. If vague, ask one question.
2. **Expand queries** (3–8): exact name, domain, domain without TLD, common misspellings, `<name> leak`, `<name> database`, `<name> login`, `<name> ransomware`, group aliases. Quote nothing exotic; Ahmia is a plain keyword engine.
3. **Run:**
   `uv run python scripts/ahmia_intel.py "q1" "q2" "q3" --period month --out /tmp/ahmia.json`
   Use `--period day|week|month` for recent activity, `all` for baseline.
4. **Read the JSON.** Hosts are deduped; `score` rises with matches across multiple queries. Fields: `categories` (regex heuristics), `pivots` (emails, BTC/XMR addresses, PGP hint, other onions mentioned), `paths`, `last_seen`.
5. **Report** (see below). Then suggest next-step pivots.

## Report format
- **Bottom line:** 2–3 sentences: anything credible, anything noisy.
- **Top leads** (≤10): `host` · title · category · last seen · why it matters. Defang URLs: `abc...xyz[.]onion`.
- **Pivots to explore:** extracted emails/wallets → check on-chain explorers, breach datasets, WHOIS/passive DNS for related clearnet domains; linked onions → rerun as queries; actor names → ransomware trackers (ransomware.live, ecrime.ch), vendor threat reports.
- **Caveats:** Ahmia is a small, filtered, lagging index. Absence of results is not absence of exposure. Descriptions can be SEO bait, scams, or honeypots. Categories are keyword guesses.
- **Suggested follow-ups:** commercial threat-intel feeds for verified access, takedown/IR contacts, legal review before any direct engagement.

## Don't
- Don't claim a site "is" authentic, active, or belongs to a named group without corroboration.
- Don't quote leaked personal data from descriptions; summarize and redact.
- Don't present heuristic categories or scores as confidence.