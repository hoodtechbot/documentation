# 01 — What is HoodTech

HoodTech is a token launcher that lives inside Telegram. You message a bot, answer two questions (name and symbol), and it deploys a real ERC-20 token with a live, tradeable pool on Robinhood Chain. The whole thing takes about a minute.

There's no app to install, no seed phrase to scribble down before you can do anything, and no browser wallet to fight with. If you can send a Telegram message, you can launch a token.

![The HoodTech start panel](screenshots/01-intro-start-panel.png)
<!-- SCREENSHOT: filename screenshots/01-intro-start-panel.png — Open @HoodTechBot and send /start. Capture the full welcome panel: the "Welcome to HoodTech" header, the four bullet points (1B supply / liquidity locked forever / you earn 0.5% / launch fee 0.0005 ETH), and the main menu buttons underneath. This is the money shot for the whole doc. -->

---

## What you actually get

Every token that comes out of HoodTech is built the same way, on purpose. No surprises, no hidden switches:

- **1,000,000,000 fixed supply.** That's it. No minting more later, no secret dev allocation sitting in a wallet.
- **Zero tax.** Buys and sells aren't taxed by the token itself.
- **Zero owner powers.** Once it's live, nobody can pause it, blacklist you, or change the rules. There's no "owner" holding the keys.
- **Liquidity locked forever.** The entire supply goes straight into a locked liquidity pool that has no withdrawal path. Nobody can pull the rug — not even us. (More on exactly how in [Supply, fees & the lock](04-tokenomics-and-fees.md).)
- **You earn on every trade.** Every swap pays a 1% fee. Half of that — 0.5% of all trading volume — is yours, forever, claimable in ETH.

The launch itself costs **0.0005 ETH** plus gas. Robinhood Chain gas is cheap, so a full launch is a few cents.

---

## Who it's for

**First-time launchers.** You've got an idea and a name. You don't want to learn Uniswap, tick spacing, or how to lock liquidity. Type, tap, live.

**People who want a fair start.** No presale, no team tokens, no wallet that quietly holds 20% of supply waiting to dump. Everyone including the creator buys from the same pool at the same price.

**Anyone who's been rugged before.** The liquidity is locked with no exit. That's not a promise in a Telegram post — it's how the contract is built. See [the lock](04-tokenomics-and-fees.md#the-lock-why-it-cant-be-rugged).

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
