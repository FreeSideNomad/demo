# OpenAPI Modeling Demo Prompt Pack

Your goal in to create a set of assets described in this document that will demonstrate how to use GitHub Copilot to author a lightweight banking API specification as an OpenAPI 3.1 YAML document. The assets below keep the focus on designing the contract, not building an implementation, and they supply everything needed for slides, narration, and operator prompts.

save all assets in open api folder

For slides you can create self contained HTML pages (inline CSS and javasript for transtions if needed like slide in, fade out, enlarge, highlight )

For recording create visual storyboard. User will then record video based on this.

For narration you will define both english text and Python integration with OpenAI api. API key is available in OPEN_AI_API environment variable (source from ~/.zshrc if needed)

## Demo Synopsis
- **Goal**: Transform a natural-language banking brief into a polished OpenAPI YAML spec (`spec/banking-api.yaml`) with Copilot.
- **Flow**: Craft requirements → co-create a structured plan → review and refine → generate YAML → validate in Swagger UI.
- **Audience takeaway**: Copilot accelerates contract design while keeping humans in charge of requirements, review, and quality gates.

## Prompt Assets
- `requirements.md`
  ```md
  I'd like to design a simple Banking API that combines basic open banking features with payments. It should let users view their bank accounts, check balances, and see recent transactions. I also want an endpoint to initiate a payment between accounts, but nothing too complex. Think of it as a lightweight version of open banking mixed with a simplified PAIN.001 style payment message. Only include the most common attributes people actually use — like debtor, creditor, amount, currency, and reference. Avoid overly detailed or confusing ISO schemas. The goal is to make something clear and understandable for demos and quick integrations. Keep authentication simple, maybe just API keys or basic OAuth. Make sure endpoints are logically grouped and responses are easy to read. Overall, it should feel like a realistic but simplified banking API that could be extended later.
  ```
- `plan.md`
  ```md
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
  ```
- `feedback.md`
  ```md
  Before executing, expand the plan to explicitly call out pagination response structure (using `PagedMetadata`) and ensure error handling is modeled for 4xx/5xx responses. Once those updates are in the plan, proceed.
  ```
- `execution.md`
  ```md
  Based on the updated plan, draft `spec/banking-api.yaml`. Include `components/examples` inline, make sure each path section references shared schemas, and close with a short validation checklist noting Swagger Editor results and any manual review items left for humans.
  ```

## Manual Copilot Operator Flow
- type->'Create requirements.md and paste the banking brief verbatim.'
- type->'Open Copilot chat, reference requirements.md, and request: "Draft plan.md to guide creation of spec/banking-api.yaml per these requirements."'
- type->'Review plan.md, then share feedback.md in Copilot chat to add pagination metadata and error modeling before accepting the plan.'
- type->'After revisions, send execution.md to Copilot so it generates spec/banking-api.yaml and outputs any validation notes.'
- type->'Open spec/banking-api.yaml, skim for coverage, and log any manual follow-ups (for example, fields you want to rename).'
- type->'Drag-and-drop the YAML into https://editor.swagger.io and capture validation results for the presentation.'

## Slide Deck Blueprint
- **Slide 1 – "Blueprint The Banking API"**
  - Visual: VS Code start screen with an empty `requirements.md`.
  - On-slide text: “Frame the problem in plain language before asking Copilot for YAML.”
  - Presenter cues: circle the brief, underline simplicity and demo focus.
- **Slide 2 – "Co-Design The Plan"**
  - Visual: Copilot chat showing plan.md draft beside requirements.
  - On-slide text: “Structured plan keeps the model scoped and reviewable.”
  - Callout: highlight steps for accounts, transactions, payments, and quality checks.
- **Slide 3 – "Iterate With Feedback"**
  - Visual: Copilot chat pane with feedback.md request and updated plan snippet.
  - On-slide text: “Human review inserts pagination + error modeling guardrails.”
  - Animation cue: show diff bubbles or checkmarks for new plan sections.
- **Slide 4 – "Generate The Spec"**
  - Visual: spec/banking-api.yaml open in VS Code with folded sections.
  - On-slide text: “Copilot writes structured OpenAPI 3.1 YAML with shared components.”
  - Highlight: schema examples and global security definition.
- **Slide 5 – "Validate & Share"**
  - Visual: Swagger Editor with the YAML loaded and green validation banner.
  - On-slide text: “One-click validation proves the contract is production-friendly.”
  - Extra: screenshot placeholder for summary checklist (status codes, examples, auth).

## Narrative Script
- **[00:00-00:22] Slide 1 – Blueprint The Banking API**  
  “We start every contract design by writing the problem in plain language. This brief captures the banking accounts, transactions, and payment flows we want, and keeps the ask grounded in a lightweight, demo-ready scope. By clarifying authentication and data expectations here, Copilot has everything it needs to stay on target.”
- **[00:22-00:48] Slide 2 – Co-Design The Plan**  
  “Instead of jumping straight to YAML, we ask Copilot to produce a plan. That plan structures the work: define metadata, model accounts and transactions, set up payment workflows, and verify the output. This step proves Copilot understands our intent before it touches the spec.”
- **[00:48-01:10] Slide 3 – Iterate With Feedback**  
  “A quick review shows the plan is close, but we still need pagination metadata and robust error modeling. We drop that feedback into Copilot, and it updates the steps and acceptance criteria. This is where human judgment keeps the model aligned with real integration needs.”
- **[01:10-01:38] Slide 4 – Generate The Spec**  
  “With the plan locked, Copilot generates spec/banking-api.yaml. Notice how it reuses schemas for accounts, transactions, and payments, and embeds approachable examples. The structure mirrors the steps we approved, so every section is easy to audit and extend later.”
- **[01:38-02:00] Slide 5 – Validate & Share**  
  “Finally, we validate the YAML in Swagger Editor. A clean load confirms the contract is sound. We call out the remaining manual checks—naming, field descriptions, authentication notes—so stakeholders know exactly what to review next.”

## Storyboard Actions
- **00:00-00:22 – Slide 1**  
  Show VS Code with `requirements.md` appearing line by line; zoom on key sentences about simplicity and payments.
- **00:22-00:48 – Slide 2**  
  Split view: requirements on the left, Copilot chat drafting `plan.md` on the right; animate bullet points appearing.
- **00:48-01:10 – Slide 3**  
  Overlay `feedback.md` text in Copilot chat, then cut to the revised plan highlighting pagination and error response steps.
- **01:10-01:38 – Slide 4**  
  Transition to `spec/banking-api.yaml`; scroll through `paths` and `components.schemas`, pausing on example objects.
- **01:38-02:00 – Slide 5**  
  Drag-and-drop the YAML into Swagger Editor; display the “Valid” banner and a checklist panel with remaining human review notes.
