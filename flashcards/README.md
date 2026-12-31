# Flashcards

Anki cards for the things worth memorising. Get them into Anki with [`tools/nzu/anki/`](../tools/nzu/anki/) (the shared [NZ University tools](https://github.com/NielsonZoltan/NZ-University-Tools); after cloning run `git submodule update --init`)
(close Anki first):

```sh
python tools/nzu/anki/sync_anki.py --suspend-reference
```

Syncing keeps your review progress, even when cards are reworded, moved or reordered. New cards
added to an early deck get taught before cards from later decks.

## Order = learning dependencies

Folders and files are numbered so that each deck only relies on the decks before it. Anki
introduces new cards in this order when you study the top-level **NZ Embedded C** deck.

| # | Deck | Needs |
|---|------|-------|
| 1.1 | Number Systems | nothing. Start here |
| 1.2 | Logic Gates | 1.1 |
| 1.3 | Electronics Basics | nothing (parallel track) |
| 2.1 | Types and Sizes | 1.1 |
| 2.2 | Operators | 1.1, 1.2, 2.1 |
| 2.3 | Keywords and Memory | 2.1 |
| 2.4 | Preprocessor and Practices | 2.3 |
| 2.5 | Gotchas | 2.1-2.4 (Module 2) |
| 2.6 | Build and Toolchain | 2.4 |
| 3.1 | Architecture and Memory | 2.3 |
| 3.2 | Clocks and Interrupts | 3.1 |
| 3.3 | Debugging | 3.1, 2.6 |
| 3.4 | RTOS | 3.2 |
| 4.1-4.5 | GPIO, UART, Timers, SPI/I2C, ADC/DAC | section 3, plus 1.3 for the electrical cards |
| 4.6 | DMA | 3.2 and the peripherals it feeds |
| 5.1 | Components | 1.3 |
| 5.2 | Schematics and PCB | 1.3, 5.1 |
| 6.1 | Git | nothing (parallel track) |

## Priority tags

Every card is tagged `p1`, `p2` or `p3`:

- **p1: know it cold.** Rote facts you use every day: hex/binary, bit operations, type sizes, the memory map, GPIO registers. Aim for instant recall.
- **p2: understand it.** You can explain it, given a moment to think.
- **p3: reference.** Things you would look up. Searchable, not reviewed (sync with `--suspend-reference`).

**To cram only the essentials:** in Anki, go to Tools → Create Filtered Deck, and set the search to
`deck:"NZ Embedded C" tag:p1`.

Set a file's default with `priority = N` at the top. Override it for one card with `priority = N` in that card.

## Adding cards

Put each card in the earliest deck whose prerequisites it needs, at the point in the file where
it belongs. Leave out the `guid` line, because one is added when you build or sync. The file
format is in [`tools/nzu/anki/README.md`](../tools/nzu/anki/README.md).
