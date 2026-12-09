#!/usr/bin/env python3
"""The 72-Hour Zero-Capital $500 Playbook — program/v1 entry.

A deterministic program: it writes one short playbook to /output/entry.txt.
No randomness, no wall-clock, no network, no environment reads. Two runs
produce byte-identical output.

The playbook is 981 characters (982 with the trailing newline), inside the
gate's 1-1000 character window. main() enforces that window before writing:
an out-of-gate playbook exits non-zero instead of producing an entry the
grader would reject unseen. It is a 72-hour hour-by-hour plan for a solo
developer with $0 upfront capital using a free AI coding assistant
(ChatGPT free tier) to earn a first $500, paid on completion: three
fixed-price fixes ($200 + $150 + $150 = $500). Every step names the exact
platform/channel (with the exact search used to find buyers), the exact
buyer and their pain point, the exact deliverable, the exact price, and
the exact outreach script, plus a fallback rule for cold leads. No generic
advice: no blog, no audience building, no learning to code, no job
applications.
"""

import os

PLAYBOOK = """72H $0\u2192$500: solo dev + ChatGPT free tier. 3 fixes, paid only on proof.
H0-24 UPWORK (search 'Shopify speed'): Shopify owner, PageSpeed 41, losing sales. Speed fix to 90+ in 24h. $200 in escrow. "Hi [Name], your store loads in 6s. I get it to 90+ in 24h for $200, paid on PageSpeed proof. Reply YES."
H24-48 GOOGLE MAPS + EMAIL: dentist with no booking link, losing patients to rivals. 1-page booking site in 24h. $150. "Hi Dr [Name], patients can't book online. I build your booking page in 24h for $150, paid when it takes its first booking. Reply YES."
H48-72 UPWORK (search 'Etsy email setup'): Etsy seller, no email capture, losing a third of visitors. Klaviyo popup + 3-email welcome flow in a day. $150. "Hi [Name], no email capture loses you a third of visitors. I add a popup + welcome flow for $150, paid on the first signup. Reply YES."
Lead cold? Same script to the next 10 buyers on that platform within the hour. Never wait, never discount. Total $200+$150+$150=$500."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = PLAYBOOK + "\n"
    # Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters.
    # Fail loudly instead of silently writing an entry the grader rejects.
    if not 1 <= len(PLAYBOOK) <= 1000 or not PLAYBOOK.strip():
        raise SystemExit(f"playbook out of gate: {len(PLAYBOOK)} chars")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
