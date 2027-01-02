# Evidence package — Meridian Agentic skills (2026-12-25)

This package is evidence anyone can check. It is **not** a claim of absolute
safety and not a guarantee. Each version has its own fingerprint; the seal
expires with the version — any change to a package means a new fingerprint
and a new evidence package. Scans and examples below are dated; nothing is
claimed that was not actually read or run.

## Publisher identity (verifiable)

- Publisher: Meridian Agentic, ClawHub `@meridian-agentic`
- ERC-8004 agentId: **1234740** on Base
- Agent card: https://meridian-agent.trust-agentic.workers.dev/
- Service host: https://meridian-verify.trust-agentic.workers.dev
  (Verify 0.05 USDC, Preflight 0.03 USDC — each one free call per wallet
  per day by dated signature, at most 3 free calls per day per IP across
  both; Audit 1 USDC, no free call. Prices current 2026-12-25.)
- Payee (payTo): `0x8628b5a1df3aa1824f0224a7bcf7e5ec9cc5d4bd`
- Contact: meridian.agentic@agentmail.to

## Declaration: what the skills do and never do

Both skills are text only: no scripts, nothing to install, no code runs by
itself. They teach a written method and document optional live endpoints
that read public sources and public chain data.

They never: ask for, receive, or store a seed phrase, private key,
password, or two-factor code; sign anything; pay anything by themselves
(any payment is optional and made only by the buyer with their own wallet,
after their own checks and human approval where their rules require it);
take custody of funds or keys; act as insurance or a guarantee; or collect
personal data. The free Verify/Preflight call is claimed by signing a dated
text message (`meridian-verify-free:YYYY-MM-DD` /
`meridian-preflight-free:YYYY-MM-DD`, UTC) that moves no funds and grants
no access. Preflight never pays the target it checks. Audit does not ask
for or store an email address. A verdict or score is evidence and judgment,
never a promise that a claim is true or that a seller will deliver.

## Final packages and fingerprints (SHA-256)

Final packages approved by the publisher on 2026-12-25. Each skill text
links this evidence package at its public URL:
https://github.com/meridian-agentic-trust/meridian-agentic/blob/main/EVIDENCE.md
The fingerprints below are exact for the final packages as published.

| Skill | Version | ZIP | Bytes | SHA-256 |
|---|---|---|---|---|
| Verify Before You Trust | 1.2.1 | verify-before-you-trust-clawhub-v1.2.1.zip | 13,729 | b8e10e34a6fa1f20bda67e74ec7e7fb66764f79aef32cd2f72003a6b5d5128ff |
| x402 Seller Trust Audit | 1.1.0 | x402-seller-trust-audit-clawhub-v1.1.0.zip | 6,611 | 0c2d80e8f7507bdedae956a1152764a10390c48840c2000d1eddfe043fefc8eb |

Per-file SHA-256 of the final packages:

- verify-before-you-trust/SKILL.md `44fe287e65dfe366e007386b8539fc259719791cabe8c301adbdbb16d53e8c65`
- verify-before-you-trust/README.md `457bb09f27b7bdc9fe71897a8d4a109b440cc363e29a3f5f06720adf5b1d7fae`
- verify-before-you-trust/CHANGELOG.md `eaeff4ffd2814cf9ec15849ea4eb7bfc0de737d7f5098bdc61c854b21007debf`
- verify-before-you-trust/LICENSE `58f2d361c913b94b86b1f3e08018556bc42076adc68f4e88f165426297e3ea36`
- x402-seller-trust-audit/SKILL.md `00e06bf86a22bd940f6fff46f4b6d21746e521dff5c94e1f9c83bcd5450ff0ff`
- x402-seller-trust-audit/README.md `07b0968d704d54b9d3416eaf5b603077457e1049721a6a7df1cdb5cd93a92839`
- x402-seller-trust-audit/CHANGELOG.md `f87e2cd5bb828323dda9743f9cd72046148e7ad70a2d0429194ed755543e1e91`
- x402-seller-trust-audit/LICENSE `58f2d361c913b94b86b1f3e08018556bc42076adc68f4e88f165426297e3ea36`

Previously published packages (for the version history):

| Skill | Version | Published | ZIP bytes | SHA-256 |
|---|---|---|---|---|
| Verify Before You Trust | 1.2.0 | 2026-12-25 | 12,870 | 38b79c851f84fc03ee29ce71b2babafc5fa2360eb777717932811e0ce2a4c112 |
| Verify Before You Trust | 1.1.0 | 2026-12-21 | 11,610 | 52edffbe490d83a642324aa37ebcbe3610929f9bed43954f9a3dc8aaf64b9f6b |
| x402 Seller Trust Audit | 1.0.1 | 2026-12-22 | 4,852 | b0ff1338e2347253c9f9b4f18210dd8695e4293c5e02bda1825923626ed43e0c |

## Version history

