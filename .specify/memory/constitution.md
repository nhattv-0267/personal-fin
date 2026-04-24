# [PROJECT_NAME] Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### [PRINCIPLE_1_NAME]
<!-- Example: I. Library-First -->
[PRINCIPLE_1_DESCRIPTION]
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### [PRINCIPLE_2_NAME]
<!-- Example: II. CLI Interface -->
[PRINCIPLE_2_DESCRIPTION]
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### [PRINCIPLE_3_NAME]
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
[PRINCIPLE_3_DESCRIPTION]
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### [PRINCIPLE_4_NAME]
<!-- Example: IV. Integration Testing -->
[PRINCIPLE_4_DESCRIPTION]
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### [PRINCIPLE_5_NAME]
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
[PRINCIPLE_5_DESCRIPTION]
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

# Constitution for Simple Personal Finance Tracker

## 1. Purpose
Thiết lập các nguyên tắc, quy tắc và giới hạn cho dự án ứng dụng quản lý thu/chi cá nhân, đảm bảo sự đơn giản, bảo mật và phù hợp với số lượng người dùng nhỏ.

## 2. Phạm vi áp dụng
- Áp dụng cho toàn bộ hệ thống quản lý thu/chi cá nhân với số lượng người dùng nhỏ (cá nhân hoặc nhóm nhỏ).

## 3. Nguyên tắc thiết kế
- Đơn giản, dễ sử dụng, ưu tiên trải nghiệm người dùng cá nhân.
- Dữ liệu chỉ thuộc về người dùng, không chia sẻ công khai.
- Tối ưu cho hiệu năng với lượng dữ liệu nhỏ.
- Ưu tiên bảo mật cơ bản, không lưu trữ thông tin nhạy cảm không cần thiết.

## 4. Quy tắc dữ liệu
- Mỗi người dùng chỉ truy cập được dữ liệu của mình.
- Giao dịch (Transactions) và phân loại (Category) là các thực thể chính.
- Không hỗ trợ đa người dùng phức tạp, không có phân quyền nâng cao.
- Dữ liệu có thể lưu trữ local hoặc cloud đơn giản (ưu tiên SQLite/local file cho MVP).

## 5. Quy tắc phát triển
- Ưu tiên phát triển nhanh, có thể mở rộng về sau.
- Code rõ ràng, dễ bảo trì, tài liệu đầy đủ.
- Tối giản hóa các quy trình xác thực, chỉ cần đủ an toàn cho cá nhân.
- Hạn chế sử dụng các dịch vụ/phụ thuộc phức tạp.
- Ứng dụng phải thân thiện với thiết bị di động (mobile-friendly), giao diện responsive.
- Quá trình phát triển phải có retrospective định kỳ để cải tiến quy trình và sản phẩm.
- Áp dụng phát triển theo hướng Test Driven Development (TDD), viết test trước khi hiện thực.
- Các code được cài đặt phải đảm bảo testable, clearable, readable
- Tuân thủ các tiêu chuẩn code convention của ngôn ngữ sử dụng (ví dụ: Python phải theo PEP8, JavaScript theo Airbnb Style Guide, ...).

## 6. Quy tắc bảo mật
- Không thu thập thông tin cá nhân ngoài mục đích quản lý thu/chi.
- Không chia sẻ dữ liệu cho bên thứ ba.
- Đảm bảo dữ liệu được bảo vệ khỏi truy cập trái phép ở mức cơ bản.

## 7. Quy tắc xuất dữ liệu
- Cho phép người dùng xuất toàn bộ hoặc một phần dữ liệu giao dịch ra CSV.
- Không hỗ trợ các định dạng xuất phức tạp hoặc tích hợp với hệ thống ngoài.

## 8. Quy tắc bảo trì & nâng cấp
- Dễ dàng nâng cấp, backup và phục hồi dữ liệu.
- Có thể mở rộng để hỗ trợ nhiều người dùng hơn nếu cần, nhưng không phải mục tiêu ban đầu.

---

Tài liệu này là kim chỉ nam cho phát triển và vận hành ứng dụng thu/chi cá nhân đơn giản, đảm bảo sự nhất quán, an toàn và phù hợp với nhu cầu thực tế.
## [SECTION_2_NAME]
<!-- Example: Additional Constraints, Security Requirements, Performance Standards, etc. -->

[SECTION_2_CONTENT]
<!-- Example: Technology stack requirements, compliance standards, deployment policies, etc. -->

## [SECTION_3_NAME]
<!-- Example: Development Workflow, Review Process, Quality Gates, etc. -->

[SECTION_3_CONTENT]
<!-- Example: Code review requirements, testing gates, deployment approval process, etc. -->

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

[GOVERNANCE_RULES]
<!-- Example: All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance -->

**Version**: [CONSTITUTION_VERSION] | **Ratified**: [RATIFICATION_DATE] | **Last Amended**: [LAST_AMENDED_DATE]
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->
