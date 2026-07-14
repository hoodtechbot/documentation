# 03 — Why launch here

Launching a token *should* be simple. In practice, most launchpads make you choose between three bad options: something too technical to use, something that rugs you, or something that gives whoever launches fastest an unfair edge you can't match.

HoodTech is built to fix all three. Here's the honest breakdown of what's wrong with the usual way, and what we do instead.

---

## Problem 1 — Launching is still too hard for normal people

Most launchpads are websites. To use one you need a browser wallet extension, some ETH already in it, and a working understanding of liquidity, slippage, and "approve" transactions. You click through five popups and hope you didn't misread one.

That filters out almost everyone. Plenty of people have a great idea for a token and a community ready to go — but they're not going to spend a weekend learning Uniswap mechanics just to get started.

**What we do:** the whole thing lives in Telegram, an app you already have open. No extension, no popups, no jargon. You answer two questions and tap a button.

![Launch flow: just name and symbol](screenshots/03-why-launch-simple.png)
<!-- SCREENSHOT: filename screenshots/03-why-launch-simple.png — Start a launch and capture the step where the bot asks for the token name (and/or the follow-up asking for the symbol). The point is to show launching = answering a plain question. -->

---

## Problem 2 — "Web UI only" is a hassle, not a feature

A lot of launchpads brag that everything's on their website. But a website is somewhere you have to *go*. You stop what you're doing, open a tab, reconnect your wallet, re-approve everything.

Your community already lives in Telegram. Your buyers are already in group chats. So why should launching, buying, selling, and checking your fees happen somewhere else?

**What we do:** everything is in the chat. Launch a token, manage wallets, fire buys, sell, and claim your fees — all without leaving Telegram. It's where the action already is.

---

## Problem 3 — No real supply or wallet controls

This is the big one, and it's where most launchpads just leave you stranded.

When a token launches, the opening moments decide everything. If a sniper bot grabs a huge chunk of supply in the first block, your own community ends up buying from *them* at a markup — and the launch you worked on becomes someone else's payday.

Serious launchers handle this by spreading their opening buys across several wallets so their own side gets a fair position before the crowd piles in. But on a normal launchpad you're on your own: you'd have to manually create wallets, fund each one, and somehow fire them all at the exact right moment. Miss by a few seconds and it doesn't work.

**What we do — bundles.** HoodTech has multi-wallet control built right in:

- Set up to **3 named bundle presets**, each holding up to **20 wallets**.
- Fund every wallet in a preset from your main wallet in **one tap**.
- At launch, pick a preset and **all its wallets buy at once, right after your token goes live** — so your side gets in first, together, before the chart even loads for everyone else.
- Sell them, top them up, or sweep their ETH back out — all from the same menu.

No spreadsheets of private keys. No stopwatch. It's a few taps.

![Bundle preset with wallets ready](screenshots/03-why-bundles.png)
<!-- SCREENSHOT: filename screenshots/03-why-bundles.png — Open ⚡ Bundles, then open a preset that has several wallets in it. Capture the list showing the wallets and their balances, so readers can see the multi-wallet control at a glance. -->

---

## Problem 4 — You can't trust the liquidity

The classic rug: a token launches, people buy in, and then the creator pulls all the liquidity out and vanishes. Everyone's holdings go to zero. It happens constantly, and it poisons trust for every honest launch too.

**What we do:** the supply goes into a Uniswap V2 pool that's seeded and locked at launch, and the token contract has **no path to pull liquidity out** — the only thing its code can ever do to the pool is add to it. Not the creator, not HoodTech. It can't be rugged because the code doesn't allow it — and anyone can verify that on the explorer. Full detail in [Supply, fees & the lock](04-tokenomics-and-fees.md).

---

## The short version

| The usual launchpad | HoodTech |
|---|---|
| Website + browser wallet + popups | One Telegram chat |
| You go to it | It's already where you are |
| No wallet/supply tools — you're on your own | Built-in bundles: up to 3 presets × 20 wallets |
| "Trust us" on the liquidity | Liquidity locked in code, no exit path |
| Snipers feast on the open | Launch tax starts at 20% and melts to 2% — block-zero sniping doesn't pay |
| Hidden or confusing fees | Flat 2% trade fee after launch, split 50/50, published |
| Team allocations & presales | 10M fixed supply, everyone buys the same pool |

That's the whole pitch: **the easiest way to launch fairly, with the tools the pros use, and liquidity nobody can pull.**

---

**Next:** [04 — Supply, fees & the lock →](04-tokenomics-and-fees.md)
