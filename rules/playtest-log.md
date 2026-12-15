# Playtest log (task 0.6)

Play 12 turns by hand with [formulas.md](formulas.md) and write one row per turn. Turns 1–6 in week 6, 7–12 in week 7. The bot's engine tests (task 1.5) will replay these rows, so keep the numbers exact.

**Turn 0** is the starting state from [numbers.csv](numbers.csv). Tax rate starts at normal.

| Turn | Season | Year | Decrees (max 3) | Event | Grain | Treasury | Goods | Wine & Oil | People | Loyalty | Favour | Army | Tax rate | Notes: fun? did the cycle bite? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | — | AD 30 | — | — | 6 | 3000 | 40 | 10 | 4000 | 55 | 60 | 150 | normal | Start |
| 1 | Spring | AD 30 | | | | | | | | | | | | |
| 2 | Summer | AD 30 | | | | | | | | | | | | |
| 3 | Autumn | AD 30 | | | | | | | | | | | | |
| 4 | Winter | AD 30 | | | | | | | | | | | | |
| 5 | Spring | AD 31 | | | | | | | | | | | | |
| 6 | Summer | AD 31 | | | | | | | | | | | | |
| 7 | Autumn | AD 31 | | | | | | | | | | | | |
| 8 | Winter | AD 31 | | | | | | | | | | | | |
| 9 | Spring | AD 32 | | | | | | | | | | | | |
| 10 | Summer | AD 32 | | | | | | | | | | | | |
| 11 | Autumn | AD 32 | | | | | | | | | | | | |
| 12 | Winter | AD 32 | | | | | | | | | | | | |

## Buildings in progress

| Building | Ordered (turn) | Finishes (turn) | Producing from |
|---|---|---|---|
| | | | |

## Tuning notes

Write here what you changed in the rules and why, e.g. "Turn 6: tribute too harsh, lowered 3,000 → 2,500 denarii".

-

## Playtest, 15 December 2026 (Telegram, phone, rules v59)

Played by the owner on the Telegram build. Findings and what was done (details in changelogs/2026-12-15.md):

| Finding | Done |
|---|---|
| After a card, left at the bottom of the page; unclear to scroll back up to the next card | The next card scrolls into view; cards not in play shrink on a phone |
| Call to the village militia easy to miss | Asked in a dialog after "To arms", and highlighted on the battlefield |
| Unit control poor; wants finger drag-and-drop and the best places lit | Drag or tap-tap, bigger blocks on a phone, best places lit (hill for archers, behind the brook for cohorts) |
| Cohorts keep melting; refilling stays at 2, then 1 cohort | Refill now fills to whole cohorts; slingers and archers bought after a battle now join |
| Planting olives always "no free plot"; cannot plough | Scribe offers "Clear new fields"; understands plough/refill |
| The scribe only says "it cannot be done" | It says why and offers what can be done instead |
| Three dice do not fit the screen | Smaller dice, one screen |
| After a battle the battlefield stays open; after a convoy the sea is not shown | Each season starts on the town map; a new convoy opens the sea map and shows the ship |

