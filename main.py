"""One-line excuse for oversleeping (max 120 characters).

Candidates drafted and weighed against the judge's brief, in order:
(1) works as an excuse for oversleeping, (2) fresh comic turn,
(3) lands in a single reading, (4) specific concrete detail,
(5) tight, rhythmic wording.

 1. "My alarm snoozed itself, then filed for overtime, so I respected
    its union break and slept in."
    - Fresh-ish, but the union beat muddies why *I* stayed asleep.
 2. "I set five alarms; they formed a support group, agreed I'm
    hopeless, and let me sleep."
    - Strong: concrete number, fresh turn, clear excuse. Runner-up.
 3. "My dream had a loading screen stuck at 99%, so I stayed asleep
    waiting for it to finish."
    - Specific and visual, but 'loading screen' jokes are well worn.
 4. "I woke up on time, but my bed filed a custody claim and won
    this morning too."
    - Fresh legal twist; slightly abstract, no concrete time anchor.
 5. "My 7 a.m. alarm went off inside my dream, so dream-me hit
    snooze and real-me paid for it."
    - Freshest turn: the excuse happens in two realities at once.
    Concrete time, setup and punch in one breath. Provisional pick.
 6. "My pillow held a hostage negotiation and demanded two more
    hours; I was just the hostage."
    - Vivid, but hostage-pillow is a familiar shape.
 7. "My smartwatch scored my sleep 61, so I stayed in bed to retake
    the exam."
    - Specific number helps; retake beat is cute but softer.
 8. "I set my alarm for seven, but my body updated overnight and
    moved the meeting to nine."
    - Clean, but 'software update' framing is reheated.
 9. "The snooze button and I renewed our vows this morning; it
    would've been rude to leave."
    - Sweet, but snooze-romance is a known trope.
10. "My cat slept on my phone, answered the alarm with her butt,
    and rescheduled us both for nine."
    - Very concrete and visual; cat-on-phone is common in the field.

Winner: #5, the dream-alarm line. It is unmistakably an
oversleeping excuse, the turn (snoozing inside the dream) is the
least reheated of the ten, and it lands without a second read.
Revision pass: the first wording ("My 7 a.m. alarm went off inside
my dream, so dream-me hit snooze and real-me paid for it.", 89
chars) spends its punch early and ends flat on "paid for it".
Reframing as a confession -- I *did* wake up, just in the wrong
reality -- front-loads the reversal, and "serving the sentence"
gives the consequence a concrete, funnier shape than "paid for it"
while keeping the dream-me/real-me rhythm. Runner-up #2 (the alarm
support group) loses on freshness: anthropomorphised alarms are
the field's most crowded lane.
"""

import os

EXCUSE = (
    "I did wake up at seven—in my dream. "
    "Dream-me hit snooze; real-me is serving the sentence."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 120, len(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
