# Badam Saath — Edge Cases and Expected Behavior

**Status:** Revised draft; approved automatic-play and Easy scoring rules incorporated
**Last reviewed:** 2026-10-14

## 1. Setup

| Case | Expected behavior | Status |
|---|---|---|
| 2 players | Deal 26 cards each | Confirmed |
| 4 players | Deal 13 cards each | Confirmed |
| 3, 5, or 6 players | Reject setup; only 2 or 4 supported | Confirmed |
| Joker found in deck | Reject/remove before dealing; game deck must contain 52 standard cards | Confirmed |
| Team mode requested | Disable team setup; individual play only | Confirmed |
| Missing/duplicate card | Reject invalid deck before starting | Engineering safeguard |
| 7 of heart's not assigned | Reject deal; do not start | Engineering safeguard |

## 2. Legal moves

| Case | Expected behavior |
|---|---|
| Non-7 attempts to open a suit | Reject |
| 7 opens an unopened suit | Accept if in player's hand and it is their turn |
| Card does not extend a suit endpoint | Reject |
| Card not in player's hand | Reject |
| Multiple cards submitted in one action | Reject; one card per turn |
| Out-of-turn action | Reject |
| Multiple legal cards available | Player chooses one; automatic selection uses stable suit-then-rank ordering |
| Ace/King boundary | Ace low, King high, no wraparound |
| Client hints disagree with server | Server state is authoritative |

## 3. Easy mode

| Case | Expected behavior |
|---|---|
| One or more legal cards exist | Must play one; pass is rejected |
| No legal card exists | Pass is allowed |
| First player empties hand | Record as round winner; round continues |
| Another player empties hand | Record their finishing position and continue |
| Last remaining player empties hand | Close round; store all finishing positions |
| Player attempts to play after emptying hand | Reject |
| All players have emptied hands | Round is complete |
| Match ends after configured rounds | Sum finishing-place points (1, 2, 3, 4); lowest total wins, ties share the win |

## 4. Hard mode

| Case | Expected behavior |
|---|---|
| No legal card, no pending penalty | Pass normally |
| Legal card available and player plays | Accept one legal card |
| Legal card available and player passes | Accept pass and apply forced-pass penalty for that player's next turn |
| Penalized player has a legal card next turn | Require pass; clear penalty after the turn |
| Penalized player has no legal card next turn | Allow normal pass; clear penalty after the turn |
| Penalized player is disconnected | Automatic turn resolution must honor the penalty |
| First player empties hand | End round immediately; score all other remaining hands |
| Action arrives after round ended | Reject |
| Round score event arrives twice | Apply scores once only |

## 5. Disconnections and automatic play

| Case | Expected behavior | Status |
|---|---|---|
| Disconnected player has a legal card in Easy mode | Automatically play the first legal card in stable suit-then-rank order; do not pass | Confirmed |
| Disconnected player has no legal card in Easy mode | Automatically pass | Confirmed |
| Disconnected player has a legal card in Hard mode, no penalty | Automatically play the first legal card in stable suit-then-rank order | Confirmed |
| Disconnected player has no legal card in Hard mode | Automatically pass | Confirmed |
| Disconnected player has a forced-pass penalty | Automatically pass and clear penalty on that turn | Confirmed |
| Reconnection | Restore authoritative state; do not duplicate a move or erase a penalty | Engineering requirement |
| Auto-play timing/reclaiming control | Grace period and reconnect control handoff remain unresolved | Unresolved |
| Player never reconnects | Automatic play continues; forfeit/abandonment policy remains unresolved | Partially confirmed |

## 6. Match length

**Recommendation:** Offer 3, 5, or 7 rounds, with 5 preselected by default. Five rounds is a common standard length, three is commonly used for a short game, and some implementations offer seven. Select the length before play and lock it for that match.

- 3 rounds: short session.
- 5 rounds: recommended standard default.
- 7 rounds: longer session.

These are recommended product settings, not a universal rule of Badam Saath.

## 7. Scoring

| Case | Expected behavior |
|---|---|
| Hard-mode remaining hand has A, 10, J, Q, K | Score 41 |
| Hard-mode remaining hand has 2, 3, 4 | Score 9 |
| Hard-mode match ends with unique lowest cumulative total | That player wins |
| Hard-mode match ends with tied lowest totals | All tied lowest-score players share the win |
| Easy-mode player finishes first | Record round winner and position 1 |
| Easy-mode players finish later | Record positions in the order they empty their hands |
| Easy-mode match scoring | Sum finishing-place points (1 for first, 2 for second, 3 for third, 4 for fourth); lowest wins, ties share win |
| Round-winner bonus requested | No separate bonus defined |

## 8. Remaining product questions

1. Approve recommended match lengths 3/5/7 with default 5.
2. Decide auto-play grace period and reconnect control handoff.
3. Define match abandonment/forfeit behavior.
4. Decide whether to track round wins as a separate statistic; no bonus is currently defined.
