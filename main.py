import os

ENTRY = (
    "Excuse Me, Boss! writes the perfect late-to-work excuse before your "
    "coffee cools, so you walk in smiling instead of stammering. Choose "
    "Commute Chaos, Alarm Betrayal, or Pet Sabotage, slide from Plausible "
    "to Absurd, and get a fresh line every tap. Sample: 'At 8:03 my toddler "
    "hid both shoes inside the rice cooker, and breakfast became a rescue "
    "mission.' Bookmark winners, set a 7 a.m. reminder, and copy to "
    "Messages in one tap. Download Excuse Me, Boss! — late, but legendary."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
