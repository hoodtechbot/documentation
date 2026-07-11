# 04 — Supply, fees & the lock

Every HoodTech token is built from the same blueprint. Nothing here is adjustable per-launch, and nothing is hidden. This page lays out exactly what happens to the supply, exactly how the fees split, and exactly why the liquidity can't be pulled.

If you want to check any of it yourself, everything is on-chain and viewable on the [Robinhood Chain explorer](https://robinhoodchain.blockscout.com).

---

## The supply

- **1,000,000,000 tokens.** Fixed. This is the total that will ever exist.
- **No minting.** There's no function to create more later.
- **No dev allocation.** Not one token is set aside for the team or the creator at deploy time.
- **Starting market cap: 1 ETH.** Every launch opens at the same 1 ETH valuation, so there's a level, predictable starting line.

The entire billion goes straight into the liquidity pool. Nobody starts holding a pile of tokens the rest of you don't know about.

![Token supply on the explorer](screenshots/04-fees-supply-explorer.png)
<!-- SCREENSHOT: filename screenshots/04-fees-supply-explorer.png — On the Blockscout explorer, open a launched token's page and capture the section showing Total Supply (1,000,000,000) and that the full supply sits in the pool/position. Verifiable proof, not just a claim. -->

---

## The lock — why it can't be rugged

When your token launches, all 1B tokens are placed into **one single Uniswap V3 liquidity position**, and that position is minted directly into a **locker** contract.

Here's the part that matters: **the locker has no withdrawal function.** There is no "remove liquidity," no "emergency exit," no owner override. It doesn't exist in the code. So the liquidity that backs your token is stuck in the pool permanently — available for people to trade against, but impossible for anyone to pull out and run with.

- The **creator** can't rug it.
- **HoodTech** can't rug it.
- There's no admin key that can rug it.

This isn't a locking service that "promises" to hold your LP for 6 months. It's a one-way door built into the contract. You can confirm it yourself: look up the position on the explorer and see that it's owned by the locker, and read the locker — there's no way out.

The only thing that *can* be taken out of that position is the **trading fees** it earns, which is the whole point of the next section.

---

## The fees — flat, fixed, and split down the middle

Every trade on your token's pool pays a **1% fee**. That's the standard Uniswap V3 1% fee tier — it comes from traders, and it accumulates in the locked position.

Because the protocol locker owns that single position, all the fees collect in one place, and they're split **exactly 50/50**:

| Slice | Who gets it | On every trade |
|---|---|---|
| **0.5%** | **You, the creator** | Forever. Claimable in ETH. |
| **0.5%** | HoodTech treasury | Keeps the lights on. |

So on every $1,000 of volume your token does, $10 is fee — **$5 is yours**, $5 is ours. You claim yours whenever you want, straight from the bot (see [claiming fees](07-selling-and-managing.md#claiming-your-creator-fees)).

**This split is not a setting.** It's written into the contract as a fixed constant — a hardcoded 50/50 that no one can change after the fact, not even us. The trade fee percentage isn't configurable either. Flat 1% pool fee, fixed 50/50 split, for the life of the token. What you read here is what every launch gets.

![Claiming creator fees in the bot](screenshots/04-fees-claim.png)
<!-- SCREENSHOT: filename screenshots/04-fees-claim.png — In the bot, open 🪙 My tokens, pick a token that's had some trades, and capture the card showing "Claimable now: X ETH + Y tokens" with the 💸 Collect + claim fees button. -->

---

## The launch fee

Launching costs a flat **0.0005 ETH**, paid once, at launch. It goes to the HoodTech treasury. That's the only up-front cost besides network gas (which on Robinhood Chain is a few cents).

A couple of guardrails worth knowing:

- The launch fee can be adjusted by HoodTech over time, but it's **capped in the contract at 0.01 ETH** — it can never quietly balloon past that.
- Any ETH you send **above** the launch fee during a launch isn't lost — it's used for your optional **dev buy** (your own first buy of the token, done in the same transaction). See [the dev buy](05-bot-guide.md#dev-buy--your-own-first-buy).

---

## All of it on one card

| Thing | Value | Changeable? |
|---|---|---|
| Total supply | 1,000,000,000 | No — fixed |
| Dev/team allocation | 0 | No — there isn't one |
| Starting market cap | 1 ETH | No — same for all |
| Trade fee | 1% per swap | No — fixed |
| Creator's share of fees | 0.5% of volume, forever | No — hardcoded 50/50 |
| HoodTech's share | 0.5% of volume | No — hardcoded 50/50 |
| Liquidity | Locked, no withdrawal path | No — permanent |
| Launch fee | 0.0005 ETH | Only by HoodTech, capped at 0.01 ETH |

No hidden allocations, no adjustable tax, no rug lever. That's the deal for every token, every time.

---

**Next:** [05 — The bot, step by step →](05-bot-guide.md)
