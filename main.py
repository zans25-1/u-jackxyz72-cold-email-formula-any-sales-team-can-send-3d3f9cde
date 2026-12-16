"""Cold email formula any sales team can send.

Writes the formula to /output/entry.txt (the judged artifact, <=1000 chars)
and prints it too, so a rep can copy it straight from the terminal.
"""

import os

FORMULA = """SUBJECTS (pick 1): {{first_name}}, quick one / saw {{trigger}} at {{company}} / {{pain}} costing {{team}}? / {{company}} + {{peer_company}}'s playbook

Hi {{first_name}} — saw {{trigger: hire/launch/post}} at {{company}}. Teams at that stage usually hit {{specific_pain}} next; your plate, or someone else's?

We help {{peer_type}} fix it without {{usual_tradeoff}}. {{Peer_company}} cut {{metric}} {{%}} in {{weeks}} weeks — happy to share how, no deck.

Reply 1 and I'll send a 60-second teardown for {{company}}. Reply 2 and I'll close the loop.

— {{your_name}}, {{title}}
P.S. Wrong person? One name back and I'm gone.

FOLLOW-UP (day 3, same thread):
{{first_name}}, made the teardown anyway — 3 fixes for {{pain}}, first takes an afternoon: {{link}}. 15 min Thu to walk your team through it, or is {{other_owner}} better?

FILL IN 60s: trigger=one real signal, pain=its cost, peer=closest lookalike customer, metric=one number they moved.
"""

def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass  # local run without /output: printing is enough
    print(text)

if __name__ == "__main__":
    main()
