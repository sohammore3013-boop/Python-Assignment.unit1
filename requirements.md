# Software Requirement Specification

## Functional requirements
| ID | Requirement | Implemented in |
|---|---|---|
| FR1 | Add a new book with a unique Book ID | `add_book()` |
| FR2 | Display a formatted list of all books | `display_books()` |
| FR3 | Search for a book by Book ID or Title | `search_book()` |
| FR4 | Issue a book only if at least one copy is available | `issue_book()` |
| FR5 | Return a book and update the available copy count | `return_book()` |
| FR6 | Exit the application safely | `main()` option 6 |

## Non-functional requirements
| Requirement | How it is met |
|---|---|
| Ease of use | Simple numbered menu, no technical knowledge needed |
| Reliability - must not crash on invalid input | Menu choices, copy counts and unknown IDs are validated (see Known Limitations in the testing report for the cases that are not) |
| Accuracy - available copies always correct | Issue only when `available > 0`; return only when `available < total` (verified by `test_available_never_outside_zero_to_total`) |
| Simplicity | Console interface with clear prompts and messages |
| Maintainability | Small, well-named functions, each with a docstring |
