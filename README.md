# Indian Card Game Hub

A multiplayer hub for traditional Indian card games, beginning with **Badam Saath** and intended to expand to Savkar Bhikar, Mendikot, and Gulam Chor.

## Current phase

**Phase 1 — rules and specifications.** The Badam Saath documents reflect confirmed project choices and distinguish the remaining match-length recommendation from locked rules.

## Badam Saath at a glance

- **Players:** 2 or 4 only; maximum 4.
- **Deck:** standard 52 cards; jokers excluded; evenly dealt.
- **Teams:** no team mode; players compete individually.
- **First turn:** player holding 7 of heart's.
- **Turn order:** clockwise; one card per turn.
- **Card sequence:** Ace low, King high, no wraparound.
- **Difficulty:** Easy/Hard is selected per match.
- **Easy mode:** highlight legal cards; must play if able; record the first player out as round winner, then continue until all hands are empty and record finishing positions.
- **Easy-mode match scoring:** add finishing-place points across rounds (1 for first, 2 for second, 3 for third, 4 for fourth); lowest total wins, tied lowest totals share the win.
- **Hard mode:** no legal-card hints; passing despite having a legal card creates a forced-pass penalty for that player's next turn; the round ends when the first player goes out.
- **Hard-mode scoring:** A=1, 2–10 face value, J/Q/K=10; lowest cumulative score wins, tied lowest scores share the win.
- **Disconnects:** automatically play for the disconnected player on their turn. Choose the first legal card using stable suit-then-rank ordering when a play is allowed.

## Recommended match length

**Recommended default: 5 rounds**, with selectable lengths of **3, 5, or 7 rounds**. Five rounds is a common standard match length in published implementations; three is common for short games, and some versions also offer seven. These are recommended product settings, not universal traditional rules. Lock the selected length before the match starts.

## Documents

- [`games/badam-saath/rules.md`](games/badam-saath/rules.md) — full rules and mode-specific round flow.
- [`games/badam-saath/edge-cases.md`](games/badam-saath/edge-cases.md) — expected behavior for invalid actions, penalties, disconnects, scoring, and round completion.
- [`games/badam-saath/decisions.md`](games/badam-saath/decisions.md) — canonical decisions, recommendation, and remaining open questions.

## Remaining decisions

- Decide disconnect grace period, reconnect control handoff, and abandonment/forfeit behavior.
- Decide whether to track round wins separately; no bonus is currently specified.

## Architecture direction

The project plan proposes a Python rules engine and FastAPI/WebSockets server, followed later by a Unity 2D C# client. PostgreSQL and Redis are later-phase options. The server remains authoritative for card legality, turn order, penalties, round completion, and scoring.

## Working agreement

Resolve conflicts before implementation. Record choices in `decisions.md`; reflect them in `rules.md` and `edge-cases.md`; update this README last. Do not overwrite unrelated local work.
