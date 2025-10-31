Create a prompt-demo-prompt.md

that will cover creating of 4 demos:

For each of the demos we need to generate following assets:
- prompts that will be used for the demo (.md files)
- manual instructions to Github Copilot (type->'{text}')
- narrative that will be converted into voice by OpenAI api (text of the narrative will be reviewed before execution)
- story board (just placehodlers with actions [Show VS Code IDE, paste following into Copilot text box: "" click on go. Show results by opening {file-name".md ])
  - story board will tie with narrative so [00:00- 00:30] Narrative: ... Story Board -[00:00-00:30] Slide 1 [00:30-00:50] Recording : []

1. Create OpenApi spec

This demo will start with narration (voice over with slides) that demostrates three basic techniques:

- creating prompt file with initial set of requirements (**requirements.md**) that instructs LLM (Github Copilot) to create prompt file **plan.md** where those requirements are expanded into full instruction for LLM to generate OpenAPI model based on OpenApi schema.
- review of the **plan.md** and feedback using Github Copilot
- Instruction to execute **plan.md** are reviewing results in Swagger.io UI

Here is the actual text of **requirements.md**:

```
I’d like to design a simple Banking API that combines basic open banking features with payments. It should let users view their bank accounts, check balances, and see recent transactions. I also want an endpoint to initiate a payment between accounts, but nothing too complex. Think of it as a lightweight version of open banking mixed with a simplified PAIN.001 style payment message. Only include the most common attributes people actually use — like debtor, creditor, amount, currency, and reference. Avoid overly detailed or confusing ISO schemas. The goal is to make something clear and understandable for demos and quick integrations. Keep authentication simple, maybe just API keys or basic OAuth. Make sure endpoints are logically grouped and responses are easy to read. Overall, it should feel like a realistic but simplified banking API that could be extended later.
```
