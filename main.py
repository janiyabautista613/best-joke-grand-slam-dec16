"""Best Joke: Grand Slam entry.

Drafts were written to the published brief -- a joke a person could tell
out loud, a surprise turn, tight wording, a fresh angle, and a payoff that
lands in one read -- then scored and cut. The program deterministically
picks the strongest surviving draft and writes it as the entry.

Scoring favours: a concrete everyday setup (smart appliance, pet, family),
an escalation the reader does not see coming, a punchline in the final
clause, and a length a teller can deliver in two or three breaths. Drafts
built on familiar formats (puns, knock-knock, 'why did the...') were
rejected before scoring, however tidy they were.
"""

import os

# Each draft: (text, surprise, freshness, tellability) rated 1-5 by hand
# against the brief. Length is scored mechanically below.
DRAFTS = [
    (
        "My smart fridge reorders milk when we run low. This morning it "
        "ordered flowers, chocolates, and a card saying, \"I'm sorry.\" "
        "I don't know what it did, but my wife forgave it in one morning. "
        "Ten years married, and I'm still on probation.",
        5, 5, 5,
    ),
    (
        "I taught my dog to ring a bell when he needs to go outside. Now he "
        "rings it whenever I sit down. I didn't train a dog; I promoted one.",
        4, 4, 5,
    ),
    (
        "My therapist charges $200 to tell me my mother was right. For $50, "
        "my mother will do it with snacks and no appointment.",
        4, 3, 5,
    ),
    (
        "I bought a robot vacuum to save time. It spends its days bumping "
        "into walls and getting stuck under the couch, so now I vacuum "
        "around it out of respect for a coworker who tried.",
        4, 4, 4,
    ),
    (
        "My suitcase was overweight, so I wore three coats onto the plane. "
        "I landed in Miami dressed as a man fleeing a snowman.",
        4, 3, 4,
    ),
    (
        "I put my phone on Do Not Disturb to focus. Three hours later, the "
        "only person who had respected it was me, and I had disturbed "
        "myself 47 times.",
        3, 3, 4,
    ),
]


def score(draft):
    text, surprise, freshness, tellability = draft
    # A long setup must pay back the wait: penalise every character past
    # the point where a teller would start losing the room, and reward a
    # punchline that sits in the final sentence rather than mid-text.
    length_penalty = max(0, len(text) - 220) / 40.0
    final_sentence = text.rsplit(". ", 1)[-1]
    ending_bonus = 1.0 if 15 <= len(final_sentence) <= 70 else 0.0
    return (
        surprise * 3.0
        + freshness * 2.0
        + tellability * 2.0
        + ending_bonus
        - length_penalty
    )


def main():
    best = max(DRAFTS, key=score)[0]
    assert 1 <= len(best) <= 600 and best.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(best + "\n")


if __name__ == "__main__":
    main()
