# Flowcharts
(Mermaid - rendered automatically on GitHub.)

## 4.1 Add a New Book
```mermaid
flowchart TD
    A([Start]) --> B[/Input Book ID/]
    B --> C{Book ID already exists?}
    C -- Yes --> E[/Display error/] --> Z([End])
    C -- No --> D[/Input Title, Author, Copies/]
    D --> F{Copies a valid positive whole number?}
    F -- No --> E
    F -- Yes --> G[Create record, Available = Copies]
    G --> H[Add record to library list]
    H --> I[/Display success message/] --> Z
```

## 4.2 Issue a Book
```mermaid
flowchart TD
    A([Start]) --> B[/Input Book ID/]
    B --> C{Book ID found?}
    C -- No --> E[/Display error/] --> Z([End])
    C -- Yes --> D{Available Copies > 0?}
    D -- No --> F[/Display Out of Stock/] --> Z
    D -- Yes --> G[Available = Available - 1]
    G --> H[/Display confirmation/] --> Z
```

## 4.3 Return a Book
```mermaid
flowchart TD
    A([Start]) --> B[/Input Book ID/]
    B --> C{Book ID found?}
    C -- No --> E[/Display error/] --> Z([End])
    C -- Yes --> D{Available < Total?}
    D -- No --> F[/Error: all copies already present/] --> Z
    D -- Yes --> G[Available = Available + 1]
    G --> H[/Display confirmation/] --> Z
```

## 4.4 Search a Book
```mermaid
flowchart TD
    A([Start]) --> B[/Input keyword/]
    B --> C[Convert keyword to lower case]
    C --> D[Collect books whose ID equals keyword or Title contains keyword]
    D --> E{Any matches?}
    E -- Yes --> F[/Display header and matching books/] --> Z([End])
    E -- No --> G[/Display No matching book found/] --> Z
```

## 4.5 Display All Books
```mermaid
flowchart TD
    A([Start]) --> B{Library empty?}
    B -- Yes --> C[/Display No books available/] --> Z([End])
    B -- No --> D[/Print header row/]
    D --> E{More books?}
    E -- Yes --> F[/Print ID, Title, Author, Total, Available/] --> E
    E -- No --> Z
```

## 4.6 Main Menu Loop
```mermaid
flowchart TD
    A([Start]) --> B[/Display menu and read choice/]
    B --> C{Choice}
    C -- 1 --> D1[add_book]
    C -- 2 --> D2[display_books]
    C -- 3 --> D3[search_book]
    C -- 4 --> D4[issue_book]
    C -- 5 --> D5[return_book]
    C -- 6 --> G[/Goodbye/] --> Z([End])
    C -- other --> I[/Invalid choice/]
    D1 --> B
    D2 --> B
    D3 --> B
    D4 --> B
    D5 --> B
    I --> B
```
