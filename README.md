# caption-hashtag-generator

A small, fully offline Python CLI that generates social media caption
options and hashtags from a topic and a niche. No API key, no network,
no dependencies — just templates combined with your topic and keywords.

## Features

- Five built-in niches: `gaming`, `fashion`, `fitness`, `food`, `general`
- Multiple distinct caption options per run
- Five hashtags with every caption (topic tag, your keywords, niche pool)
- Optional extra keywords that become hashtags
- Optional `--seed` for reproducible output
- Pure Python standard library — nothing to install

## Requirements

- Python 3.8 or newer

## Usage

```bash
python3 caption_generator.py --topic "GTA gameplay" --niche gaming --count 5
```

Example output:

```
1. This GTA gameplay moment deserves a replay. Agree?
   #gtagameplay #viral #gamer #reels #fyp
2. POV: GTA gameplay and nobody saw it coming.
   #gtagameplay #gaming #clip #viral #gameplay
```

More options:

```bash
# Fashion post with extra keywords
python3 caption_generator.py --topic "summer dress" --niche fashion \
    --keywords "ootd, summer style"

# Reproducible output
python3 caption_generator.py --topic "leg day" --niche fitness --seed 42
```

## Options

| Flag | Description | Default |
| --- | --- | --- |
| `--topic` | Post topic (required) | — |
| `--niche` | `gaming`, `fashion`, `fitness`, `food`, or `general` | `general` |
| `--count` | Number of caption options | `5` |
| `--keywords` | Comma-separated extra keywords for hashtags | none |
| `--seed` | Random seed for reproducible output | random |

## Limitations

- Captions come from fixed templates, so output is a starting point to
  edit, not finished copy.
- Hashtags are generic niche tags, not live trending data.

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT — see [LICENSE](LICENSE).

Author: [Rajshaw91](https://github.com/Rajshaw91)
