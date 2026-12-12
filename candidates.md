# Candidates: One Line for 2027 — Bitcoin and AI Agents

Round 1 brainstorm. Each line ≤200 chars (count in parentheses; len() on the UTF-8 string, Python).
Angle noted before each. Confidence wording kept honest — the judge penalizes hype and double-sided hedging.

## 1. Agents holding BTC (176)
> By Dec 2027 at least one AI agent will verifiably hold 10+ BTC in a public wallet — and people will still argue over whether it was truly autonomous. I'd put it near even odds.

Note: Verifiable threshold (10+ BTC, public wallet) plus a memorable human twist; "near even odds" is honest since agent-held wallets already exist but true autonomy is contestable.

## 2. Agent-to-agent payments at scale (185)
> Agent-to-agent Lightning payments will be real but tiny in 2027: live deployments handling thousands of tx/day, not millions. Plumbing ships for sure; demand is the bet. ~60% confident.

Note: Anti-hype positioning with a concrete order of magnitude; "plumbing vs demand" is the real thought. Strong because it's checkable either way.

## 3. Agents paying for APIs / x402 (186)
> HTTP status 402 stops being a joke: by end of 2027 at least one top-200 website charges AI agents sats over Lightning per API request. Even odds — standard exists, usage is the question.

Note: Geeks recognize 402 instantly ("Payment Required", never used); sharp hook, clear threshold (top-200 site), honest coin-flip odds.

## 4. Counter-hype / share of activity (194)
> Through all of 2027, transactions initiated by autonomous AI agents stay under 1% of Bitcoin activity; 'agents paying agents' stays mostly demo-ware. I'm ~70% confident — the gap is real demand.

Note: Boldest contrarian call; "under 1% of Bitcoin activity" is checkable-ish, and the 70% confidence makes it a real bet, not cynicism. Judge criterion 4 (real thought) is its strength.

## 5. Custody and security first (191)
> 2027's agent-crypto story is custody, not payments: a major agent framework ships a TEE/MPC wallet standard for agent-held BTC before any agent-payment protocol hits real scale. Likely, ~65%.

Note: Sequencing claim — security precedes payments — is genuinely non-obvious and falsifiable; "before any... hits scale" is the checkable ordering.

## 6. Agents as market participants (197)
> AI trading agents hit double-digit shares of BTC perpetual volume on major exchanges during 2027, while on-chain 'agent wallets' stay a rounding error. CEXs feel them first; I'd bet modestly, ~60%.

Note: Double claim with tension (derivatives hot, on-chain cold); both halves checkable via exchange reports and chain analytics.

## 7. Mining and energy (186)
> AI datacenters outbid miners for power: Bitcoin hashrate grows under 30% in 2027 and at least one listed miner publicly leases a site to a GPU cloud. Direction near-certain, timing ~60%.

Note: Concrete numbers (under 30% hashrate growth) + a vivid event (miner leases site to GPU cloud — already begun in 2025-26, so a plausible completion); two independent checkable pieces.

## 8. Regulation triggered by agents (189)
> By end of 2027 the US or EU issues formal guidance specifically on AI agents holding or spending BTC — written after one headline incident, not before. Slightly better than coin flip, ~55%.

Note: "Reactive, not proactive" is the thought; regulator-agnostic (US or EU) and incident-contingency wording keep it honest. Harder to verify "after an incident."

## 9. Prediction markets run by agents (184)
> AI agents on crypto prediction markets beat the median human trader by mid-2027, yet hold under 5% of platform volume — sharp minds, shallow wallets. I'm ~65% confident in both halves.

Note: Two thresholds (beat median by mid-2027, under 5% volume) and a quotable closer ("sharp minds, shallow wallets"). Polymarket already has bot activity, so it's early-evidence-based.

## 10. First agent retail purchase (196)
> Before July 2027 an AI agent makes one documented legal retail purchase, paying itself over Lightning in sats — tiny, but the first real 'agent buys a thing' moment. I'd only put ~40% on the date.

Note: Memorable event framing ("first agent buys a thing"), honest low confidence on the deadline; weakest checkability of the batch.

---

## Decision

**Chosen: #3 (the 402 line).**

Why: it's plainly on both subjects (AI agents paying *in BTC/Lightning* for web resources); the claim is crisp and checkable (a top-200 website per-request sats paywall by end of 2027); the 402 in-joke makes it memorable; and "even odds" is honest — the x402 standard shipped in 2025 with early adopters, so this is a genuine forecast of adoption, not promotion or dismissal. It threads "bold checkable" without hype.

Runner-up: #4 (counter-hype) — boldest thesis, but "transactions initiated by autonomous agents" is genuinely hard to measure, which weakens provability.

---

## Round 2: Judge-check and ranking

**Is "top-200 website" measurable enough?** Yes, but "website" was dead weight — trimmed to "top-200 site." Any public web-rank list (Tranco, Umbrella, Cloudflare Radar) yields a defensible top-200, and "charges sats per API request" is directly verifiable by hitting the endpoint. This stays the most checkable of the ten.

**Is "even odds" plainly honest?** Yes. x402 shipped in 2025 with a handful of early adopters; whether it reaches *any* top-200 site by end of 2027 is a real coin flip. Stating "even odds" outright reads as honest calibration, not hype or hedging.

**Sharper closer in fewer chars?** "Standard exists, usage is the question" (46) → "the standard shipped; the demand hasn't" (40): parallel, past/present punch, and it frames the forecast as "the demand is the part I'm predicting." Adopted.

**Re-ranking vs #4 and #9:**
- **#4 (counter-hype, <1% of activity):** boldest thesis and likely right, but "transactions initiated by autonomous agents" has no measurement convention — a judge can't cleanly score it. Loses on provability.
- **#9 (prediction markets):** quotable closer, but "beat the median human trader" needs platform data that is only semi-public, and it's a double claim (two chances to be half-wrong).
- **#3 (402 line):** single binary event, public measurability, honest 50/50, built-in meme. Keeps the crown.

Final wording: "by the end of 2027" (the added "the" is worth 4 chars for grammar). New count 189.

---

## Round 3: Final polish

- Removed the `[written to ...]` debug print; main.py prints only the line.
- Grammar pass: "by end of 2027" → "by the end of 2027" (185 → 189 chars). No other changes — the line reads clean and the closer lands.
- Verified by importing main.py and checking `main.LINE`: 189 chars, zero newlines (single line), UTF-8, ≤200. Done.
