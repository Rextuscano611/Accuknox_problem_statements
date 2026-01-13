INSERT INTO issue_records(member_id, book_id, issue_date)
VALUES (1, 1, '2025-01-10');

UPDATE books
SET available_copies = available_copies - 1
WHERE book_id = 1;

UPDATE issue_records
SET status = 'Returned', return_date = '2025-01-15'
WHERE issue_id = 1;

UPDATE books
SET available_copies = available_copies + 1
WHERE book_id = 1;

SELECT m.name, b.title, i.issue_date, i.status
FROM issue_records i
JOIN members m ON i.member_id = m.member_id
JOIN books b ON i.book_id = b.book_id;
