# Narration Script – OpenAPI Modeling Demo

## Segment 1 · Slide 1 · 00:00-00:22
We start every contract design by writing the problem in plain language. This brief captures the banking accounts, transactions, and payment flows we want, and keeps the ask grounded in a lightweight, demo-ready scope. By clarifying authentication and data expectations here, Copilot has everything it needs to stay on target.

## Segment 2 · Slide 2 · 00:22-00:48
Instead of jumping straight to YAML, we ask Copilot to produce a plan. That plan structures the work: define metadata, model accounts and transactions, set up payment workflows, and verify the output. This step proves Copilot understands our intent before it touches the spec.

## Segment 3 · Slide 3 · 00:48-01:10
A quick review shows the plan is close, but we still need pagination metadata and robust error modeling. We drop that feedback into Copilot, and it updates the steps and acceptance criteria. This is where human judgment keeps the model aligned with real integration needs.

## Segment 4 · Slide 4 · 01:10-01:38
With the plan locked, Copilot generates spec slash banking dash api dot yaml. Notice how it reuses schemas for accounts, transactions, and payments, and embeds approachable examples. The structure mirrors the steps we approved, so every section is easy to audit and extend later.

## Segment 5 · Slide 5 · 01:38-02:00
Finally, we validate the YAML in Swagger Editor. A clean load confirms the contract is sound. We call out the remaining manual checks—naming, field descriptions, authentication notes—so stakeholders know exactly what to review next.
