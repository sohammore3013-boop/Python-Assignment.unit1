# Testing and Debugging Report

Automated run: `python3 tests/test_library_system.py` → **18 tests, 18 passed.**
The 12 documented cases are automated as `test_01` ... `test_12` (extra tests marked `b` cover related boundaries). A recorded manual session is in `screenshots/sample_run.txt`.

| # | Test action | Input | Expected | Result | Automated test |
|---|---|---|---|---|---|
| 1 | Add a new book | B101, Python Programming, R. Nair, 3 | Added; available = 3 | Pass | `test_01` |
| 2 | Duplicate Book ID | B101 again | Error, not added | Pass | `test_02` |
| 3 | Invalid copies | "abc" (also 0, -2, 2.5) | Error, not added | Pass | `test_03`, `test_03b` |
| 4 | Display all books | option 2 | Formatted table (or "No books available" if empty) | Pass | `test_04`, `test_04b` |
| 5 | Search existing | "Python", "python", "b101" | Match shown (case-insensitive, by title or ID) | Pass | `test_05` |
| 6 | Search non-existing | "Chemistry" | "No matching book found" | Pass | `test_06` |
| 7 | Issue available | B101 (available 3) | available = 2 | Pass | `test_07` |
| 8 | Issue with 0 stock | B101 (available 0) | "out of stock", count stays 0 | Pass | `test_08` |
| 8b | Issue unknown ID | NOPE | "Book ID not found" | Pass | `test_08b` |
| 9 | Return a book | B101 (issued earlier) | available +1 | Pass | `test_09` |
| 10 | Return when all present | B102 (available = total) | Error, count unchanged | Pass | `test_10`, `test_10b` |
| 11 | Invalid menu choice | 9, "abc", blank | "Invalid choice" each time, menu re-shown | Pass | `test_11` |
| 12 | Exit | 6 | Goodbye; program ends | Pass | `test_12` |
| - | Accuracy over repeated issue/return | 5 issues then 5 returns on 2 copies | 0 <= available <= total, ends at 2 | Pass | `TestAccuracyRequirement` |

## Errors identified and fixed during development
- Runtime error when non-numeric text was entered for "Total Copies" → fixed with `try/except` around `int()`.
- Logical error allowing duplicate Book IDs → fixed by checking existing records before adding.
- Logical error allowing a book to be issued when Available Copies = 0 → fixed with an explicit stock check.

## Known limitations found by extra testing
These are **not covered by the 12 documented cases**; they were found by probing the program with additional inputs. They do not affect the documented behaviour, but they are worth knowing (and are good candidates for the next unit).

| # | Input | What happens | Why it matters |
|---|---|---|---|
| L1 | Close the input (Ctrl-D on Linux/Mac, Ctrl-Z + Enter on Windows) or press Ctrl-C | Program stops with a Python traceback (`EOFError` / `KeyboardInterrupt`) | The only way to exit "safely" is option 6; the requirement "must not crash on invalid input" does not cover this |
| L2 | Add `b101` when `B101` exists | Accepted as a second book | Duplicate check is case-sensitive, but search is case-insensitive, and issuing `b101` would say "not found" |
| L3 | Blank Book ID or blank title/author | Accepted | Creates unsearchable or unnamed records |
| L4 | Title over 25 characters or author over 20 | Columns run together in the table | Cosmetic; the format widths do not truncate |
| L5 | Blank search keyword | Matches every book | Harmless but possibly surprising |
| L6 | Restart the program | All books are lost | Data lives in memory only (storage is planned for a later unit) |

Suggested fixes: wrap the loop in `try/except (EOFError, KeyboardInterrupt)`; compare IDs with `.lower()`; reject empty strings; truncate with `f"{title[:22]:<25}"`.
