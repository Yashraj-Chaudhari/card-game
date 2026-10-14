# Badam Saath — Rules Specification

**Status:** Revised draft; latest approved choices incorporated
**Last reviewed:** 2026-10-14

This specification distinguishes confirmed project rules from common reference rules. The server is authoritative for game state and action validation.

## 1. Decision labels

- **[CONFIRMED — PROJECT]** Explicitly selected for this project.
- **[REFERENCE BASELINE]** A rule supported by common Badam Saath / Satti descriptions.
- **[UNRESOLVED]** Do not implement as settled until a decision is recorded.

## 2. Players, deck, and dealing

- **[CONFIRMED — PROJECT]** Supported player counts are **2 or 4**; maximum 4. Six-player mode is removed.
- **[REFERENCE BASELINE]** Use a standard 52-card deck, one of each card in the four suits.
- **[CONFIRMED — PROJECT]** Deal evenly: 26 cards each for 2 players; 13 cards each for 4 players.
- **[CONFIRMED — PROJECT]** Jokers are excluded.
- **[CONFIRMED — PROJECT]** Team mode is removed. All players compete individually; no team formation or team scoring.

## 3. Objective, sequences, and turn order

- **[CONFIRMED — PROJECT]** The player holding **7 of HEARTS** takes the first turn.
- **[REFERENCE BASELINE]** Any 7 may open its suit. Once opened, a suit is built downward from 7 toward Ace and upward from 7 toward King.
- **[CONFIRMED — PROJECT]** Turns proceed clockwise.
- **[CONFIRMED — PROJECT]** A player may play exactly one card on a turn.
- **[REFERENCE BASELINE]** A legal card must extend one endpoint of its suit by exactly one rank.
- **[REFERENCE BASELINE — ADOPTED]** Ace is low and King is high; no wraparound from Ace to King.

## 4. Difficulty selection

- **[CONFIRMED — PROJECT]** Easy/Hard is selected **per match**. Every player in a match uses the same mode; players cannot choose different modes individually.

## 5. Easy mode — custom project rules

These are custom project rules and intentionally differ from the common reference round flow.

1. The client highlights every legal card in the current player's hand.
2. If at least one legal card exists, the player must play one legal card; passing is disabled.
3. If no legal card exists, the player may pass.
4. After a pass, the turn advances clockwise.
5. When the first player empties their hand, record them as the **round winner**, but do not end the round. Continue clockwise play until every player has emptied their hand.
6. Record each player's finishing position: first out is position 1, next out is position 2, and so on.
7. **[CONFIRMED — PROJECT]** For match scoring in Easy mode, assign finishing-place points each round: 1 point for first, 2 for second, 3 for third, and 4 for fourth. Add those points across rounds. The lowest total wins; tied lowest totals share the win.
8. Do not use Hard-mode remaining-card penalties to decide the Easy-mode winner.

The server validates legal moves. Client highlights are presentation only.

## 6. Hard mode — custom project rules

These are custom project rules.

1. The client does not highlight legal cards.
2. If a player has no legal card, they pass normally and the turn advances clockwise.
3. If a player has one or more legal cards, they may play one legal card or pass.
4. Passing while at least one legal card is available applies a **one-turn forced-pass penalty** to that player.
5. On that player's next turn:
   - If they have at least one legal card, they must pass and may not play a card. The penalty is then cleared.
   - If they have no legal card, they pass normally and the penalty is cleared.
6. The forced-pass penalty belongs to the player, not the seat or the next player in turn order.
7. The round ends immediately when the first player empties their hand. Record that player as the round winner and score every other player's remaining hand at that moment. No further turns occur in that round.
8. Card penalty values: Ace = 1, 2–10 = face value, Jack = 10, Queen = 10, King = 10.
9. At match end, the player or players with the **lowest cumulative score win**. Tied lowest scores share the win.

The server records and enforces all penalties and legal actions.

## 7. Disconnect behavior — custom project rule

