"""Last Stop, an interactive fiction game. Run with: python3 last_stop.py."""

from textwrap import fill


INTRO = (
    "You wake on the floor of a moving van. You remember leaving the school fair, "
    "but nothing after that. Your phone is gone. Rain rattles against the roof. "
    "Somewhere behind a stack of empty crates, a voice whispers, 'Are you awake?'"
)

SCENES = {
    "van": (
        "The van slows. A strip of light appears under the rear door, then goes dark.",
        (("Answer the whisper", "mina"), ("Look out the little window", "window"),
         ("Stay quiet and listen", "listen")),
    ),
    "mina": (
        "The voice belongs to Mina, a classmate from the fair. "
        "She shows you a torn paper ticket. 'The stop we just passed was number four.'",
        (("Ask about the ticket", "ticket"), ("Look out the window", "window")),
    ),
    "ticket": (
        "Three stops are printed on the ticket: 2, 4, and 8. "
        "Under them is a handwritten note: 'Keep doubling. The next stop is the depot.'",
        (("Listen for the next stop", "listen"), ("Talk with Mina about your next move", "plan")),
    ),
    "window": (
        "A sign flashes past: RIVER DEPOT. Through the rain you see a lit office "
        "with a worker in a yellow jacket. Then the van turns into the depot yard.",
        (("Tell Mina what you saw", "plan"), ("Listen as the van slows", "listen")),
    ),
    "listen": (
        "A voice outside calls, 'Stop sixteen. Unloading in a minute.' "
        "Another voice answers from much farther away.",
        (("Wait for the van to stop", "depot"), ("Ask Mina what she knows", "mina")),
    ),
    "plan": (
        "Mina says the person in the lit office looked like a depot worker. "
        "'Once we stop, we should try to reach someone who can get help.'",
        (("Wait together until the van stops", "depot"), ("Check the paper ticket", "ticket")),
    ),
    "depot": (
        "The van comes to a complete stop. The rear door opens. The yard is almost "
        "empty. Beyond the loading bay, the office light is still on. "
        "A worker steps out and calls, 'Is someone there?'",
        (("Call to the worker and tell Mina to come with you", "together"),
         ("Tell Mina to follow and head for the lit office", "office"),
         ("Wait in the van for a clearer chance", "missed")),
    ),
    "office": (
        "The worker meets you at the office door and calls for help. "
        "You can hear footsteps in the yard. Mina is no longer beside you.",
        (("Tell the worker about Mina and show the ticket", "ticket_check"),
         ("Describe the van and where you last saw Mina", "search")),
    ),
    "ticket_check": (
        "The worker asks which numbered bay the van stopped at. "
        "You remember the ticket sequence: 2, 4, 8. What comes next?",
        (("12", "search"), ("16", "together"), ("18", "search")),
    ),
}

ENDINGS = {
    "together": (
        "Both Safe",
        "Mina calls back from the loading bay. The worker brings you both into the "
        "office and calls for help. You sit beside Mina as the first siren sounds. "
        "For the first time all night, the rain is just rain.",
    ),
    "search": (
        "Safe, With a Search Underway",
        "You reach safety and tell the worker everything you remember. "
        "Help is on the way for Mina, and the worker stays with you while you wait.",
    ),
    "missed": (
        "A Missed Chance",
        "Before you decide, the door closes and the van pulls away from the lit office. "
        "Mina is still here. When you hear her whisper again, you know you need a new plan.",
    ),
}


def choose(options, read=input, write=print):
    """Return a destination, or None if the player quits or closes input."""
    for number, (label, _) in enumerate(options, start=1):
        write(f"  {number}. {label}")
    while True:
        try:
            answer = read("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            write("")
            return None
        if answer in {"q", "quit"}:
            return None
        for number, (_, destination) in enumerate(options, start=1):
            if answer == str(number):
                return destination
        write(f"Choose a number from 1 to {len(options)}, or type q to quit.")


def play(read=input, write=print):
    write("\nLAST STOP")
    write("Choose a number and press Enter. Type q to quit at any choice.\n")
    write(fill(INTRO, width=74))
    current = "van"
    while current in SCENES:
        description, options = SCENES[current]
        write("\n" + fill(description, width=74))
        current = choose(options, read, write)
    if current is None:
        return
    title, description = ENDINGS[current]
    write(f"\nENDING: {title}")
    write(fill(description, width=74))
    return current


def main():
    while play() is not None:
        print("\nPlay again?")
        if choose((("Play again", "replay"), ("Exit", "exit"))) != "replay":
            break
    print("\nThanks for playing Last Stop.")


if __name__ == "__main__":
    main()