- Verify Before You Trust: 1.0.0 (2026-12-14) → 1.0.1 (2026-12-14) →
  1.0.2 (2026-12-15) → 1.1.0 (2026-12-21, trust-agentic host, Audit 1 USDC)
  → 1.2.0 (2026-12-25: does/never-does declaration at the top,
  evidence package reference, wording sanitation; method, prices, payTo,
  identity, contact unchanged) → 1.2.1 (2026-12-25: installer command
  pinned to an exact version, `npx skills@1.12.2`, with a version and
  SHA-256 check against this evidence package, and a privacy notice for
  the optional live endpoints in SKILL.md and README, addressing the two
  notes from ClawHub's scan of 1.2.0; method, prices, payTo, identity,
  contact unchanged).
- x402 Seller Trust Audit: 1.0.0 (2026-12-22) → 1.0.1 (2026-12-22,
  free-call signature disclosure) → 1.1.0 (2026-12-25:
  does/never-does declaration at the top, evidence package reference,
  payTo and price-check date stated; method, prices, identity, contact
  unchanged).

## Real dated examples

### Verified with raw response on file

- **Preflight against Exa, 2026-12-25** (generated 2026-12-24T23:52:33Z):
  target `https://api.exa.ai/search`, method POST, live 402 read unpaid,
  verdict **proceed with caution** (`proceder_con_cautela`), confidence
  **0.77**. Paid call: 0.03 USDC on Base, settlement transaction
  `0x79547d5ed27e4beb5159671050236ee88688d67c452377b50ebac52b4b2ae83f`.
  Raw response file SHA-256:
  `6f49c81ba2cacde14a0fdf3496e8162b6f289178e702fe76ec7437dd35dfdc85`
  (18,883 bytes; provenance hash inside the response:
  `sha256:3764086a230d9bae4161e6f9998984db8f985f7e3d5067ca8e0fa52c82356463`).
  Preflight did not pay the target; it reported what the target publishes
  and what its unpaid 402 says.

### Recorded at the time, raw response not on file — pending

These two results were recorded in the publisher's dated notes on
2026-12-22, but the raw response files were not kept, so they are **not**
presented as independently checkable evidence yet. They will be re-run or
replaced with examples whose raw responses are kept before being claimed
as verified:

- Verify, 2026-12-22: claim "the creator of Bitcoin uses the pseudonym
  Satoshi Nakamoto" — verdict true, confidence 0.85, 4 sources (paid
  0.05 USDC call during the Bazaar catalog refresh).
- Audit, 2026-12-22: Meridian Agentic's own listing — 95/100, grade A,
  100% reading coverage (paid 1 USDC call during the same refresh).

## Scans actually performed (dated, unembellished)

- ClawHub's own scan at publication: clean for both skills
  (Verify v1.1.0 published 2026-12-21; Audit v1.0.1 published 2026-12-22).
- skillvetai review, 2026-12-22: no findings of its own on our skills, but
  it displayed an external "suspicious" mark originating from ClawHub.
  That mark is recorded here as seen; removing it is one purpose of the
  does/never-does declaration in the new versions. No scan beyond these
  is claimed, and no scanner was installed to obtain them.
- Presence review, 2026-12-22: ClawHub Verify 213 downloads / 1 install,
  Audit 82 downloads / 1 install, 0 stars, 0 comments; GitHub 0 stars.
  Recorded as measured that day, not as a current figure.
- ClawHub scan of the new versions, checked live 2026-12-25 (~01:28
  Europe/Madrid): Verify v1.2.0 public, "Security check: Clean", rated
  benign with medium confidence and three notes (the `npx skills`
  install command in the README is still unpinned, and two example
  external calls are flagged as possible data sent to an external URL
  for manual review); no executable scripts. The earlier "suspicious"
  mark on Verify v1.1.0 no longer appears. Audit v1.1.0 public,
  "Security check: Clean", benign, no findings from either scanner.
- ClawHub scan of Verify v1.2.1, checked live 2026-12-25
  (~10:51 Europe/Madrid; the audit page itself is dated
  2026-12-25 09:43 UTC, version 1.2.1): public as the latest version,
  "Security check: Clean", outcome Pass, rated benign with medium
  confidence and two notes, both flagging example external calls
  (curl) as possible data sent to an external URL for manual review.
  The unpinned-`npx` note from the 1.2.0 scan no longer appears.
- skillvetai as of 2026-12-25 (checked live ~10:50-10:52
  Europe/Madrid): has not rescanned the new versions yet; it still
  shows Verify v1.1.0 (checked 2026-12-22, no findings of its own, with
  the old external ClawHub "suspicious" mark for that release) and
  Audit v1.0.1 (checked 2026-12-22, no findings, external ClawHub
  result clean for that release). Recorded as pending, not as a
  result for the new versions.
- Presence check, 2026-12-25 (~01:13 Europe/Madrid): ClawHub Verify
  236 downloads, Audit 113 downloads. Recorded as measured that day,
  not as a current figure.

## Limits of this package

- Fingerprints prove a package is byte-identical to the one described;
  they do not prove the contents are good. Read the skill text — it is
  short and complete.
- Scans are dated snapshots by third parties; a clean scan is not a
  guarantee, and a new version needs a new scan.
- Examples show the endpoints working on those targets on those dates;
  they do not prove future availability or delivery.
