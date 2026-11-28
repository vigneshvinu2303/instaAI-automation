# InstaAI — AI-Powered Instagram Comment Automation

## 1. Project overview

InstaAI is a Python application designed to automate responses to comments on an Instagram Business account. It receives comment events through Meta webhooks, generates responses using a locally hosted language model, and can publish replies through the Instagram API.

**Primary objective:** reduce repetitive manual work, improve response time, and provide a consistent starting point for social-media engagement.

## 2. Business problem

Businesses may receive many comments on Instagram posts. Responding manually can be time-consuming and may lead to delayed or inconsistent engagement.

InstaAI aims to automate the initial response workflow:

- Detect new comments.
- Generate a context-aware suggested response.
- Publish the response through the Instagram API.
- Store activity for review and troubleshooting.

## 3. Architecture

```text
Instagram comment
       |
       v
Meta webhook
       |
       v
Cloudflare Quick Tunnel
       |
       v
Flask application
       |
       +--> Validate webhook signature
       |
       +--> Check for duplicate comment
       |
       v
Local Ollama model (Qwen 2.5 1.5B)
       |
       v
Generate public reply
       |
       v
Instagram Graph API
       |
       v
Publish reply and record result in SQLite
```

## 4. Technology stack

| Component | Technology | Purpose |
|---|---|---|
| Programming language | Python | Application logic |
| Web framework | Flask | Webhook and HTTP endpoints |
| Social platform integration | Meta Instagram API | Receive comment events and publish replies |
| Webhook transport | Cloudflare Quick Tunnel | Expose the local Flask endpoint for testing |
| AI runtime | Ollama | Run the language model locally |
| AI model | Qwen 2.5 1.5B | Generate text replies |
| Database | SQLite | Store comments, replies, and processing status |
| Frontend | HTML, CSS, JavaScript | Dashboard and activity history |

## 5. End-to-end workflow

1. A user comments on a post belonging to the connected Instagram Business account.
2. Meta sends a webhook event to the configured callback URL.
3. Cloudflare Tunnel forwards the request to the local Flask application.
4. Flask validates the webhook signature.
5. The application checks the comment ID to avoid duplicate processing.
6. The comment is sent to Ollama, which generates a reply locally.
7. The application submits the reply using the Instagram API.
8. The application records the comment, generated reply, and processing status in SQLite.

## 6. Implementation details

### Webhook integration

- Flask provides the webhook endpoint.
- A GET route handles Meta's webhook verification challenge.
- A POST route receives comment events.
- HMAC-SHA256 signature validation is used to verify incoming webhook requests.
- The `comments` webhook field is subscribed in the Meta developer dashboard.

### AI integration

- Ollama runs locally on the development Mac.
- The configured model is `qwen2.5:1.5b`.
- Python sends the comment text to Ollama and receives generated text.
- Separate generation functions exist for public replies and private-message drafts.

### Database

- SQLite stores comment and response records.
- Comment IDs are used to prevent duplicate processing.
- Processing states include values such as `processing`, `replied`, and `failed`.

### Publishing

- The application contains logic to submit a public reply through the Instagram API.
- The live end-to-end workflow still needs a successful test confirming that a real webhook comment is received, processed, and replied to.

## 7. Current implementation status

| Feature | Status |
|---|---|
| Meta Developer application setup | Completed |
| Instagram account authentication | Verified |
| Instagram account access | Verified |
| Instagram post comment retrieval | Verified |
| Local Ollama integration | Working |
| Flask webhook endpoint | Implemented |
| Webhook signature validation | Tested |
| Meta webhook callback verification | Successful |
| `comments` webhook subscription | Configured |
| Automatic public-reply logic | Implemented; live end-to-end test pending |
| SQLite activity logging | Implemented |
| Private DM automation | Not yet implemented / pending validation |

> **Status note:** The project has a working prototype and verified individual integrations. Do not describe the complete automatic publishing workflow as production-ready until a real comment has successfully triggered and published a reply.

## 8. Cost model

The current local prototype is designed to avoid paid AI inference and paid cloud hosting.

| Component | Expected software/API cost |
|---|---:|
| Python | ₹0 |
| Flask | ₹0 |
| Ollama | ₹0 |
| Qwen 2.5 1.5B model | ₹0 |
| SQLite | ₹0 |
| HTML, CSS, JavaScript | ₹0 |
| Cloudflare Quick Tunnel | ₹0 for the free temporary tunnel |
| Meta Instagram API | No per-request API fee expected for the supported API usage |

**Important cost qualifications:**

- The Mac, internet connection, and electricity are still required for local operation.
- Cloudflare Quick Tunnels are temporary and do not provide a guaranteed always-on service.
- If the Mac sleeps, shuts down, or the Flask/tunnel process stops, local automation pauses.
- Continuous 24/7 operation may require hosting, which could introduce infrastructure costs.
- Meta may require app review or additional eligibility steps for certain permissions and production use cases. These are separate from per-request API charges.
- Pricing and platform policies can change; verify current terms before a production deployment.

## 9. Business benefits

- Reduces repetitive manual comment handling.
- Can improve response time.
- Provides a consistent initial response workflow.
- Avoids paid third-party AI inference in the current local setup.
- Maintains an activity history for monitoring and troubleshooting.
- Provides a foundation for more advanced customer-engagement automation.

## 10. Future enhancements

1. Implement and validate private replies/DMs in accordance with Meta's messaging rules.
2. Add sentiment analysis for positive, neutral, and negative comments.
3. Escalate complaints or sensitive queries to a human operator.
4. Add configurable manual approval as an option.
5. Support multiple Instagram accounts where permitted.
6. Add analytics for comment volume, response rate, and processing failures.
7. Add secure configuration management, access controls, and operational monitoring.
8. Consider cloud deployment for continuous availability after the prototype is validated.

## 11. Manager-ready project explanation

> I am developing an application called InstaAI to automate Instagram comment responses using AI.
>
> The application is built with Python and Flask and integrates with the Meta Instagram API through webhooks. When a comment event is received, the application validates the request, checks for duplicate processing, and sends the comment to a locally hosted language model through Ollama.
>
> The model generates a response, which the application can publish through the Instagram API. Comment and response details are stored in SQLite for tracking.
>
> A key aspect of the prototype is that AI inference runs locally, avoiding paid third-party AI inference services. The individual integrations have been tested, and the next milestone is to validate the complete live workflow from a real Instagram comment through to automatic publication.

## 12. Suggested project role description

**Python Automation Developer — AI Integration and API Automation**

Relevant skills demonstrated:

- Python application development
- REST API integration
- Webhook implementation
- HMAC request-signature validation
- Local LLM integration
- SQLite database operations
- Duplicate-event handling
- Error handling and debugging
- End-to-end workflow automation
- Local service and tunnel configuration
