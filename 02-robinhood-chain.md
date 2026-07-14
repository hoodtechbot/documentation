# 02 — Robinhood Chain

HoodTech launches tokens on **Robinhood Chain**, a Layer-2 network. If "Layer-2" means nothing to you, here's the short version.

---

## What a Layer-2 is, without the jargon

Ethereum is the main road. It's secure and everyone trusts it, but at busy times it's slow and the toll (gas) gets expensive. A Layer-2 is an express lane built on top of that road. It runs its own fast, cheap traffic and then periodically settles everything back down to Ethereum for security.

So you get two things at once:

- **Cheap and fast** — transactions confirm in seconds and cost a fraction of a cent.
- **Backed by Ethereum** — the L2 inherits Ethereum's security instead of inventing its own.

Robinhood Chain is one of these express lanes. It's built on the Arbitrum technology stack, uses **ETH for gas** (no weird gas token to go buy first), and it's fast enough that a launch — deploying a token, creating a pool, locking the liquidity — all happens in one quick transaction.

![Robinhood Chain block explorer](screenshots/02-chain-explorer.png)
<!-- SCREENSHOT: filename screenshots/02-chain-explorer.png — Open https://robinhoodchain.blockscout.com and screenshot the explorer homepage (recent blocks / transactions). This gives readers a visual anchor that the chain is real and live. -->

---

## Why launch here

A new token needs three things to feel legit on day one: cheap trades, instant confirmations, and a block explorer people can check. Robinhood Chain has all three.

- **Cheap trades keep your chart alive.** On expensive chains, small buyers get priced out by gas. Here a buy costs pennies, so more people actually trade — and a token with real trades looks a lot better than one with three transactions and a flat line.
- **Fast confirmations matter at launch.** The first minutes are chaos. Instant blocks mean your launch and the first buys land quickly and predictably instead of getting stuck.
- **A real explorer builds trust.** Every launch links straight to the Blockscout scanner so anyone can verify the token, the pool, and the locked liquidity themselves.

---

## The details (for the curious)

You don't need any of this to launch — the bot handles it — but here it is for the people who like to check:

| | |
|---|---|
| **Network** | Robinhood Chain (mainnet) |
| **Chain ID** | 4663 |
| **Gas token** | ETH |
| **Built on** | Arbitrum stack (Layer-2) |
| **DEX** | Uniswap V2 (canonical deployment) |
| **Explorer** | [robinhoodchain.blockscout.com](https://robinhoodchain.blockscout.com) |

Every HoodTech token pairs against **WETH** in a Uniswap V2 pool. That's the same battle-tested DEX millions of people already use — we didn't invent our own exchange, we just make launching on the real one dead simple.

---

## Getting ETH onto the chain

To launch, your bot wallet needs a little ETH **on Robinhood Chain** (not on Ethereum mainnet — they're separate lanes). You bridge or send ETH to your bot wallet address, and once it shows up, you're ready. The [bot guide](05-bot-guide.md#step-2--fund-your-wallet) walks through this.

![Wallet screen showing the funding address](screenshots/02-chain-fund-wallet.png)
<!-- SCREENSHOT: filename screenshots/02-chain-fund-wallet.png — In the bot, open 💼 Wallet and capture the screen that shows your wallet address, the ETH balance line, and the "Send ETH to the address above to fund launches" text. Blur/crop the address if it's a real funded wallet. -->

---

**Next:** [03 — Why launch here →](03-why-hoodtech.md)
