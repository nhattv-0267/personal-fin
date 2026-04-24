# Phân tích chi tiết các trường, kiểu dữ liệu, ràng buộc cho database

## users
- id: INTEGER, primary key, auto increment, unique, not null
- email: VARCHAR(255), unique, not null, index
- password_hash: VARCHAR(255), not null
- created_at: DATETIME, not null, default now
- updated_at: DATETIME, not null, default now, update on change

## categories
- id: INTEGER, primary key, auto increment, unique, not null
- name: VARCHAR(100), not null
- type: VARCHAR(20), not null, giá trị: 'income' hoặc 'expense'
- user_id: INTEGER, foreign key -> users.id, not null, index
- created_at: DATETIME, not null, default now
- updated_at: DATETIME, not null, default now, update on change

## transactions
- id: INTEGER, primary key, auto increment, unique, not null
- amount: DECIMAL(12,2), not null
- type: VARCHAR(20), not null, giá trị: 'income' hoặc 'expense'
- date: DATE, not null
- description: VARCHAR(255), optional
- category_id: INTEGER, foreign key -> categories.id, not null, index
- user_id: INTEGER, foreign key -> users.id, not null, index
- created_at: DATETIME, not null, default now
- updated_at: DATETIME, not null, default now, update on change

## Chỉ mục (index)
- users: email (unique, index)
- categories: user_id (index)
- transactions: user_id, category_id (index)

## Ràng buộc toàn vẹn dữ liệu
- Foreign key: categories.user_id -> users.id
- Foreign key: transactions.user_id -> users.id
- Foreign key: transactions.category_id -> categories.id
- Unique: users.email
- Not null: tất cả các trường trừ description

---

Tài liệu này dùng để đối chiếu khi viết migration, kiểm thử và phát triển backend.