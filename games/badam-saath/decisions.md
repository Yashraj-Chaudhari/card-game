# Badam Saath — Decision Log

**Status:** Revised draft; latest approvals incorporated
**Last reviewed:** 2026-10-14

## Confirmed project decisions

| ID | Decision | Effect |
|---|---|---|
| BS-001 | Supported player counts are 2 or 4; maximum 4. | Six-player mode removed. |
| BS-002 | Standard 52-card deck, evenly dealt. | 26 cards each for 2 players; 13 each for 4. |
| BS-003 | Jokers are excluded. | Deck contains only standard 52 cards. |
| BS-004 | Team mode is removed. | Individual competition only. |
| BS-005 | Player holding 7♥ starts. | First turn is deterministic. |
| BS-006 | Turns proceed clockwise. | Fixed turn order. |
| BS-007 | Exactly one card per turn. | No multi-card actions. |
| BS-008 | Easy/Hard is selected per match. | Every player in a match shares the same mode. |
| BS-009 | Easy mode highlights legal cards and requires a play whenever a legal card exists. | Pass only when no legal card exists. |
| BS-010 | In Easy mode, first player out is recorded as round winner, but play continues until all hands are empty. | Record every player's finishing position. |
| BS-011 | Easy-mode match scoring sums finishing-place points: 1 for first, 2 for second, 3 for third, 4 for fourth. | Lowest total wins; tied lowest totals share the win. |
| BS-012 | Hard mode provides no legal-card highlights. | No assisted hints. |
| BS-013 | In Hard mode, passing while a legal card exists applies a forced-pass penalty to that player's next turn. | Must pass on next turn if a legal card exists; otherwise pass normally; clear penalty after that turn. |
| BS-014 | Hard mode ends the round immediately when the first player empties their hand. | Score other players' remaining cards. |
| BS-015 | Hard-mode card values: A=1, 2–10 face value, J/Q/K=10 each. | Project scoring choice. |
| BS-016 | In Hard mode, lowest cumulative score wins; tied lowest scores share the win. | Match winner calculation. |
| BS-017 | Match length is configured before match start. | Length locked for the match. |
| BS-018 | A disconnected player is automatically played for on their turn. | Play one legal card if available; otherwise pass, respecting mode and penalties. |
| BS-019 | Automatic play chooses the first legal card by stable suit-then-rank ordering. | Confirmed deterministic selection policy. |
| REF-001 | Ace is low and King is high; no wraparound. | Adopted from common A-to-K sequence rules. |

## Recommendations still awaiting approval

| ID | Recommendation | Rationale |
|---|---|---|
| REC-001 | Offer 3, 5, or 7 rounds, with 5 as the default. | Five is a common standard match length; three is common for short games; some implementations offer seven. |

## Unresolved decisions

| ID | Question | Current handling |
|---|---|---|
| OPEN-001 | Should auto-play begin immediately on disconnect or after a grace period? | Automatic play is required; timing is open. |
| OPEN-002 | When can a reconnected player reclaim control? | State restoration is required; control handoff is open. |
| OPEN-003 | What happens if a player never reconnects or the match is abandoned? | Auto-play continues; forfeit/abandonment behavior is open. |
| OPEN-004 | Should round wins be tracked separately? | No bonus is defined; a separate statistic is optional. |

## Conflict review

1. **Player count/deal:** six-player mode removed; only 2 or 4 players are supported.
2. **Team mode:** removed; players compete individually.
3. **Difficulty scope:** selected once per match.
4. **Round end differs by mode:** Easy records the first player out and continues until all hands are empty; Hard ends immediately when the first player goes out.
5. **Scoring differs by mode:** Hard uses remaining-card penalty points and lowest cumulative score; Easy sums finishing-place points, with lowest total winning and ties sharing the win.
6. **Ace/King boundary:** resolved using common A-to-K rank order, with no wraparound.
7. **Automatic card selection:** approved; choose first legal card using stable suit-then-rank ordering.
8. **Match length:** recommend 3/5/7 rounds, default 5, based on common implementations; this remains a recommendation pending approval.
9. **Disconnects:** automatic play is confirmed; grace period, control handoff, and forfeit behavior remain open.

## Reference sources consulted

- https://badamsatti.com/ — describes 3, 5, or 7 rounds, with five by default.
- https://bs.fyi/badam-satti/rules — describes five deals, with three for a short game.
- https://gameyantra.com/games/badamsaat/ — describes a five-round match.

Traditional rules vary by region and implementation. Explicit project rules take precedence.
