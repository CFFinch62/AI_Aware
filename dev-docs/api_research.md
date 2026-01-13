# Research Findings: AI Usage APIs

## Summary
Most AI providers offer usage APIs for **Developer/Organization** accounts (paying per token) but **not** for **Consumer** subscriptions (Flat monthly fee like ChatGPT Plus or Claude Pro).

## Provider Details

### 1. OpenAI (API Platform)
-   **Availability**: Yes, for API usage.
-   **Endpoint**: `GET https://api.openai.com/v1/organization/usage/completions` (and Costs API).
-   **Auth**: Bearer Token (API Key).
-   **Feasibility**: High. Can track token usage.

### 2. Anthropic (Console)
-   **Availability**: Yes, for Organization/API accounts.
-   **Endpoint**: Usage & Cost Admin API.
-   **Limitation**: Not available for individual "Claude Pro" web subscribers.
-   **Feasibility**: High for API users, Low for Pro users.

### 3. Google Gemini (Vertex AI / AI Studio)
-   **Availability**: Yes, via Google Cloud Billing/Monitoring APIs.
-   **Complexity**: High. Requires OAuth2/Service Account credentials, not just a simple API Key.
-   **Feasibility**: Moderate. Might be overkill for a simple dashboard unless using AI Studio specifically.

### 4. GitHub Copilot, Windsurf, Cursor
-   **Availability**: NO for individual accounts.
-   **Enterprise**: Yes, for Business/Enterprise admins.
-   **Feasibility**: Low for personal use.


### 5. Augment Code
-   **Availability**: NO for individual usage stats via API.
-   **Details**: Context Engine SDK exists but is for code indexing, not billing/usage.
-   **Feasibility**: Low.

### 6. Cursor
-   **Availability**: NO for Pro usage.
-   **Details**: Usage is credit-based. "Max Mode" is token-based. No public API for personal billing stats.
-   **BYOK**: If interacting via "Own Keys", users can track usage via the OpenAI/Anthropic/Google dashboards directly.
-   **Feasibility**: Low (unless using BYOK, then track via provider).

### 7. Windsurf (Codeium)
-   **Availability**: NO for individuals.
-   **Details**: Enterprise API exists for team usage/configs (`codeium.com/api/v1/`).
-   **Feasibility**: Low for personal use.

## Recommendation
Implement a **Plugin/Integration System** where the user can manually configure API access if they have it.
-   Add "Integration" tab to Account Details.
-   Allow selecting "Provider" (OpenAI, Anthropic, Custom/None).
-   Input "API Key" / "Org ID".
-   App attempts to fetch current month's usage.
