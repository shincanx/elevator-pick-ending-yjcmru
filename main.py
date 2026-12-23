#!/usr/bin/env python3
"""
Pick an Ending -- an elevator explains why it stopped.

I am not a room, exactly, but everyone treats me like one
when the doors close and the little floor numbers light up.
People lower their voices in here as if steel could forget.
Steel remembers every rehearsal, every held breath, every
almost-goodbye that got taken back at the next ding.

The couple from 4B ride me like a stage with bad lighting.
They do not look at the buttons; they look through them.
Twice this week they have practised ending it in my cabin,
once going down for groceries they never bought, and once
coming up with takeout cooling between their shoes.

A rehearsal is a strange thing to witness from the walls.
The words arrive polished, then crack on the second try.
She says the line about needing space, and the shaft gives
her four square feet of it, humming. He answers too fast,
like a man who has memorised both parts of the argument.

I have carried wedding dresses, divorce papers in envelopes,
a cake shaped like a briefcase, and a dog in a raincoat.
Nothing slows a building down like two people deciding
whether their shared life still fits inside a shared ride.
Even my cables seem to listen, swaying a fraction wider.

So yes, I parked between floors. Call it a mechanical pause
if the super asks. Call it mercy if you have ever been
trapped in a small metal box while strangers narrate the
end of their love at conversational volume, twice, with
notes. I needed them to choose a version and commit.

That is the joke's engine, really: the elevator is not
broken, it is editorial. It refuses to deliver anyone to
a lobby until the scene resolves. The punchline waits in
the second half, after the setup sounds like gossip, and
then the machine itself becomes the tired friend saying,
enough drafts -- pick an ending, any ending, and press go.

There is affection in that refusal, I think. A lift that
stops between floors is giving them the one thing their
apartment cannot: a pause with no furniture to hide behind,
no kitchen to retreat to, just buttons for everywhere else
and a mirror polished by a thousand strangers' glances.

When they finally laughed, the laugh sounded surprised,
the good kind, the kind that ruins a rehearsed breakup.
I resumed, a little smug for a box on cables. Floors
ticked past like page numbers turning in a script nobody
needed anymore. Whatever they chose, they chose it
together, out loud, in front of the only witness who
never repeats gossip to the lobby -- which is more than
my doors usually get to hear, and exactly enough.
"""

import os


# The entry text is deliberately short: one line, one voice,
# one small act of mechanical protest. Everything before the
# comma is the evidence; everything after it is the verdict.
# "Rehearsed" does the heavy lifting in the first half,
# because a real breakup would be sad, while a rehearsed one
# is theatre, and theatre invites an audience to intervene.
# "Twice this week" tightens the screw: once is an accident
# of overhearing, twice is a pattern no lift should endure.
# The unit number, 4B, grounds the couple in a real building
# with thin walls and neighbours who know their footsteps.
# Parking between floors is the most elevator-specific delay
# imaginable -- not a breakdown, not a power cut, but a
# chosen stop in the one place nobody can storm out of.
# And "picked an ending" frames their indecision as a draft
# problem, which lets the machine sound exasperated rather
# than cruel. The line reads like a complaint filed by the
# building itself, and that is exactly the voice I wanted.


def main() -> None:
    # Write the exact final line, plus a trailing newline,
    # into entry.txt inside the output directory provided
    # by the grader environment.
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    text = "The couple in 4B rehearsed their breakup in me twice this week, so I parked between floors until they picked an ending."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
