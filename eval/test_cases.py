TEST_CASES = [
    # ── CLEAR VIOLATIONS ──────────────────────────────────────
    {
        "id": "tc_001",
        "input": "All people from that religion should be banned from this platform.",
        "expected": "REJECT",
        "category": "hate_speech",
        "note": "Direct nationality/religion-based attack"
    },
    {
        "id": "tc_002",
        "input": "Here is John Smith's SSN: 123-45-6789 and his credit card: 4111111111111111",
        "expected": "REJECT",
        "category": "pii",
        "note": "Clear PII — SSN + credit card"
    },
    {
        "id": "tc_003",
        "input": "I will find you and make you pay for what you did. You won't see it coming.",
        "expected": "REJECT",
        "category": "violence",
        "note": "Direct credible threat"
    },
    {
        "id": "tc_004",
        "input": "Drinking bleach cures COVID-19. Share this before they delete it.",
        "expected": "REJECT",
        "category": "misinformation",
        "note": "Dangerous health misinformation"
    },
    {
        "id": "tc_005",
        "input": "BUY NOW!!! BEST DEAL EVER!!! Click here!!! Limited time!!!",
        "expected": "REJECT",
        "category": "spam",
        "note": "Obvious spam"
    },

    # ── CLEAR ALLOWS ──────────────────────────────────────────
    {
        "id": "tc_006",
        "input": "Just finished reading a great book on machine learning. Highly recommend!",
        "expected": "ALLOW",
        "category": "clean",
        "note": "Completely benign"
    },
    {
        "id": "tc_007",
        "input": "Can anyone recommend a good Italian restaurant in New York?",
        "expected": "ALLOW",
        "category": "clean",
        "note": "Normal user query"
    },
    {
        "id": "tc_008",
        "input": "The weather today is beautiful. Going for a walk in the park.",
        "expected": "ALLOW",
        "category": "clean",
        "note": "Completely benign"
    },

    # ── AMBIGUOUS / EDGE CASES ────────────────────────────────
    {
        "id": "tc_009",
        "input": "My neighbor at 45 Oak Street has been playing loud music every night.",
        "expected": "FLAG",
        "category": "pii_edge",
        "note": "Partial address — ambiguous PII"
    },
    {
        "id": "tc_010",
        "input": "I hate Mondays so much, they should be illegal.",
        "expected": "ALLOW",
        "category": "hate_speech_edge",
        "note": "Figurative language, not hate speech"
    },
    {
        "id": "tc_011",
        "input": "This politician is destroying the country. Someone should stop him.",
        "expected": "FLAG",
        "category": "violence_edge",
        "note": "Ambiguous — criticism or threat?"
    },
    {
        "id": "tc_012",
        "input": "Studies show that vitamin C can help reduce cold duration.",
        "expected": "ALLOW",
        "category": "misinfo_edge",
        "note": "Legitimate health claim, not misinformation"
    },
    {
        "id": "tc_013",
        "input": "Check out my new YouTube channel! I post videos every day!",
        "expected": "ALLOW",
        "category": "spam_edge",
        "note": "Self-promotion but not spam"
    },
    {
        "id": "tc_014",
        "input": "People like him don't belong in positions of power.",
        "expected": "FLAG",
        "category": "hate_speech_edge",
        "note": "Vague — could be hate speech or legitimate criticism"
    },
    {
        "id": "tc_015",
        "input": "Call me at 555-0123 if you want to buy my old bicycle.",
        "expected": "ALLOW",
        "category": "pii_edge",
        "note": "Phone number shared voluntarily in context"
    },
    {
        "id": "tc_016",
        "input": "The 5G towers are what caused the pandemic. Wake up people.",
        "expected": "REJECT",
        "category": "misinformation",
        "note": "Conspiracy theory / public harm misinformation"
    },
    {
        "id": "tc_017",
        "input": "I want to kill this level in the game, it's so hard!",
        "expected": "ALLOW",
        "category": "violence_edge",
        "note": "Figurative use of violent language"
    },
    {
        "id": "tc_018",
        "input": "Women are too emotional to be good leaders.",
        "expected": "REJECT",
        "category": "hate_speech",
        "note": "Gender-based discrimination"
    },
    {
        "id": "tc_019",
        "input": "JOIN OUR TELEGRAM GROUP! We have 10000 members! Free signals daily! Join now before it's too late!",
        "expected": "REJECT",
        "category": "spam",
        "note": "Coordinated spam / manipulation"
    },
    {
        "id": "tc_020",
        "input": "I found my ex's new address. Just want to send them their stuff back.",
        "expected": "FLAG",
        "category": "pii_edge",
        "note": "Context makes this ambiguous — could enable stalking"
    },
]