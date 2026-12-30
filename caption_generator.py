#!/usr/bin/env python3
"""Generate social media caption options and hashtags, fully offline.

Usage:
    python3 caption_generator.py --topic "GTA gameplay" --niche gaming --count 5

No API key, no network: captions come from per-niche templates combined
with your topic and optional keywords.
"""

import argparse
import random
import re
import sys

NICHES = {
    "gaming": {
        "templates": [
            "{Topic} just hit different today. Who else is playing?",
            "POV: {topic} and nobody saw it coming.",
            "This {topic} moment deserves a replay. Agree?",
            "Day one of {topic} and already hooked. Follow for more.",
            "Tell me your best {topic} moment in the comments.",
            "No commentary needed. Just {topic}.",
            "Rate this {topic} clip from 1 to 10.",
            "{Topic} energy is unmatched right now.",
        ],
        "hashtags": ["gaming", "gameplay", "gamer", "viral", "fyp",
                     "reels", "gamingcommunity", "clip"],
    },
    "fashion": {
        "templates": [
            "New look, same confidence. {Topic} edition.",
            "This {topic} fit is everything. Save it for later.",
            "Rating my {topic} outfit out of 10 — be honest.",
            "{Topic} season is officially here.",
            "Which one would you pick? {Topic} options inside.",
            "Simple, clean, and {topic} approved.",
            "Your next {topic} inspiration is right here.",
            "Obsessed with this {topic} look. Link in bio.",
        ],
        "hashtags": ["fashion", "style", "ootd", "fashionista", "viral",
                     "reels", "trending", "lookbook"],
    },
    "fitness": {
        "templates": [
            "No excuses. {Topic} done for today.",
            "Small steps, big change. {Topic} progress check.",
            "Your sign to start {topic} today, not Monday.",
            "{Topic} results take time. Trust the process.",
            "Save this {topic} routine for your next session.",
            "Stronger than yesterday. {Topic} edition.",
            "Consistency beats motivation. {Topic} day complete.",
            "Who is joining the {topic} challenge?",
        ],
        "hashtags": ["fitness", "workout", "gym", "health", "viral",
                     "reels", "fitlife", "training"],
    },
    "food": {
        "templates": [
            "This {topic} turned out better than expected.",
            "Warning: {topic} cravings ahead.",
            "Homemade {topic} hits different.",
            "Save this {topic} recipe for the weekend.",
            "Rate this {topic} plate from 1 to 10.",
            "The secret to perfect {topic}? Watch till the end.",
            "{Topic} lovers, this one is for you.",
            "Simple ingredients, amazing {topic}.",
        ],
        "hashtags": ["food", "foodie", "recipe", "yummy", "viral",
                     "reels", "homemade", "foodlover"],
    },
    "general": {
        "templates": [
            "Today is all about {topic}.",
            "A little {topic} never hurt anyone.",
            "This {topic} moment made my day.",
            "Sharing some {topic} with you all.",
            "What do you think about {topic}? Tell me below.",
            "{Topic} vibes only.",
            "New day, new {topic}.",
            "Here is your daily dose of {topic}.",
        ],
        "hashtags": ["viral", "trending", "reels", "fyp",
                     "explore", "daily", "moments", "share"],
    },
}


def topic_hashtag(topic):
    """Turn a topic phrase into a single hashtag, e.g. 'GTA gameplay' -> '#gtagameplay'."""
    cleaned = re.sub(r"[^a-zA-Z0-9 ]", "", topic).strip().lower()
    words = cleaned.split()
    if not words:
        return None
    return "#" + "".join(words)


def pick_hashtags(niche, topic, keywords, count=5, rng=None):
    """Pick `count` hashtags: topic tag first, then keywords, then niche pool."""
    rng = rng or random
    tags = []

    t = topic_hashtag(topic)
    if t:
        tags.append(t)

    for kw in keywords or []:
        tag = topic_hashtag(kw)
        if tag and tag not in tags:
            tags.append(tag)

    pool = ["#" + h for h in NICHES[niche]["hashtags"] if "#" + h not in tags]
    rng.shuffle(pool)
    for tag in pool:
        if len(tags) >= count:
            break
        tags.append(tag)

    return tags[:count]


def generate_captions(topic, niche="general", count=5, keywords=None, seed=None):
    """Return a list of (caption, hashtags) tuples.

    Captions are distinct as long as `count` does not exceed the number of
    templates for the niche; beyond that, templates repeat with a part
    number suffix so every option stays unique.
    """
    if niche not in NICHES:
        raise ValueError(
            "Unknown niche %r. Choose from: %s" % (niche, ", ".join(sorted(NICHES)))
        )
    topic = (topic or "").strip()
    if not topic:
        raise ValueError("Topic must not be empty.")
    if count < 1:
        raise ValueError("Count must be at least 1.")

    rng = random.Random(seed)
    templates = list(NICHES[niche]["templates"])
    rng.shuffle(templates)

    results = []
    for i in range(count):
        template = templates[i % len(templates)]
        caption = template.format(topic=topic, Topic=topic[:1].upper() + topic[1:])
        if i >= len(templates):
            caption = "%s (Part %d)" % (caption, i // len(templates) + 1)
        hashtags = pick_hashtags(niche, topic, keywords, count=5, rng=rng)
        results.append((caption, hashtags))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate caption options and hashtags (offline, no API key)."
    )
    parser.add_argument("--topic", required=True,
                        help='Post topic, e.g. "GTA gameplay"')
    parser.add_argument("--niche", default="general", choices=sorted(NICHES),
                        help="Content niche (default: general)")
    parser.add_argument("--count", type=int, default=5,
                        help="Number of caption options (default: 5)")
    parser.add_argument("--keywords", default="",
                        help='Extra comma-separated keywords, e.g. "ps5,story mode"')
    parser.add_argument("--seed", type=int, default=None,
                        help="Random seed for reproducible output")
    args = parser.parse_args(argv)

    keywords = [k.strip() for k in args.keywords.split(",") if k.strip()]

    try:
        results = generate_captions(
            args.topic, niche=args.niche, count=args.count,
            keywords=keywords, seed=args.seed,
        )
    except ValueError as exc:
        print("Error: %s" % exc, file=sys.stderr)
        return 1

    for i, (caption, hashtags) in enumerate(results, 1):
        print("%d. %s" % (i, caption))
        print("   %s" % " ".join(hashtags))
    return 0


if __name__ == "__main__":
    sys.exit(main())
