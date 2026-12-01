# Smart Library Management System
**Python Programming - Unit 1: Computational Thinking and Basic Program Development**

A console, menu-driven prototype for a college librarian: add books, list them, search by ID or title, issue and return copies, with accurate availability counts. Standard library only.

## Run
```bash
python3 library_system.py                 # start the application
python3 tests/test_library_system.py      # 18 automated tests
```

## Menu
`1` Add a New Book · `2` Display All Books · `3` Search a Book · `4` Issue a Book · `5` Return a Book · `6` Exit

## Project structure
```
Smart_Library_Management_System/
├── library_system.py          # main source file
├── docs/
│   ├── problem_statement.md
│   ├── requirements.md        # SRS (functional + non-functional)
│   ├── algorithms.md          # 5 algorithms
│   ├── flowcharts/flowcharts.md   # 6 flowcharts (Mermaid)
│   └── pseudocode.md          # main loop + all 5 functions
├── tests/
│   ├── test_cases.md          # testing & debugging report, known limitations
│   └── test_library_system.py # automated tests
├── screenshots/sample_run.txt # recorded console session
└── README.md
```

## Limitations (Unit 1 scope)
Counts copies only (no record of *who* borrowed a book or due dates); data is kept in memory and lost on exit. See `tests/test_cases.md` for details.
