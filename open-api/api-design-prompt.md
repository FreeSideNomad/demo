# Banking API Design Prompt

Create a comprehensive OpenAPI 3.1 YAML specification for a Canadian Banking API that combines open banking features with payment capabilities.

## API Overview

Design a RESTful Banking API that allows customers of a Canadian Bank to:
- View account information, balances, and transactions
- Initiate various types of payments
- Perform analytical queries with currency conversion
- Access account summaries grouped by type and currency

## Technical Requirements

### OpenAPI Specification
- Use OpenAPI 3.1 specification
- Include complete schemas, parameters, responses, and examples
- Use clear, developer-friendly naming (avoid overly technical ISO jargon)
- Group endpoints logically using tags
- Include detailed descriptions for all operations

### Authentication
- OAuth 2.0 with JWT access tokens
- Define security schemes in the specification
- Apply security requirements to all endpoints

## Core Features

### 1. Account Management

**Endpoints:**
- GET /accounts - List all accounts
- GET /accounts/{accountId} - Get specific account details
- GET /accounts/{accountId}/balance - Get account balance
- GET /accounts/{accountId}/transactions - Get transaction history

**Account Types:**
- Deposit accounts
- Line of credit
- Mortgage
- Investment accounts

**Transaction Details:**
- Include remittance data (debtor/creditor information)
- Support for interest transactions with daily accrual breakdown
- Support for fee transactions with fee breakdown
- Batch transaction support (e.g., ACH batches showing multiple payments)

### 2. Payment Initiation

**Payment Methods:**

1. **Interac Send** (synchronous)
   - Immediate payment processing
   - No webhook required

2. **Interac Request to Pay** (asynchronous)
   - Initiator is the creditor
   - Webhook for status updates

3. **ACH Credit** (asynchronous)
   - Support for batch payments
   - Webhook for status updates

4. **ACH Debit** (asynchronous)
   - Support for pre-approved debit batches
   - Webhook for status updates

5. **Wire Transfer** (asynchronous, international)
   - Support IBAN for European destinations
   - Support ABA for US destinations
   - Webhook for status updates

6. **Bill Payment** (asynchronous)
   - Corporate creditor ID
   - Webhook for status updates

**Payment Attributes:**
- payment-id (UUID) - unique identifier for each payment
- debtor information (name, account)
- creditor information (name, account/details)
- amount (decimal)
- currency (ISO 4217 code)
- reference/description
- payment method type
- status (for async payments: pending, processing, completed, failed)

**Endpoints:**
- POST /payments - Initiate a single payment
- POST /payments/batch - Initiate batch payments (async)
- GET /payments/{paymentId} - Get payment status
- GET /payments/{paymentId}/status - Check batch payment status
- POST /webhooks/register - Register webhook URL for payment status updates

### 3. Analytical Queries

**Currency Conversion:**
- GET /accounts/summary - Get accounts with currency conversion
- Query parameters:
  - baseCurrency (default: CAD)
  - fxDate (specific date or 'spot' for current rate)
  - accountTypes (filter by type)

**Account Summaries:**
- Group accounts by type (assets vs liabilities)
- Group by currency type
- Provide totals in base currency
- Support conversion to specified base currency using FX rates

**Endpoints:**
- GET /analytics/accounts/summary - Account summary with grouping and conversion
- GET /analytics/accounts/by-type - Accounts grouped by type (assets/liabilities)
- GET /analytics/accounts/by-currency - Accounts grouped by currency

## Data Models

### Key Schemas to Define:

1. **Account**
   - accountId, accountNumber, accountType, currency, status, openDate

2. **Balance**
   - availableBalance, currentBalance, currency, asOfDate

3. **Transaction**
   - transactionId, date, amount, currency, type (credit/debit)
   - remittanceData (debtor or creditor info based on type)
   - additionalData (for interest/fee breakdowns)
   - batchInfo (for batch transactions)

4. **Payment**
   - paymentId, paymentMethod, status, debtor, creditor
   - amount, currency, reference, createdDate, completedDate

5. **PaymentBatch**
   - batchId, totalAmount, currency, paymentCount
   - payments array, status, createdDate

6. **Debtor/Creditor**
   - name, accountNumber, bankInfo (for wire transfers: IBAN/ABA)
   - address (for international transfers)

7. **RemittanceData**
   - For credits: creditor details
   - For debits: debtor details

8. **WebhookRegistration**
   - webhookUrl, events, status

9. **FXRate**
   - fromCurrency, toCurrency, rate, effectiveDate

10. **AccountSummary**
    - byType (assets, liabilities with subtotals)
    - byCurrency (totals per currency)
    - convertedTotal (in base currency)

## Response Codes

Define all HTTP response codes:

### Success Responses
- 200 OK - Successful GET requests
- 201 Created - Successful POST requests (payment created)
- 202 Accepted - Async operation accepted (batch payments)

### Client Error Responses (4xx)
- 400 Bad Request - Invalid request format/parameters
  - Missing required fields
  - Invalid currency code
  - Invalid amount (negative, too many decimals)
  - Invalid account number format
- 401 Unauthorized - Missing or invalid authentication token
- 403 Forbidden - Insufficient permissions for the account/operation
- 404 Not Found - Account, payment, or transaction not found
- 409 Conflict - Duplicate payment ID or conflicting operation
- 422 Unprocessable Entity - Business rule violations
  - Insufficient funds
  - Account closed or frozen
  - Invalid payment method for account type
  - Invalid creditor information
- 429 Too Many Requests - Rate limit exceeded

### Server Error Responses (5xx)
- 500 Internal Server Error - Unexpected server error
- 503 Service Unavailable - Temporary service outage

## Examples

Include realistic examples for:
- Each endpoint request and response
- Different payment methods with appropriate attributes
- Transaction lists with various types (standard, interest, fees, batch)
- Currency conversion scenarios
- Account summaries with grouping
- Error responses for common validation scenarios

## Additional Requirements

1. Use clear field names that make sense to developers (e.g., "accountNumber" instead of technical ISO codes)
2. Include ample descriptions for all fields, parameters, and operations
3. Make webhook registration explicit with clear event types
4. Support pagination for list endpoints (accounts, transactions)
5. Include filtering and sorting options where appropriate
6. Use ISO standards where sensible (currency codes, country codes) but avoid overly complex ISO schemas
7. Make the API extensible for future enhancements
8. Include request/response content type (application/json)
9. Use consistent error response format across all endpoints

## Output Format

Generate a complete, valid OpenAPI 3.1 YAML specification file that:
- Validates against the OpenAPI 3.1 JSON Schema
- Is well-formatted and readable
- Includes all components (schemas, parameters, responses, security schemes)
- Contains comprehensive examples for every endpoint
- Documents all possible response codes with descriptions
- Groups related endpoints using tags
- Follows RESTful best practices
