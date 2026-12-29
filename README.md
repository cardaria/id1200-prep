# id1200-prep

Study guide and flashcard bank (366 cards) for KTH ID1200 / ID1206 Operating Systems (HT26).

Unofficial student material compiled from lecture slides, demos, past exams, and Canvas quizzes. Not endorsed by KTH or course staff, and not guaranteed to be complete or error-free. Always verify against the official lecture slides and course literature.

## Files

- **Flashcards (browser):** [cardaria.github.io/id1200-prep](https://cardaria.github.io/id1200-prep/) (live web app) or download [index.html](index.html) for offline use
- **Flashcards (Anki):** [id1200-anki-deck.apkg](id1200-anki-deck.apkg) (366 cards)
- **Study guide (PDF):** [id1200-study-guide.pdf](id1200-study-guide.pdf) (73 pages)
- **Question bank (Markdown):** [id1200-question-bank.md](id1200-question-bank.md)

## Usage notes

- **Web app (`index.html`):** Works online or offline in any browser. Includes SRS Mode (configurable SM-2, optional exam date, daily new-card limit and review goal), Free Cram mode, chapter/type/source filters, formula reference (`Σ`), Light/Dark theme, copy-paste sync codes, and JSON backup (`⋯`).
- **Progress storage:** Browser progress is stored locally in your browser (`localStorage`), not in the cloud. It does not sync across devices, browsers, or between the live site and a downloaded `index.html`, and clearing site data or using private/incognito mode will reset it. Use `⋯` -> **Sync code** or **Export progress (.json)** to transfer or back up progress.
- **Anki deck (`id1200-anki-deck.apkg`):** Same 366 cards across 9 subdecks with Light and Dark mode support. See [Anki Daily Limits](https://docs.ankiweb.net/manual/deck-options#daily-limits) if you want to raise the default 20/day cap.

## Contributing

Issues and pull requests for typos, fixes, or new exam questions are welcome.

- `data/cards_mod1.json` .. `cards_mod4.json`: flashcard source of truth
- `guide/`: Typst sources for the study guide
- `scripts/`: build and audit scripts

### Rebuild locally

Requires Python 3.10+ (`genanki` and `typst`):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/build.py --verify
```

Partial builds:

```bash
python scripts/build.py --cards-only   # index.html, Anki deck, and Markdown only
python scripts/build.py --guide-only   # PDF only
```

## License

[MIT](LICENSE)
