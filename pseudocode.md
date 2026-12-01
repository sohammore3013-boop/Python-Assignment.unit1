# Pseudocode

```
BEGIN LibrarySystem
  library <- empty list
  LOOP forever
    DISPLAY menu (1-6)
    READ choice
    IF choice = 1 THEN CALL AddBook
    ELSE IF choice = 2 THEN CALL DisplayBooks
    ELSE IF choice = 3 THEN CALL SearchBook
    ELSE IF choice = 4 THEN CALL IssueBook
    ELSE IF choice = 5 THEN CALL ReturnBook
    ELSE IF choice = 6 THEN DISPLAY goodbye, EXIT LOOP
    ELSE DISPLAY "Invalid choice"
    END IF
  END LOOP
END LibrarySystem

FUNCTION AddBook
  READ id
  IF id EXISTS IN library THEN DISPLAY error, RETURN
  READ title, author, copies
  IF copies IS NOT a positive integer THEN DISPLAY error, RETURN
  APPEND {id, title, author, copies, available=copies} TO library
  DISPLAY success
END FUNCTION

FUNCTION DisplayBooks
  IF library IS EMPTY THEN DISPLAY "No books available", RETURN
  PRINT header row
  FOR EACH book IN library
    PRINT book.id, book.title, book.author, book.total, book.available
  END FOR
END FUNCTION

FUNCTION SearchBook
  READ keyword; keyword <- lowercase(keyword)
  results <- empty list
  FOR EACH book IN library
    IF keyword = lowercase(book.id) OR keyword IS IN lowercase(book.title) THEN
      ADD book TO results
  END FOR
  IF results IS NOT EMPTY THEN PRINT header and every book in results
  ELSE DISPLAY "No matching book found"
END FUNCTION

FUNCTION IssueBook
  READ id
  FIND book WHERE book.id = id
  IF NOT FOUND THEN DISPLAY error, RETURN
  IF book.available > 0 THEN
    book.available <- book.available - 1
    DISPLAY success
  ELSE
    DISPLAY "out of stock"
  END IF
END FUNCTION

FUNCTION ReturnBook
  READ id
  FIND book WHERE book.id = id
  IF NOT FOUND THEN DISPLAY error, RETURN
  IF book.available < book.total THEN
    book.available <- book.available + 1
    DISPLAY success
  ELSE
    DISPLAY "all copies already present"
  END IF
END FUNCTION
```
