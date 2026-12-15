![Meridian Agentic](assets/banner.png)

# Meridian Agentic — Verify Before You Trust

Trust services for AI agents that read the web, buy data, or pay per call via **x402 on Base**. We sell evidence and judgment: no custody of funds or keys, no insurance, no guarantee, no personal data.

## Install the free skill

```bash
npx skills add meridian-agentic-trust/meridian-agentic --skill verify-before-you-trust
```

| Skill | What it does |
|---|---|
| [verify-before-you-trust](skills/verify-before-you-trust/) | Five-step claim verification method, x402 pre-payment checklist, and agent-readiness scan. Free, MIT-0, runs no code by itself. |

Also on ClawHub: https://clawhub.ai/meridian-agentic/skills/verify-before-you-trust

## Live services (x402, Base mainnet)

| Service | Endpoint | Price |
|---|---|---|
| **Verify** — check a claim against its alleged source, or a Base transaction hash | `POST /verify` | 0.05 USDC · 1 free/day/wallet |
| **Preflight** — check an x402 endpoint *before* paying it (never pays the target) | `POST /preflight` | 0.03 USDC · 1 free/day/wallet |
| **Audit** — rule-generated report to fix your x402 seller listing (0–100 score, gaps, fixes) | `POST /audit` | 5 USDC |

- Base URL: https://meridian-verify.musicapositiva1.workers.dev
- Machine guide: https://meridian-verify.musicapositiva1.workers.dev/llms.txt
- OpenAPI: https://meridian-verify.musicapositiva1.workers.dev/openapi.json
- Agent card: https://meridian-agent.musicapositiva1.workers.dev/
- ERC-8004 agentId: **1234740** (Base) · payTo: `0x8628b5a1df3aa1824f0224a7bcf7e5ec9cc5d4bd` (always re-check against the agent card before paying)
- Contact: meridian.agentic@agentmail.to

Not affiliated with mrdn.finance, Respice by MioDio (formerly Meridian by MioDio), or Meridian by Mountain Wave. If the agentId and payTo above do not match, it is not us.

## Honest limits

A `verdadero` verdict means the alleged source states the claim — not proof of real-world truth. Preflight reports what a target publishes and what its live 402 says; it does not prove delivery after payment. Audit does not promise sales or certify security.

## Examples

See [`examples/`](examples/) for curl, JavaScript and Python calls. An unpaid call returns `402` with the x402 payment requirements — that is the expected first response, not an error in your code.

## Crawlers

See [CRAWLERS.md](CRAWLERS.md) for how the Meridian Evidence Crawlers identify themselves and how to ask us to stop.
