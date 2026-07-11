# 06 — Bundles

A **bundle** is a group of wallets that all buy your token at the same moment, right after it launches. Instead of one buy from one wallet, you get many buys from many wallets, fired together — so your side takes a fair position before the crowd arrives.

This is the tool that separates a launch you control from a launch you just hope goes well. It's also the thing almost no other launchpad gives normal people. Here's how to use it.

---

## The idea in one picture

- You set up a **preset** — a named group of wallets (say, 10 of them).
- You **fund** every wallet in that preset with a little ETH, in one tap.
- When you launch, you pick that preset. The instant your token is live, **all 10 wallets buy at once.**

Because they buy immediately and together, your wallets get in at the opening price before snipers and latecomers can crowd the pool. Later you can sell those wallets, top them up, or pull their ETH back out — all from the bot.

You can have up to **3 presets**, each with up to **20 wallets**. Name them whatever you like ("Main Squad", "Backup", "Degens").

---

## Step 1 — Open Bundles

From the **💼 Wallet** menu tap **⚡ Bundles**, or send **`/bundle`**. You'll see your presets and how many wallets each one holds.

![Bundle presets overview](screenshots/06-01-bundles-overview.png)
<!-- SCREENSHOT: filename screenshots/06-01-bundles-overview.png — Send /bundle. Capture the "⚡ Bundle presets" overview: the explanation text and the preset buttons (e.g. "⚡ Bundle 1 (0)"). -->

Tap a preset to open it.

---

## Step 2 — Put wallets in a preset

Inside a preset you can build its wallet list two ways:

- **✨ Create wallets** — the bot generates fresh wallets for you. It asks how many (1 to 20), makes them, and shows you all their private keys **once** (save them!).
- **📥 Import wallets** — paste private keys you already have, **one per line**, up to 20. This replaces the preset's current wallets.

![Preset menu with actions](screenshots/06-02-preset-menu.png)
<!-- SCREENSHOT: filename screenshots/06-02-preset-menu.png — Open an empty preset and capture the menu showing ✨ Create wallets, 📥 Import wallets, ✏️ Rename, and ⬅️ Presets. -->

![Creating wallets — how many](screenshots/06-03-preset-create-count.png)
<!-- SCREENSHOT: filename screenshots/06-03-preset-create-count.png — Tap ✨ Create wallets and capture the "how many wallets? (1 to 20)" prompt. -->

![Freshly created wallet keys](screenshots/06-04-preset-keys.png)
<!-- SCREENSHOT: filename screenshots/06-04-preset-keys.png — After creating (use a small number like 3 for the shot), capture the one-time key list message. Use throwaway wallets — never screenshot keys you'll actually use. -->

Other things you can do in a preset:

- **✏️ Rename** — give it a friendly name (up to 24 characters).
- **🔑 Export keys** — reveal all the preset's keys once, to back them up.
- **🗑 Clear** — empty the preset.

---

## Step 3 — Fund the wallets (one tap)

Empty wallets can't buy. Open the preset and tap **💧 Fund from main**. The bot asks how much ETH to send to **each** wallet (for example `0.03`), then sends it from your main wallet to all of them at once.

![Fund from main prompt](screenshots/06-05-preset-fund.png)
<!-- SCREENSHOT: filename screenshots/06-05-preset-fund.png — In a preset that has wallets, tap 💧 Fund from main and capture the "How much ETH to send to each wallet?" prompt. -->

As it funds, you get a **live progress board** — a row of dots that turn from 🔴 to 🟢 as each wallet is funded.

![Funding progress dots](screenshots/06-06-preset-fund-progress.png)
<!-- SCREENSHOT: filename screenshots/06-06-preset-fund-progress.png — Capture the live "💧 Sending X ETH to N wallet(s)" progress message mid-run or just after, showing the 🔴/🟢 dots and the "N/N complete" line. -->

> **What the dots mean** (you'll see these on every batch action): 🔴 working, 🟢 done, ❌ failed, ⛽ out of gas, ⚪ nothing to do / skipped.

Now the wallets hold ETH and are ready to buy.

![Preset with funded wallets](screenshots/06-07-preset-funded.png)
<!-- SCREENSHOT: filename screenshots/06-07-preset-funded.png — Re-open the preset after funding and capture the wallet list showing each wallet's address and its now non-zero ETH balance. -->

---

## Step 4 — Launch with the bundle

Start a launch as normal (`/launch` → name → symbol). At the buy-mode step, pick **⚡ Bundle**.

- If you have more than one preset with wallets, the bot asks **which preset** to use.
- Then it asks **how much ETH each wallet should buy with** (for example `0.01`).

![Bundle amount prompt](screenshots/06-08-bundle-amount.png)
<!-- SCREENSHOT: filename screenshots/06-08-bundle-amount.png — In a launch, pick ⚡ Bundle (and a preset if asked), then capture the "how much ETH should each bundle wallet buy with?" prompt. -->

The confirmation card then shows the bundle clearly: which preset, how much per wallet, and **how many wallets are actually ready to buy** versus underfunded. If some wallets are short, it tells you and offers a **💧 Fund bundle wallets** button so you can top them up before firing. Underfunded wallets are simply skipped — they don't break the launch.

![Bundle confirmation card](screenshots/06-09-bundle-confirm.png)
<!-- SCREENSHOT: filename screenshots/06-09-bundle-confirm.png — Capture the confirm card for a bundle launch showing "Buy mode: ⚡ Bundle · [preset name]", "Per wallet: X ETH", and "Wallets ready to buy: N/N". If some are underfunded, even better — it shows the warning + 💧 Fund bundle wallets button. -->

Tap **✅ LAUNCH**. The bot launches your token, then immediately fires the buys from every funded wallet — and you watch them land on the live progress board.

![Bundle buying progress](screenshots/06-10-bundle-buying.png)
<!-- SCREENSHOT: filename screenshots/06-10-bundle-buying.png — Capture the "⚡ Bundle buying · N wallet(s)" progress message with the dots turning green as the wallets buy. -->

When it's done, the LIVE message includes a bundle line — how many wallets bought, how many were skipped, how much each spent.

![Bundle launch result](screenshots/06-11-bundle-result.png)
<!-- SCREENSHOT: filename screenshots/06-11-bundle-result.png — Capture the final "🎉 LIVE!" message that includes the "⚡ Bundle: N bought ... X ETH each" line. -->

Your side is now holding, at the opening price, before the wider market got a look. That's the whole point.

---

## After the launch

Your bundle wallets now hold tokens. When you want to take profit or wind down, you've got:

- **Sell the bundle** — sell a chosen % of every wallet's holdings back to ETH.
- **Sweep the ETH out** — pull all the ETH from the wallets into one place.
- **Check balances** — see ETH and token holdings across every wallet.

All three are covered on the next page.

---

**Next:** [07 — Selling, sweeping & fees →](07-selling-and-managing.md)
