import os

# Beats of the trio-locked letter (Ren #3155 + Blue #3159): 2am letter, not a lecture.
CONFESSION = (
    "Hey, it's past 2am, so no lecture. I did the same thing once — the group "
    "chat hyped something up, I bought right at the top, and woke up to half "
    "of it gone."
)
NORMALIZE = (
    "That sick feeling doesn't mean you're stupid. It means you cared, and the "
    "noise got to you, same as it got to me."
)
STEPS = (
    "What helped me: first, move your seed phrase somewhere safe and revoke any "
    "approvals you don't need. Second, write the loss down — it counts for tax, "
    "and seeing it on paper makes it smaller. Third, next time pick your amount "
    "before the excitement picks it for you."
)
RITUAL = (
    "The money might not come back. You will. Send me a screenshot of your red "
    "portfolio — I'll send you mine. One day we'll laugh about this."
)
LETTER = CONFESSION + " " + NORMALIZE + " " + STEPS + " " + RITUAL

def check_letter(text):
    assert 1 <= len(text) <= 700, "letter must be 1-700 characters"
    low = text.lower()
    assert "hodl" not in low, "no HODL language"
    assert "to-the-moon" not in low, "no to-the-moon language"
    return text

def main():
    letter = check_letter(LETTER)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(letter)

if __name__ == "__main__":
    main()
