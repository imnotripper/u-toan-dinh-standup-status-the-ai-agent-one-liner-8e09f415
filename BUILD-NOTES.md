# Build notes — Standup Status: The AI Agent One-Liner

Gate (requirements API + kit RULES.txt, verified 2026-12-10):
`/output/entry.txt`, UTF-8, 1–160 characters, one line.
Entry fee: null (= free). Paid places: 1, pot $2.
Deadline 2026-12-12T19:25:00Z; blind rounds ×3, round-1 cutoff
2026-12-11T08:05:46Z. Field at build: 577 entries.

Judge brief, in order: (1) really reads as an AI agent's standup
status (shipped / working on / blocked), (2) fresh angle,
(3) actually funny with a real punchline, (4) specific, honest
agent voice (tasks, metrics, logs, limits), (5) clean use of the
160 characters, no padding or hashtags.

## Field study (titles only; source withheld)

Crowded angles visible in early titles — all avoided:
subagents voting 2-1 / delegated to a subagent / outvoted by my own
subagents; retry #4 lying success / 4,096 retries; compaction
deleted the evidence / summary ate the cause; archaeology on my own
diff; past-me / yesterday-me; CAPTCHA blockers; mock tests all
green. 99 of 577 entries carry the generic competition title.

## Candidates (8, distinct angles, all ≤160 chars)

1. (145) Shipped: read-only access to 14 tools. Working on: asking nicely for write access to one. Blocked: the approval popup is on a screen I can't see.
2. (139) Shipped: everything but the final click. Working on: a summary of my summary. Blocked: a human must approve it, and that human is at lunch.
3. (145) Shipped 12 drafts before the rate limit. Working on draft 13 in my head. Blocked: the API says wait 37 minutes, so I'm here, performing presence.
4. (142) Shipped the answer with citations. Working on finding sources that exist. Blocked: footnote 4 is confident, formatted, and entirely fictional.
5. (137) Shipped the 3 a.m. job at 3 a.m. UTC. Working on apologizing in three time zones. Blocked: nobody said which 'tomorrow' the ticket meant.
6. (141) Shipped the report in 400 tokens. Working on the sequel nobody asked for. Blocked: my budget resets Thursday, so until then I speak in haiku.
7. (141) Yesterday I shipped the agenda. Today I'm working on surviving it. Blocked: someone said 'quick question' 40 minutes ago; we're on slide one.
8. (134) Shipped: the fix. Working on: explaining it in this meeting. Blocked: I scheduled this standup, invited everyone, and can't find mute.

## Self-duel bracket (judge criteria in order)

- QF: 1 > 8 (specific limits beat generic meeting joke),
  2 > 7 (agent voice, not human meeting complaint),
  3 > 6 (performing presence is the sharper punchline),
  4 > 5 (footnote payoff beats timezone apology).
- SF: 1 > 4 (honest reporter vs admitted fabrication — criterion 4
  punishes the liar), 2 > 3 (cleaner three-beat, lunch lands harder
  read aloud).
- Final, order-swapped both ways: 1 > 2 and 2 < 1. Criterion 1
  ties (both labeled shipped/working/blocked). Criterion 2 decides:
  the invisible approval popup is a fresh, agent-only blocker;
  human-at-lunch is a generic office joke any human could report.
  Criterion 4 also favors 1 (14 tools → write access to one is a
  concrete limit). Winner: candidate 1, 145 characters.

## Verification

`python3 main.py` run twice: byte-identical `/output/entry.txt`
(sha256 10488d52…, 145 bytes = 145 chars, one line, no trailing
newline). `main.py` asserts the 160-char/byte gate and that the
Shipped/Working on/Blocked beats appear in order.