- **[CONFIRMED — PROJECT]** If a player disconnects during an active match, automatically play for that player when their turn arrives.
- If a legal card exists, the server plays one; otherwise it passes.
- In Easy mode, if a legal card exists, automatic play must play a card.
- In Hard mode, a pending forced-pass penalty takes precedence: automatically pass and clear the penalty on that player's next turn.
- **[CONFIRMED — PROJECT]** Select the first legal card using a stable ordering: suit order, then rank order. This makes automatic play deterministic and testable.
- Reconnection must restore authoritative state and must not erase penalties, change the current turn, or duplicate an action.
- **[UNRESOLVED]** Whether automatic play begins immediately or after a grace period, when a reconnected player regains control, and how abandonment/forfeit works.

## 8. Match length and match scoring

### Match length

- **[RECOMMENDATION]** Offer **3, 5, or 7 rounds**, with **5 rounds as the default**.
- Five rounds is a common standard match length in published implementations; three is commonly used for a short game, and some versions also offer seven.
- Three rounds suits a short/casual session. Five rounds is the recommended default balance. Seven rounds supports a longer session.
- Match length must be selected before the match starts and cannot change midway through a match.
- These are recommended product settings, not a universal rule of the traditional game.

### Hard mode

- Score each player's remaining hand at the moment the first player empties their hand.
- Card values: A=1, 2–10 face value, J/Q/K=10 each.
- Add round penalties to each player's cumulative total.
- After the configured number of rounds, the lowest cumulative score wins; tied lowest totals share the win.
- No round-win bonus is defined.

### Easy mode

- First player out is recorded as round winner, but the round continues until all hands are empty.
- Record finishing positions.
- Add each player's finishing-place points across rounds (1 for first, 2 for second, 3 for third, 4 for fourth). The lowest total wins; tied lowest totals share the win.
- This finishing-place system is a custom project rule, not traditional card-penalty scoring.

## 9. Reference rules versus project rules

| Topic | Common reference baseline | Current project rule |
|---|---|---|
| Players | Variants differ; four players is common | 2 or 4 only; maximum 4 |
| Deck | Standard 52-card deck, no jokers | 52 cards, jokers excluded |
| Teams | Individual competition in common descriptions | No team mode |
| Opening | 7 of heart's starts | 7 of heart's starts |
| Suit sequences | Build from 7 down to Ace and up to King | Adopted; no wraparound |
| Turn | One card extending a suit endpoint | Exactly one card per turn |
| Pass | Usually only when no legal card exists | Easy: same; Hard: custom optional pass with penalty |
| Round end | First player out ends the round | Easy: continue until all are out; Hard: end immediately |
| Scoring | Often remaining-card penalties; values vary by variant | Hard uses card penalties; Easy uses finishing-place points |
| Match length | Five rounds is common; short games may use three; some versions offer seven | Recommend 3/5/7 options, default 5 |
| Disconnect | Implementation-dependent | Automatically play for disconnected player using approved stable order |

Reference sources consulted for match-length recommendation:
- https://badamsatti.com/ — describes 3, 5, or 7 rounds, with five by default.
- https://bs.fyi/badam-satti/rules — describes five deals, with three for a short game.
- https://gameyantra.com/games/badamsaat/ — describes a five-round match.

Traditional rules vary by region and implementation; project-specific choices take precedence.

## 10. Acceptance checks

1. Reject player counts other than 2 or 4.
2. Deal all 52 cards evenly and exclude jokers.
3. Start with the holder of 7♥; advance turns clockwise.
4. Only a 7 can open a suit; thereafter only an adjacent endpoint card is legal.
5. Ace is low, King high, and there is no wraparound.
6. Accept at most one card per turn.
7. Difficulty is one setting per match.
8. Easy mode highlights legal cards and blocks passing if any legal card exists.
9. Easy mode records finishing positions and continues until all players empty their hands.
10. Easy-mode match scoring sums finishing-place points; lowest total wins, ties share the win.
11. Hard mode hides legal-card hints; passing with a legal card applies a forced-pass penalty to the same player on their next turn.
12. Hard mode ends the round immediately when the first player goes out.
13. Hard-mode scoring and lowest-cumulative-score winner calculation follow the rules above.
14. Disconnected players are handled automatically on their turns, using the first legal card by stable suit-then-rank ordering where a play is allowed.
15. Match-length options are recommended as 3, 5, or 7, default 5.
16. Team play is not available.
