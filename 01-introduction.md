# 01 — What is HoodTech

HoodTech is a token launcher on Robinhood Chain with **two front doors**: a **Telegram bot** ([@HoodTechBot](https://t.me/HoodTechBot)) and the **HoodFUN web launchpad** ([fun.hood.tech](https://fun.hood.tech)). Either way you answer a couple of questions (name, symbol, image), tap launch, and it deploys a real token with a live, tradeable pool. The whole thing takes about a minute.

No app to install, no seed phrase to scribble down before you can do anything. Prefer chat? Use the bot. Prefer a browser with a live trading board and charts? Use HoodFUN. And here's the part that ties it together: on both, **half of every trade fee is paid to $HOT holders in ETH** — so the whole community earns from every launch. ([The $HOT fee share →](10-hot-community.md))

![The HoodTech start panel](screenshots/01-intro-start-panel.png)
<!-- SCREENSHOT: filename screenshots/01-intro-start-panel.png — Open @HoodTechBot and send /start. Capture the full welcome panel: the "Welcome to HoodTech" header, the four bullet points (10M supply / liquidity locked / you earn half the 2% fee / launch fee 0.0005 ETH), and the main menu buttons underneath. This is the money shot for the whole doc. -->

---

## What you actually get

Every token that comes out of HoodTech is built the same way, on purpose. No surprises, no hidden switches:

- **10,000,000 fixed supply.** Minted once at deploy. No minting more later, no secret dev allocation sitting in a wallet.
- **A sniper shield, then a flat 2% fee.** Trades in the first ~30 minutes pay a launch tax that starts at 20% and melts down to 2% — that's what makes block-zero sniper bots pointless. After that it's a flat 2% on buys and sells, locked.
- **No rug levers.** No blacklist, no max wallet, no transfer delay, and the fee code physically can't block a sell — no honeypot, ever. The tax is hard-capped at 10% in the contract itself.
- **Liquidity locked.** The supply goes into a Uniswap V2 pool that's seeded and locked at launch, and the token's code has no path to pull liquidity out. Nobody can rug it — not even us. (More on exactly how in [Supply, fees & the lock](04-tokenomics-and-fees.md).)
- **Everyone earns on every trade.** The fee splits 50/50 — **half is the creator's**, forever, in ETH; **half goes to $HOT holders** in ETH. Launch a coin and you earn from it; hold $HOT and you earn from the whole board. That's the community model. ([more →](10-hot-community.md))

The launch itself costs **0.0005 ETH** plus gas. Robinhood Chain gas is cheap, so a full launch is a few cents.

---

## Who it's for

**First-time launchers.** You've got an idea and a name. You don't want to learn Uniswap, tick spacing, or how to lock liquidity. Type, tap, live.

**People who want a fair start.** No presale, no team tokens, no wallet that quietly holds 20% of supply waiting to dump. Everyone including the creator buys from the same pool at the same price.

**Anyone who's been rugged before.** The liquidity is locked, the contract can't honeypot, and snipers get taxed out of the first blocks. That's not a promise in a Telegram post — it's how the contract is built. See [the lock](04-tokenomics-and-fees.md#the-lock-why-it-cant-be-rugged).

---

## The three-step version

1. **Make a wallet** inside the bot (or import one you already have).
2. **Fund it** with a little ETH on Robinhood Chain.
3. **Launch.** Name, symbol, tap. Your token is live and trading.

That's the whole thing. The next pages go deeper — the chain, the fee split, and a full walkthrough of the bot — but if you only remember one thing: *say less, launch more.*

![A freshly launched token confirmation](screenshots/01-intro-token-live.png)
<!-- SCREENSHOT: filename screenshots/01-intro-token-live.png — Complete a test launch and capture the "🎉 [Name] ($SYMBOL) is LIVE!" message showing the contract address (CA), pool address, and the Scanner / Launch tx / DexScreener links. Use a fun throwaway name so it looks real. -->

---

**Next:** [02 — Robinhood Chain →](02-robinhood-chain.md)
