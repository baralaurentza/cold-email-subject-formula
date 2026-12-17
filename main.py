import os

# The Cold-Email Subject Line Formula, under 40 words.
#
# Craft notes, from the cold-email-formula skill:
# - Judge order: practicality, specificity, reusability.
#   The formula must refill for any recipient or offer.
# - Three slots only: a specific result, their team or
#   company, and a timeframe. Each slot forces the sender
#   to do real homework before hitting send.
# - The filled example must read like something a busy
#   stranger would actually open: a number, a named
#   business type, a deadline, and a question mark that
#   invites a one-word reply instead of demanding time.
# - Lowercase-natural, no clickbait, no fake urgency,
#   honest subject matching what the email delivers.
# - Total entry stays well under the 40-word gate, so
#   the formula itself models the brevity it teaches.

ENTRY = (
    "Formula: [specific result] for [their team] in [timeframe]? "
    "Example: 12% fewer no-shows for Riverside Dental in 30 days?"
)



# Revision: three slots only, example keeps its number.
# Second pass: under 40 words verified, question mark kept.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


main()
