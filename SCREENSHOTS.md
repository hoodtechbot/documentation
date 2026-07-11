# Screenshot Checklist

Every image the docs expect, in the order it makes sense to capture them. Take each shot in the live bot, save it with the exact filename shown, and drop it into the `screenshots/` folder next to these docs — the placeholders in each page already point to these names, so they'll appear automatically.

**Tips before you start**
- Use a **throwaway account and throwaway wallets** for anything showing a private key. Never screenshot a key or a funded address you actually use.
- For error shots (insufficient funds, out of gas) you'll need to *deliberately* set up the condition — notes below say how.
- Turn your Telegram theme to whatever looks cleanest; keep it consistent across all shots.
- Crop to the message, not the whole phone screen, where you can.

---

## 01 — Introduction
| File | What to capture |
|---|---|
| `01-intro-start-panel.png` | `/start` welcome panel with the 4 bullets + main menu buttons. |
| `01-intro-token-live.png` | A finished launch: "🎉 [Name] ($SYM) is LIVE!" with CA, pool, and the Scanner/Tx/DexScreener links. |

## 02 — Robinhood Chain
| File | What to capture |
|---|---|
| `02-chain-explorer.png` | robinhoodchain.blockscout.com homepage (recent blocks/txs). |
| `02-chain-fund-wallet.png` | 💼 Wallet screen with address + balance + "Send ETH to fund launches" text. |

## 03 — Why launch here
| File | What to capture |
|---|---|
| `03-why-launch-simple.png` | The launch prompt asking for the token name (and/or symbol). |
| `03-why-bundles.png` | An open bundle preset showing several wallets and balances. |

## 04 — Supply, fees & the lock
| File | What to capture |
|---|---|
| `04-fees-supply-explorer.png` | Token page on Blockscout showing Total Supply = 1,000,000,000. |
| `04-fees-claim.png` | 🪙 My tokens card with "Claimable now: X ETH + Y tokens" + Collect + claim button. |

## 05 — The bot, step by step
| File | What to capture |
|---|---|
| `05-01-start-panel.png` | The `/start` panel again (the "panel up" shot). |
| `05-02-wallet-empty.png` | 💼 Wallet on a new account: "no wallet yet" + Create / Import buttons. |
| `05-03-wallet-key.png` | The one-time private-key message (spoiler key + 60s self-destruct warning). **Throwaway wallet.** |
| `05-04-wallet-funded.png` | 💼 Wallet on a funded wallet: address, balance, scanner link, menu. |
| `05-05-launch-name.png` | "Send me the token name (max 32 chars)" prompt. |
| `05-06-launch-symbol.png` | "Now the symbol (max 10 chars, e.g. HOOD)" prompt. |
| `05-07-launch-buymode.png` | "How do you want to buy at launch?" — Dev buy / Bundle / No buy. |
| `05-08-launch-devbuy.png` | Dev buy: "how much ETH do you want to buy with at launch?" prompt. |
| `05-09-launch-confirm.png` | "🚀 Confirm launch" card (mcap, supply, fee, buy mode, total needed) + LAUNCH/Cancel. |
| `05-10-launch-insufficient.png` | **Error shot.** Start a launch on a near-empty wallet so the card shows "❌ Main wallet can't cover the launch fee + gas" + 💼 Fund main wallet button. |
| `05-11-launch-live.png` | The "🎉 LIVE!" result: CA, pool, links (and dev buy line if used). |
| `05-12-wallet-menu-full.png` | Full 💼 Wallet menu: Export, Replace, Import, ⚡ Bundles, 📊 All wallets, ⚙️ Slippage, Back. |
| `05-13-slippage.png` | ⚙️ Slippage screen (current 15%, explanation, "send 0.1 to 50"). |

## 06 — Bundles
| File | What to capture |
|---|---|
| `06-01-bundles-overview.png` | `/bundle` overview: explanation + preset buttons. |
| `06-02-preset-menu.png` | An empty preset's menu: Create / Import / Rename / Back. |
| `06-03-preset-create-count.png` | "how many wallets? (1 to 20)" prompt. |
| `06-04-preset-keys.png` | The one-time key list after creating wallets. **Throwaway wallets, small count.** |
| `06-05-preset-fund.png` | 💧 Fund from main: "how much ETH to send to each wallet?" prompt. |
| `06-06-preset-fund-progress.png` | Live "💧 Sending X ETH to N wallets" progress with 🔴/🟢 dots + "N/N complete". |
| `06-07-preset-funded.png` | The preset re-opened, wallets now showing non-zero balances. |
| `06-08-bundle-amount.png` | In a launch: "how much ETH should each bundle wallet buy with?" prompt. |
| `06-09-bundle-confirm.png` | Confirm card for a bundle launch: preset name, per-wallet amount, "Wallets ready to buy: N/N" (bonus if it shows an underfunded warning + 💧 Fund bundle wallets). |
| `06-10-bundle-buying.png` | "⚡ Bundle buying · N wallets" progress board mid-run. |
| `06-11-bundle-result.png` | The LIVE message including the "⚡ Bundle: N bought … X ETH each" line. |

## 07 — Selling, sweeping & fees
| File | What to capture |
|---|---|
| `07-01-sell-token.png` | `/sellbundle` → "Which token do you want to sell?" |
| `07-02-sell-pct.png` | The "What % of each wallet's balance to sell?" (10/25/50/75/100) screen. |
| `07-03-sell-result.png` | A completed sell: "✅ Sold from N wallets", proceeds, linked sell txs. |
| `07-04-sell-nogas.png` | **The out-of-gas / revert shot.** Sell from a wallet that holds tokens but ~no ETH (spend its ETH first, or sell 100% then immediately sell again). Capture the "⛽ No ETH for gas (skipped)" section + ⛽ Top up gas / 🔁 Retry failed buttons. |
| `07-05-topup.png` | After ⛽ Top up gas: "✅ Funded N wallets with X ETH total" + retry note. |
| `07-06-sweep-dest.png` | `/sweepbundle` → "Where should the ETH go?" (main / external). |
| `07-07-sweep-result.png` | "✅ Swept X ETH from N wallets" + linked transfers. |
| `07-08-balances.png` | `/balances` "📊 All wallets": main + presets + Total. |
| `07-09-mytokens.png` | `/mytokens` card: market cap + "Claimable now" + Collect+claim / Scanner buttons. |
| `07-10-claim-done.png` | "✅ Claimed X ETH + Y tokens" after claiming on a token with volume. |

## 08 — How the engine works
No screenshots required. (Optional: a clean brand/logo image or a simple diagram of contracts ↔ bot ↔ chain if you want a header. Not needed for the text to work.)

---

### How to set up the two tricky "error" shots
- **`05-10-launch-insufficient.png`** — use a wallet with less than ~0.004 ETH and start a launch. The confirm card will refuse and show the fund button instead of LAUNCH.
- **`07-04-sell-nogas.png`** — fund a bundle wallet, buy with it, then sweep/spend its ETH down to near zero so it holds tokens but can't pay gas. Run `/sellbundle` on that wallet — it'll land in the "⛽ No ETH for gas" section with the Top up / Retry buttons. This is the exact "show the out-of-gas message" shot.
