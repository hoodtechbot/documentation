# 07 — Selling, sweeping & fees

Launching is the start. This page covers everything after: taking profit from your bundle wallets, pulling ETH back into one place, checking what you're holding, claiming your creator fees, and what to do when a wallet runs out of gas.

---

## Selling a bundle

When it's time to take some off the table, send **`/sellbundle`**. It walks you through it, all buttons, no typing amounts:

1. **Pick the token** you want to sell.
2. **Pick the preset** whose wallets should sell.
3. **Sell all wallets, or pick one.** The list shows how much of the token each wallet is holding.
4. **Pick a percentage** — 10%, 25%, 50%, 75%, or 100% of each wallet's balance.

![Sellbundle — pick token](screenshots/07-01-sell-token.png)
<!-- SCREENSHOT: filename screenshots/07-01-sell-token.png — Send /sellbundle and capture the "Which token do you want to sell?" screen with your launched tokens as buttons. -->

![Sellbundle — pick percentage](screenshots/07-02-sell-pct.png)
<!-- SCREENSHOT: filename screenshots/07-02-sell-pct.png — Continue through preset and wallet selection, then capture the "What % of each wallet's balance to sell?" screen with the 10 / 25 / 50 / 75 / 100% buttons. -->

Each wallet sells its share back to **native ETH**, kept in that wallet. You watch the live 🔴→🟢 board as they go, and the result lists every sell transaction (tap to view on the scanner) and the total ETH you got.

![Sell result with transactions](screenshots/07-03-sell-result.png)
<!-- SCREENSHOT: filename screenshots/07-03-sell-result.png — Capture a completed sell: "✅ Sold from N wallet(s)", the "Proceeds: X ETH" line, and the list of linked sell transactions. -->

> **Slippage floor.** Your sells are protected by your slippage setting (default 15%, change it in 💼 Wallet → ⚙️ Slippage). It puts a floor under the sale so a sell can't go through at some crazy low price. If the price would move more than your tolerance, that sell reverts instead of dumping.

---

## When a wallet is "out of gas" (and how to fix it)

Selling costs a little gas, paid in ETH from the *same wallet* that's selling. If a bundle wallet holds tokens but has spent all its ETH, it can't pay for its own sell. The bot doesn't silently fail — it flags those wallets clearly with the ⛽ symbol and tells you exactly what happened.

![Sell result with out-of-gas wallets](screenshots/07-04-sell-nogas.png)
<!-- SCREENSHOT: filename screenshots/07-04-sell-nogas.png — This is the "revert / out of gas" shot the team wanted. Run a sell where at least one wallet has tokens but ~zero ETH (spend its ETH first, or sell 100% then immediately sell again). Capture the result showing the "⛽ No ETH for gas (skipped)" section listing the wallet(s) and the reason, with the ⛽ Top up gas and 🔁 Retry failed buttons. -->

The fix is two taps, right there in the result:

1. Tap **⛽ Top up gas.** The bot tops up **only** the wallets that need it, bringing each up to a small gas balance (it leaves already-funded wallets alone, so you don't waste ETH).
2. Tap **🔁 Retry failed.** It re-runs the sell for just those wallets.

![Gas top-up result](screenshots/07-05-topup.png)
<!-- SCREENSHOT: filename screenshots/07-05-topup.png — After tapping ⛽ Top up gas, capture the "✅ Funded N wallet(s) with X ETH total" result and the note to tap 🔁 Retry. -->

That's the whole recovery loop: **⛽ Top up → 🔁 Retry.** Nothing gets stuck, nothing is lost — a wallet that couldn't sell just needs a few cents of gas and another go.

---

## Sweeping ETH out

Once your wallets hold ETH (from selling, or leftover funding), you'll want it in one place. Send **`/sweepbundle`**:

1. **Pick the preset.**
2. **Pick a destination** — your **main wallet**, or **any external address** you paste in.

The bot moves the ETH out of every wallet in the preset to that one destination, leaving each wallet just enough to cover its own transfer. You get a linked list of every transfer and the total swept.

![Sweep destination choice](screenshots/07-06-sweep-dest.png)
<!-- SCREENSHOT: filename screenshots/07-06-sweep-dest.png — Send /sweepbundle, pick a preset, and capture the "Where should the ETH go?" screen with the 💼 To my main wallet and 📤 To an external address buttons. -->

![Sweep result](screenshots/07-07-sweep-result.png)
<!-- SCREENSHOT: filename screenshots/07-07-sweep-result.png — Capture a completed sweep: "✅ Swept X ETH from N wallet(s) to [address]" with the linked transfers. -->

---

## Checking your balances

Send **`/balances`** (or 💼 Wallet → 📊 All wallets) for one clean screen: the ETH in your main wallet, the ETH in every bundle wallet grouped by preset, and a grand total at the bottom. You can also tap through to see your **token holdings** for any specific launch across all your wallets.

![All wallets balance screen](screenshots/07-08-balances.png)
<!-- SCREENSHOT: filename screenshots/07-08-balances.png — Send /balances and capture the "📊 All wallets" screen: 💼 Main balance, each ⚡ preset with its wallets, and the "Total: X ETH" line at the bottom. -->

---

## Claiming your creator fees

This is the part that pays you. Every trade on your token pays that 2% fee, and **half of it is yours** — 1% of all volume, converted to ETH and accruing quietly whether you're watching or not.

Send **`/mytokens`** (or tap 🪙 My tokens). For each token you launched, you see its current **market cap** and how much you have **claimable right now** — in ETH and tokens.

![My tokens with claimable fees](screenshots/07-09-mytokens.png)
<!-- SCREENSHOT: filename screenshots/07-09-mytokens.png — Send /mytokens and capture a token card showing "Market cap: X ETH" and "Claimable now: Y ETH + Z tokens", with the 💸 Collect + claim fees and 🔎 Scanner buttons. -->

Tap **💸 Collect + claim fees** and the bot collects your accrued fee share and sends it to your main wallet.

![Fees claimed](screenshots/07-10-claim-done.png)
<!-- SCREENSHOT: filename screenshots/07-10-claim-done.png — After claiming on a token with some volume, capture the "✅ Claimed X ETH + Y tokens" confirmation. -->

Claim as often or as rarely as you like. The fees keep adding up until you collect them — there's no deadline and no way to lose them.

---

## Quick recovery cheat-sheet

| Situation | What to do |
|---|---|
| A sell says a wallet is ⛽ out of gas | Tap **⛽ Top up gas**, then **🔁 Retry failed** |
| A sell was rejected for price movement | Raise your **⚙️ Slippage** a little and retry |
| Bundle wallets underfunded before launch | Tap **💧 Fund bundle wallets** on the confirm card |
| Want your ETH back in one wallet | **`/sweepbundle`** → to main wallet |
| Not sure what you're holding | **`/balances`** |
| Ready to get paid | **`/mytokens`** → 💸 Collect + claim fees |

---

**Next:** [08 — How the engine works →](08-how-it-works.md)
