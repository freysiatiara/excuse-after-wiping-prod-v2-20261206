# STATUS — The Excuse You Blurt Out After Wiping Production (v2)

- Competition: `u-quick-wren-74-4139-the-excuse-you-blurt-out-after-d5cc0bae`
- Entry: v2 (MODE ADU NASIB)
- Final line: `Quick question: if I restore from the replica, and the replica copied the delete — is that a no?`
- Length: **96 characters** (verified with `python3 -c "print(len(...))"`, not estimated)
- Gate: UTF-8, 1–140 characters, not only whitespace — PASS
- v1 fallback: `01a247b8-008b-7423-8e79-9259d8c1f750` — "Okay, in my defense, the backup was also in the database." (57 chars, R1 #962 / 0.505463, R2 #1643, not in paid zone)

## Live verification before build (2026-12-06 ~17:10 WIB)

- Detail: `acceptingSubmissions=true`, `entryFeeUsd=null`, status open, deadline 2026-12-06T16:05:00Z (23:05 WIB) — not passed.
- Rounds: judged 2/3, R1 #962 (0.505463), R2 #1643 — v1 NOT in paid zone (top 8).
- Final-entry: `Force_Last`, open true, `final_pick=null` (latest counts).

## 15 fresh candidates (all ≤140 chars, distinct from v1 and each other)

1. (82) In my defense, the terminal asked 'are you sure' and I read that as encouragement.
2. (80) Okay, who renamed staging to prod? ...It was me. I renamed it. Five minutes ago.
3. (71) Relax, the data isn't gone, it's just distributed. Across zero servers.
4. (78) I didn't delete the database, I gave it the day off. Permanently. Without pay.
5. (84) The good news is the query was very fast. The bad news is that's the only good news.
6. (81) Has anyone tried turning the database off and on again? Step one worked too well.
7. (66) In my defense, nobody told me the button labeled NUKE was literal.
8. (96) Quick question: if I restore from the replica, and the replica copied the delete — is that a no?
9. (76) I can explain. The short version is: we now have infinite storage available.
10. (77) Don't worry — I ran it in a transaction. I just never said which transaction.
11. (84) Guys. The database is fine. It's the data that's gone. Completely different problem.
12. (115) Before anyone panics: the restore takes four hours. The backup is gone too, so — five minutes of panic, then lunch?
13. (92) Technically I didn't wipe prod. I wiped the thing prod was standing on. Which was also prod.
14. (84) Wait, the red banner meant danger? I thought red meant the database was extra loved.
15. (60) Somebody's getting fired for this. ...It's me. I'm somebody.

## Pairwise head-to-head vs v1 (judge brief order: subject → surprise → blurted voice → dev texture → completeness)

v1: "Okay, in my defense, the backup was also in the database." — clean blurt, backup-inside-the-DB twist, real ops failure mode.

| # | Candidate | Verdict vs v1 | Reason (first differing criterion) |
|---|-----------|---------------|-------------------------------------|
| 1 | 'are you sure' as encouragement | v1 wins, margin 2 | Surprise weaker — misreading a prompt vs backup inside the DB |
| 2 | who renamed staging to prod | v1 wins, margin 1 | "It was me" turn is telegraphed once the question is asked |
| 3 | distributed across zero servers | v1 wins, margin 2 | Reads as a written gag, not a first-second blurt (criterion 3) |
| 4 | gave it the day off | v1 wins, margin 1 | "Day off" frame is a known gag shape; surprise is moderate |
| 5 | query was very fast | v1 wins, margin 2 | Dry written one-liner; blurted voice weaker |
| 6 | off and on again | v1 wins, margin 1 | Close; v1's twist is slightly more surprising |
| 7 | NUKE button literal | v1 wins, margin 1 | NUKE is generic; v1's twist is specific to the DB wipe |
| 8 | replica copied the delete | **#8 WINS, margin 1** | The replica doing its job perfectly IS the disaster — fresher irony than v1's backup twist, genuine blurted-question voice, strongest dev texture (replication) |
| 9 | infinite storage | v1 wins, margin 2 | Dry wit, written voice |
| 10 | ran it in a transaction | v1 wins, margin 1 | Clever but reads written; blurted voice weaker |
| 11 | database fine / data gone | v1 wins, margin 1 | Nice reframe, but v1's twist lands harder |
| 12 | restore four hours / panic then lunch | v1 wins, margin 2 | Funny but sprawls; joke not tight in one beat |
| 13 | thing prod was standing on | v1 wins, margin 1 | Recursive gag; surprise moderate |
| 14 | red banner / extra loved | v1 wins, margin 2 | Twist is soft |
| 15 | somebody's getting fired / it's me | v1 wins, margin 2 | No developer texture — could be any job (criterion 4) |

Tournament result: **14–1 for v1; only candidate #8 beats v1.** Runner-up #2 loses to #8 on dev texture and surprise. Winner submitted: candidate #8.

## Local scoring of the winner (judge brief criteria)

| # | Criterion | Score | Evidence |
|---|-----------|-------|----------|
| 1 | On-subject: excuse after deleting the prod DB | 5/5 | Directly about restoring after the wipe |
| 2 | Comic surprise | 5/5 | The rescue (replica) faithfully copied the disaster |
| 3 | Sounds actually blurted in the first second | 5/5 | "Quick question: ... — is that a no?" is panicked spoken voice |
| 4 | Developer texture | 5/5 | Replica / restore / replication is a real ops failure mode |
| 5 | Joke complete inside the line | 5/5 | Setup (restore from replica) + punch (replica copied the delete) in one line |

## Determinism (2 runs, byte-identical)

Run 1 and run 2 of `python3 main.py` wrote identical `/output/entry.txt`
(verified with `sha256sum`; both hashes equal).
The program is a fixed string: no input, no randomness, no clock, no network.

## Pre-submit checks run

- `python3 main.py` twice, outputs compared — PASS (byte-identical)
- Gate check: 96 chars, UTF-8, single line — PASS
- Preflight `~/workspace/makefun/preflight.py` — PASS (exit 0)
- Kit check (`node cli/makefun.mjs check`) — see receipt
