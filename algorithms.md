# Algorithm Design

## 3.1 Add a New Book
1. Start
2. Input Book ID, Title, Author, Total Copies
3. If Book ID already exists, display error and stop
4. If Total Copies is not a valid positive number, display error and stop
5. Create a new book record with Available Copies = Total Copies
6. Add the record to the library list
7. Display success message
8. Stop

## 3.2 Search a Book by ID or Title
1. Start
2. Input search keyword (ID or Title)
3. For each book in the library, check if the keyword matches the ID or appears in the Title (case-insensitive)
4. If a match is found, display the book details
5. If no match is found, display "No matching book found"
6. Stop

## 3.3 Calculating Book Availability (used during Issue)
1. Start
2. Locate the book record using the Book ID
3. If Book ID not found, display error and stop
4. If Available Copies > 0, reduce Available Copies by 1 and confirm issue
5. Else, display "Out of stock" message
6. Stop

## 3.4 Displaying All Books
1. Start
2. If the library list is empty, display "No books available"
3. Otherwise, print a formatted header row
4. For each book record, print ID, Title, Author, Total and Available Copies
5. Stop

## 3.5 Finding the Availability of a Book (used during Return)
1. Start
2. Locate the book record using the Book ID
3. If Book ID not found, display error and stop
4. If Available Copies < Total Copies, increase Available Copies by 1 and confirm return
5. Else, display "all copies already present" error
6. Stop
