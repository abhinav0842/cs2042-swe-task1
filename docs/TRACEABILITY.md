# TRACEABILITY TABLE

Traceability ensures that each user story is linked to its corresponding implementation, test cases, and release version.

| User Story | Sprint | Functionality | Code Reference | Test Case | Git Tag |
|-----------|--------|---------------|---------------|-----------|---------|
| US-1 | Sprint 1 | Add book | add_book() | test_add_book_success | v0.1 |
| US-2 | Sprint 1 | Reject duplicate | add_book() | test_add_book_duplicate | v0.1 |
| US-3 | Sprint 2 | Borrow book | borrow_book() | test_borrow_book | v0.2 |
| US-4 | Sprint 2 | Prevent double borrow | borrow_book() | test_borrow_unavailable | v0.2 |
| US-5 | Sprint 2 | Return book | return_book() | test_return_book | v0.2 |
| US-6 | Sprint 3 | Generate report | generate_report() | test_report_content | v0.3 |
