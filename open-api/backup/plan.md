# Objective
Produce an OpenAPI 3.1 YAML file named `spec/banking-api.yaml` that captures the lightweight banking capabilities from `requirements.md`.

# Deliverable
- A single OpenAPI document with clear metadata, resource paths, reusable schemas, security scheme, and examples that validate at https://editor.swagger.io.

# Implementation Steps
1. Establish API metadata (`info`, `servers`, `tags`) that underline simplicity and demo readiness.
2. Model `/accounts` endpoints:
   - `GET /accounts` with pagination query params (`limit`, `cursor`).
   - `GET /accounts/{accountId}` returning account profile details.
   - `GET /accounts/{accountId}/balances` returning current and available balances.
3. Model `/accounts/{accountId}/transactions` endpoints:
   - `GET` with filters for `fromDate`, `toDate`, `type`, and pagination.
   - `GET /accounts/{accountId}/transactions/{transactionId}` returning a detailed transaction resource.
4. Model `/payments` endpoints:
   - `POST /payments` initiating a transfer with debtor, creditor, amount, currency, reference, and optional executionDate.
   - `GET /payments/{paymentId}` returning status lifecycle (`PENDING`, `COMPLETED`, `FAILED`).
5. Define reusable components for `Account`, `Balance`, `Transaction`, `PaymentRequest`, `PaymentResponse`, `ErrorResponse`, and `PagedMetadata`.
6. Add example payloads to each request and 200/4xx response to keep the spec presentation-friendly.
7. Configure `components.securitySchemes.ApiKeyAuth` and apply it globally through the `security` array.
8. Perform a self-check: run the document through Swagger Editor, verify schema references, and tweak descriptions for clarity.

# Quality Checklist
- Endpoints return appropriate status codes with human-readable descriptions.
- Enumerations cover common payment statuses and transaction types.
- Currency uses ISO 4217 codes; dates use ISO 8601 strings.
- Examples demonstrate both debit and credit transactions.
- Document loads without errors or warnings in Swagger UI.
