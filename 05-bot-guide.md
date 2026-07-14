# 05 — The bot, step by step

This is the full walkthrough, from opening the bot to a live token. Nothing here is complicated — it's a chat that asks you a couple of questions. Follow along in order and you'll have launched by the end.

Bot: **[@HoodTechBot](https://t.me/HoodTechBot)**

> Everything to do with your wallet and launches happens in a **direct message** with the bot, never in a group. If you try a wallet action in a group, the bot will politely tell you to DM it instead.

---

## Step 1 — Open the bot with `/start`

Send **`/start`** to the bot. Up comes the main panel: a quick summary of what you get, and the main menu buttons.

![The /start panel](screenshots/05-01-start-panel.png)
<!-- SCREENSHOT: filename screenshots/05-01-start-panel.png — Send /start. Capture the "📟 Welcome to HoodTech" panel with the four bullets and the four menu buttons (🚀 Launch a token, 💼 Wallet, 🪙 My tokens, ❓ How it works). This is the "/start gets the panel up" shot. -->

The four buttons are your whole world:

- **🚀 Launch a token** — start a new launch.
- **💼 Wallet** — your main wallet: create, import, export, fund, plus bundles and settings.
- **🪙 My tokens** — every token you've launched, its market cap, and your fees to claim.
- **❓ How it works** — the built-in help, same info as these docs but shorter.

You can also type commands directly any time: `/launch`, `/wallet`, `/bundle`, `/mytokens`, `/help`, and a few more listed at the end.

---

## Step 2 — Fund your wallet

Before you can launch you need a wallet with a little ETH in it. Tap **💼 Wallet**.

If you don't have one yet, you'll see **✨ Create wallet** and **📥 Import wallet (PK)**.

![Empty wallet menu](screenshots/05-02-wallet-empty.png)
<!-- SCREENSHOT: filename screenshots/05-02-wallet-empty.png — On a brand-new account, tap 💼 Wallet. Capture the "You don't have a wallet yet" screen with the ✨ Create wallet and 📥 Import wallet buttons. -->

### Create a fresh wallet

Tap **✨ Create wallet**. The bot makes a brand-new wallet for you and shows your **private key once**, in a hidden (tap-to-reveal) message that **auto-deletes after 60 seconds**.

![Private key shown once](screenshots/05-03-wallet-key.png)
<!-- SCREENSHOT: filename screenshots/05-03-wallet-key.png — After creating a wallet, capture the private-key message (the blurred/spoiler key with the "Save it somewhere safe NOW. This message self-destructs in 60 seconds" warning). Do NOT show a real key you use — make a throwaway wallet for this shot. -->

> **Save that key.** Copy it into a password manager or somewhere safe *right now*, before it disappears. It's your only way to recover this wallet if you ever need it outside the bot.

### Or import a wallet you already have

Prefer to use an existing wallet? Tap **📥 Import wallet (PK)** and paste its private key (starts with `0x`, 64 characters). The bot reads it and **deletes your message immediately** so the key doesn't sit in the chat history.

### Now send it ETH

Your Wallet screen shows your address and your balance. Send some ETH **on Robinhood Chain** to that address. Tap the address to copy it.

![Funded wallet screen](screenshots/05-04-wallet-funded.png)
<!-- SCREENSHOT: filename screenshots/05-04-wallet-funded.png — Open 💼 Wallet on a funded wallet. Capture the address (tap-to-copy), the "Balance: X ETH" line, the "View on Robinhood scanner" link, and the wallet menu buttons below. -->

A launch costs 0.0005 ETH plus gas, so even a small amount is enough to get going. If you plan to do a dev buy or a bundle, add a bit more to cover those buys.

---

## Step 3 — Launch a token

Tap **🚀 Launch a token** (or send `/launch`).

### 3a. Name it

The bot asks for the **token name** (up to 32 characters). Type it and send.

![Bot asking for the name](screenshots/05-05-launch-name.png)
<!-- SCREENSHOT: filename screenshots/05-05-launch-name.png — Start a launch and capture the "Send me the token name (max 32 chars)" prompt. -->

### 3b. Give it a symbol

Next it asks for the **symbol** — the short ticker, up to 10 letters/numbers, like `HOOD`. Type it and send.

![Bot asking for the symbol](screenshots/05-06-launch-symbol.png)
<!-- SCREENSHOT: filename screenshots/05-06-launch-symbol.png — Capture the "Now the symbol (max 10 chars, e.g. HOOD)" prompt, ideally right after you've sent a name so both messages are visible. -->

### 3c. Choose how you want to buy at launch

Now the bot asks how you want to open. Three choices:

- **💸 Dev buy** — one buy from *your* main wallet, done in the *same transaction* as the launch. You're the first buyer, guaranteed.
- **⚡ Bundle** — a whole group of your wallets buys at once, right after the token goes live. This is the multi-wallet play — full details on the [Bundles page](06-bundles-guide.md).
- **🚫 No buy** — just launch it, no opening buy.

![Buy-mode choice](screenshots/05-07-launch-buymode.png)
<!-- SCREENSHOT: filename screenshots/05-07-launch-buymode.png — Capture the "How do you want to buy at launch?" screen with the 💸 Dev buy / ⚡ Bundle / 🚫 No buy buttons and the short explanation of each. -->

You can also tap **✏️ Name** or **✏️ Symbol** here to fix a typo before going further.

#### Dev buy — your own first buy

If you pick **💸 Dev buy**, the bot asks how much ETH to buy with. Send an amount (for example `0.001`). This ETH is swapped for your token *inside the launch transaction*, so no one can slip in ahead of you. The tokens land in your main wallet.

![Dev buy amount prompt](screenshots/05-08-launch-devbuy.png)
<!-- SCREENSHOT: filename screenshots/05-08-launch-devbuy.png — Pick 💸 Dev buy and capture the "how much ETH do you want to buy with at launch?" prompt. -->

### 3d. Check the confirmation card and launch

Whatever you picked, the bot shows a **confirmation card** with everything laid out: name, symbol, the 1 ETH starting market cap, the 10M supply, the 2% trade fee (half of it to you), the launch fee, your buy details, and the total ETH you need versus what you have.

![Launch confirmation card](screenshots/05-09-launch-confirm.png)
<!-- SCREENSHOT: filename screenshots/05-09-launch-confirm.png — Capture the "🚀 Confirm launch" card showing the name/symbol, "Starting mcap: 1 ETH · Supply: 10M", "Trade fee: 2% (half to you forever)", the launch fee, buy mode line, and the "Total needed / you have" line, with the ✅ LAUNCH and ❌ Cancel buttons. -->

If your wallet is short on ETH, the card tells you plainly — "Main wallet can't cover the launch fee + gas" — and gives you a **💼 Fund main wallet** button instead of the launch button. Top it up, then come back.

![Insufficient funds warning](screenshots/05-10-launch-insufficient.png)
<!-- SCREENSHOT: filename screenshots/05-10-launch-insufficient.png — To capture this, start a launch on a wallet with too little ETH (e.g. near-empty). The card ends with "❌ Main wallet can't cover the launch fee + gas" and shows the 💼 Fund main wallet button. This is a useful "what an error looks like" shot. -->

When everything's good, tap **✅ LAUNCH**. The bot works through it — deploy the token, create the pool, lock the liquidity, and do your dev buy if you asked for one — and posts the result.

### 3e. You're live

Up comes the **"🎉 [Name] ($SYMBOL) is LIVE!"** message with:

- Your **contract address (CA)** — tap to copy, this is what you share.
- The **pool address**.
- If you did a dev buy, how many tokens you got.
- Links to the **Scanner**, the **launch transaction**, and **DexScreener**.

![Token is live](screenshots/05-11-launch-live.png)
<!-- SCREENSHOT: filename screenshots/05-11-launch-live.png — Capture the full "🎉 LIVE!" message: the CA, the pool, (a dev buy line if you did one), and the Scanner / Launch tx / DexScreener links. -->

That's it. Your token is trading. Share the CA and let the hood eat.

---

## The Wallet menu, one more time

For reference, here's everything the **💼 Wallet** menu holds once you have a wallet:

- **🔑 Export private key** — reveals your key once (auto-deletes in 60s).
- **♻️ Replace wallet** — swap in a brand-new wallet. Type `REPLACE` to confirm. **Export the old key first if it holds funds** — the old key is removed from the bot.
- **📥 Import wallet (PK)** — bring in an existing wallet.
- **⚡ Bundles** — your bundle presets (see [next page](06-bundles-guide.md)).
- **📊 All wallets** — one screen with the ETH in your main wallet and every bundle wallet, plus a grand total.
- **⚙️ Slippage** — your sell-side safety setting (default 15%). It puts a floor under bundle sells so a sale can't dump to near-zero. Send a number from 0.1 to 50.

![Full wallet menu](screenshots/05-12-wallet-menu-full.png)
<!-- SCREENSHOT: filename screenshots/05-12-wallet-menu-full.png — Open 💼 Wallet on a funded account and capture the full menu with all buttons: Export, Replace, Import, ⚡ Bundles, 📊 All wallets, ⚙️ Slippage, Back. -->

![Slippage setting](screenshots/05-13-slippage.png)
<!-- SCREENSHOT: filename screenshots/05-13-slippage.png — Tap ⚙️ Slippage and capture the explanation screen ("Current: 15%... sets the min-out floor on bundle sells... send a new value, e.g. 15, allowed 0.1 to 50"). -->

---

## All the commands

| Command | What it does |
|---|---|
| `/start` | Open the main menu |
| `/launch` | Start a new token launch |
| `/wallet` | Your main wallet (create / import / export / slippage) |
| `/bundle` | Your bundle presets |
| `/sellbundle` | Sell a % of your bundle wallets' tokens |
| `/sweepbundle` | Move bundle wallets' ETH into one wallet |
| `/balances` | ETH across all your wallets |
| `/mytokens` | Your launches, market caps, and fee claims |
| `/help` | The built-in how-it-works |

---

**Next:** [06 — Bundles →](06-bundles-guide.md)
