# Banking API Brief

Create prompt `api-design-prompt.md` that will create YAML specification in file `bank-api.yaml` based on OpenAPI schema (find it on the internet and validate output yaml vs. schema using python)

Here are my requirements:

I'd like to design a simple Banking API that combines basic open banking features with payments that customers of Canadian Bank can use to do reporting and payments.

It should let users view their bank accounts, check balances, and see recent transactions. 

I also want an endpoint to initiate a payments from accounts, but nothing too complex. 

As payment methods we can use Interac Send, Iterac Request to pay, ACH Credit, ACH Debit, Wire (international with IBAN/ABA depending on the country of destination), Bill Payment (corporate creditor id)

In general apart from Interac Send all other APIs are async so client will need to provide webhook in registration endpoint to receive status updates for payments initiated.

each Payment must have unique payment-id (UUID).

Think of it as a lightweight version of open banking mixed with a simplified PAIN.001 style payment message. 

Only include the most common attributes people actually use — like debtor, creditor, amount, currency, and reference. For PAIN.001 initiator would be debtor and for PAIN.008 (request to pay) intitator would be creditor. As a bank we will have info about our clients using those APIs.

Assume that transactions have additional remmitance data (details of the debtor or creditor depending if the payment is inbound (credit) or outbound (debit)). In addition interest and fee transactions can have additional data (for example interest accrual per day depending on the closing balance, or breakdown for fees). 

Batch outgoing payments like ACH can have mutiple payments making up the debit total. 

Same goes for pre-approved debit batch (credit shows on client account and it is made up of mutiple credit amounts per debtor with additional remmitance data)

Also allow analtical queries where for example list of accounts can be coverted to specified base currency based on FX rate for specific date (or spot rate if now)

Also summaries by account type (deposit, line of credit, mortgage , investment - grouped into assets and liablities and per currency type). Provide conversion to base currency (Default CAD)

Avoid overly detailed or confusing ISO schemas. 

The goal is to make something clear and understandable for developers not experts in ISO schemas - names should make sense to the end user based on how we usually speak about things rahter than technical or overly SME language.

All endpoints should have realistic examples and ample description of the functionality.

Define all possible reponse types based on validations (HTTP 4xx)

Create ability to send batch of payments as well. This operation should be async with additional endpoint to check on status.

Authentication will be Ouath with JWT access tokens.

Make sure endpoints are logically grouped and responses are easy to read. 

Overall, it should feel like a realistic but simplified banking API that could be extended later.
