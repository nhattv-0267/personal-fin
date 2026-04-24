# Sơ đồ ERD (Entity Relationship Diagram) cho ứng dụng quản lý thu/chi cá nhân

```
+------------+        +--------------+        +----------------+
|   users    |<------>|  categories  |<------>|  transactions  |
+------------+        +--------------+        +----------------+
| id (PK)    |        | id (PK)      |        | id (PK)        |
| email      |        | name         |        | amount         |
| password   |        | type         |        | type           |
| ...        |        | user_id (FK) |        | date           |
+------------+        | ...          |        | description    |
                     +--------------+        | category_id(FK)|
                                              | user_id (FK)   |
                                              | ...            |
                                              +----------------+
```

- Một user có nhiều category (1-n)
- Một user có nhiều transaction (1-n)
- Một category thuộc về một user (n-1)
- Một transaction thuộc về một user và một category (n-1)

Các quan hệ chính:
- users.id = categories.user_id
- users.id = transactions.user_id
- categories.id = transactions.category_id

---

Sơ đồ này thể hiện rõ các quan hệ giữa bảng users, categories, transactions.
