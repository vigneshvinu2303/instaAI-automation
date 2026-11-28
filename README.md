# InstaAI – AI-Powered Instagram Comment Automation

**Automate Instagram comment responses using Python, Artificial Intelligence, and the Instagram Graph API.**

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask-black.svg)](https://flask.palletsprojects.com/)
[![Ollama](https://img.shields.io/badge/AI-Ollama-white.svg)](https://ollama.com/)
[![Database](https://img.shields.io/badge/Database-SQLite-blue.svg)](https://www.sqlite.org/)

## 1. Overview

InstaAI is a Python-based application that automates Instagram comment handling using Artificial Intelligence.

Managing comments manually can become time-consuming when an Instagram account receives a large number of interactions. InstaAI aims to simplify this process by receiving comment notifications, processing the comments, generating relevant AI-powered responses, and integrating with Instagram to publish public replies.

The application uses a locally hosted AI model through Ollama, a Flask backend, Meta Webhooks, the Instagram Graph API, and SQLite.

It also supports generating private-message reply drafts.

### The problem

Responding to every Instagram comment manually takes time and makes it difficult to maintain consistent engagement.

### The solution

InstaAI connects Instagram comment events with an AI-powered response engine to automate the comment-response workflow.

### Example

**Incoming Instagram comment:**

> Amazing product! Love it.

**AI-generated response:**

> Thank you so much! We're glad you love it!

The generated public response can be published through the configured Instagram API workflow.

## 2. Key Features

- **Instagram integration:** Connects with Instagram through Meta's platform.
- **Webhook handling:** Receives Instagram comment notifications.
- **AI-powered responses:** Generates relevant comment replies using Ollama.
- **Automatic comment replies:** Supports publishing public replies through the Instagram Graph API.
- **Private-message drafts:** Generates suggested private responses.
- **Webhook security:** Validates incoming webhook signatures.
- **Duplicate prevention:** Avoids processing the same comment repeatedly.
- **Database management:** Stores comment information and processing status using SQLite.
- **Dashboard:** Provides an interface for viewing application activity.

Feature availability depends on the current implementation, configuration, and Meta permissions.

## 3. How It Works

### Simple workflow

1. Someone comments on an Instagram post.
2. Instagram sends a notification to the configured webhook.
3. InstaAI receives and validates the notification.
4. The application processes the comment.
5. Ollama generates a suitable response.
6. The Instagram Graph API is used to publish the public reply.
7. The application records the processing result in SQLite.

### Technical architecture

```text
                 Instagram
                     |
                     v
               User Comment
                     |
                     v
                Meta Webhook
                     |
                     v
             Cloudflare Tunnel
                     |
                     v
                Flask Server
                     |
                     v
             Webhook Validation
                     |
                     v
              Comment Processor
                     |
                     v
                 Ollama AI
                     |
                     v
              Generate Reply
                     |
                     v
             Instagram Graph API
                     |
                     v
              Publish Reply
                     |
                     v
                SQLite DB
```

Ollama handles local AI inference. Instagram communication requires an internet connection and valid Meta API credentials.

## 4. My Technical Contribution

The project involves the development and integration of the following components:

- Python backend development using Flask.
- Instagram integration through Meta's developer platform.
- Webhook verification and request signature validation.
- AI model integration using Ollama.
- AI-powered comment response generation.
- SQLite database operations.
- Duplicate comment detection.
- Instagram Graph API communication.
- Application testing, debugging, and integration.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Application server and webhook handling |
| Meta Webhooks | Instagram event notifications |
| Instagram Graph API | Instagram communication |
| Ollama | Local AI inference |
| Ollama language model | Response generation |
| SQLite | Persistent data storage |
| Requests | HTTP communication |
| python-dotenv | Environment configuration, if used |
| Cloudflare Tunnel | Local webhook testing |
| Git and GitHub | Version control |

## 6. Project Structure

The main application components are:

```text
instaAI-automation/
│
├── app.py
├── ai_engine.py
├── database.py
│
├── config/
│   └── settings.env
│
├── templates/
│
├── tests/
│
├── .gitignore
└── README.md
```

Additional files may be present depending on the current development version.

### Main components

**app.py**

Responsible for the Flask application, webhook handling, request validation, and coordination between application components.

**ai_engine.py**

Handles communication with Ollama and AI response generation.

**database.py**

Manages SQLite database initialization, comment storage, and duplicate detection.

**config/**

Contains local application configuration. Sensitive configuration files should never be committed to GitHub.

**templates/**

Contains the HTML templates used by the application interface.

**tests/**

Contains automated tests for application functionality.

## 7. Prerequisites

Before installing InstaAI, make sure you have:

- Python 3 installed.
- Git installed.
- Ollama installed.
- An eligible Instagram Professional account.
- A Meta Developer account.
- A configured Meta application.
- Required Instagram API permissions.
- An internet connection.

Useful resources:

- [Python Downloads](https://www.python.org/downloads/)
- [Git Downloads](https://git-scm.com/downloads)
- [Ollama](https://ollama.com/)
- [Meta for Developers](https://developers.facebook.com/)
- [Instagram Platform Documentation](https://developers.facebook.com/docs/instagram-platform/)
- [Cloudflare Tunnel Documentation](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/)

## 8. Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/vigneshvinu2303/instaAI-automation.git
```

Navigate to the project directory:

```bash
cd instaAI-automation
```

### Step 2: Create a virtual environment

```bash
python3 -m venv venv
```

Activate the environment.

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Step 3: Install dependencies

If the repository contains `requirements.txt`:

```bash
pip install -r requirements.txt
```

If it does not, install the dependencies listed in the project's dependency configuration before running the application.

### Step 4: Install Ollama

Download Ollama:

https://ollama.com/download

Verify the installation:

```bash
ollama --version
```

Download the AI model configured by the application.

For example:

```bash
ollama pull llama3.2:3b
```

Check the installed models:

```bash
ollama list
```

**Note:** The model name must match the model configured in the application. The example above should not be used unless the application is configured to use it.

## 9. Meta Developer Configuration

InstaAI requires Meta's developer platform to communicate with Instagram.

### Setup steps

1. Create a Meta Developer account.
2. Create a Meta application.
3. Configure the Instagram API product.
4. Connect an eligible Instagram Professional account.
5. Configure the required API permissions.
6. Generate the required access token.
7. Obtain the Instagram account ID.
8. Configure the webhook callback URL.
9. Set up webhook verification.
10. Subscribe to the required Instagram comment events.

Official documentation:

https://developers.facebook.com/docs/instagram-platform/

Meta may require additional permissions, account eligibility, app review, or access configuration depending on the integration.

## 10. Environment Configuration

Keep application credentials in a local environment configuration file.

For this project, the configuration file is:

```text
config/settings.env
```

Example configuration template:

```env
WEBHOOK_VERIFY_TOKEN=your_verification_token
META_APP_SECRET=your_meta_app_secret
INSTAGRAM_ACCESS_TOKEN=your_access_token
INSTAGRAM_ACCOUNT_ID=your_instagram_account_id
INSTAGRAM_USERNAME=your_instagram_username
```

These are illustrative variable names. Use the exact names expected by the current application code.

Never upload real access tokens, passwords, or secret keys to GitHub.

## 11. Running the Application

### Step 1: Start Ollama

Ensure the Ollama service is running.

If required, start it from another terminal:

```bash
ollama serve
```

### Step 2: Start Flask

From the project directory:

```bash
python app.py
```

The local application should be available at the configured Flask address, typically:

```text
http://127.0.0.1:5000
```

### Step 3: Start Cloudflare Tunnel

For local webhook testing, open another terminal:

```bash
cloudflared tunnel --url http://localhost:5000
```

Cloudflare Tunnel provides a temporary HTTPS URL that can be used as the Meta webhook callback address.

### Step 4: Configure the webhook

Use the generated HTTPS URL and the application's webhook route in your Meta Developer application.

Complete webhook verification and subscribe to the required comment events.

### Step 5: Test the workflow

1. Add a test comment to an eligible Instagram post.
2. Verify that the webhook receives the event.
3. Check whether the application processes the comment.
4. Verify AI response generation.
5. Verify public reply publishing, if configured.
6. Check the stored record in SQLite.

## 12. API and Webhook Documentation

InstaAI communicates with Instagram using Meta's API and receives events through Flask webhook endpoints.

### Webhook responsibilities

- Verify Meta webhook subscription requests.
- Receive incoming Instagram events.
- Validate webhook request signatures.
- Process supported comment events.
- Prevent duplicate processing.
- Trigger AI response generation.
- Communicate with Instagram for public reply publishing.

### API endpoint documentation

The exact endpoint paths, HTTP methods, request formats, and response structures should be documented from the current Flask route definitions in `app.py`.

For each endpoint, document:

| Field | Description |
|---|---|
| Endpoint | Route path |
| Method | GET or POST |
| Purpose | What the endpoint does |
| Request | Expected headers and payload |
| Response | Successful response |
| Errors | Possible failure responses |

Do not assume an endpoint exists unless it is implemented in the application.

## 13. AI Model Integration

InstaAI uses Ollama to run language models locally.

### Why Ollama?

- Runs AI models on the local machine.
- Does not require a paid hosted LLM API for local inference.
- Supports different language models.
- Provides a local API for application integration.

### Change the model

Ollama supports multiple models.

To download another model:

```bash
ollama pull llama3.2:3b
```

To run it:

```bash
ollama run llama3.2:3b
```

The model configured in the application's AI integration must match the downloaded model.

AI output quality depends on the model, prompt, available system resources, and input comment.

## 14. Database

InstaAI uses SQLite for local application data storage.

The database is responsible for maintaining comment-related records and processing information.

The database documentation should cover:

- Database initialization.
- Table names and schemas.
- Instagram comment IDs.
- Original comment content.
- Generated responses.
- Processing status.
- Timestamps.
- Duplicate prevention.

The exact schema is defined in `database.py`.

## 15. Dashboard

The application includes a web interface for viewing application activity.

The dashboard documentation should describe the actual available functionality, such as:

- Comment activity.
- Generated responses.
- Processing status.
- Stored comment records.
- Application status.

## 16. Testing

Testing is important to verify the application before using it with a real Instagram account.

Recommended validation areas:

- Flask application startup.
- Webhook verification.
- Valid webhook signature.
- Invalid webhook signature.
- Comment event processing.
- Duplicate comment detection.
- Ollama response generation.
- Database record creation.
- Instagram API communication.
- Public reply publishing.

If the project uses pytest and has its dependencies configured, run:

```bash
python -m pytest
```

Add test-specific setup instructions once the test suite is documented.

## 17. Troubleshooting

| Problem | Possible solution |
|---|---|
| Flask application does not start | Verify Python dependencies and configuration |
| Ollama connection error | Check that the Ollama service is running |
| Model not found | Download the configured model |
| Webhook verification failure | Check the callback URL and verification token |
| Invalid webhook signature | Verify the Meta App Secret and request signature |
| Instagram API error | Check access token, permissions, and account eligibility |
| Duplicate comment ignored | Check the existing comment ID in SQLite |
| Webhook not receiving events | Verify Meta subscriptions and Cloudflare Tunnel |
| AI response timeout | Check system resources and model availability |

## 18. Security and Privacy

- Keep API credentials in local environment files.
- Never commit secrets to GitHub.
- Validate incoming webhook signatures.
- Use only the required Meta API permissions.
- Avoid exposing access tokens in application logs.
- Protect locally stored comment information.
- Follow Meta's platform policies.

Although AI inference runs locally through Ollama, Instagram comment data is received through Meta's services and API communication requires internet access.

## 19. Limitations

- The application requires an active Instagram integration and valid API permissions.
- The local server must be running to receive webhook events.
- Cloudflare Quick Tunnels are intended for development and testing, not guaranteed production availability.
- AI responses may require prompt adjustments.
- Model performance depends on local system resources.
- Private-message reply generation does not imply automatic DM delivery.
- Production deployment requires additional availability, monitoring, security, and operational considerations.

## 20. Future Improvements

Potential enhancements include:

- Support for multiple Instagram accounts.
- Customizable AI response styles.
- Advanced comment analytics.
- Improved dashboard and reporting.
- Background job processing.
- Improved monitoring and error notifications.
- Production deployment.
- Additional automated tests.

These are potential improvements and should not be considered existing features unless implemented.

## 21. Contributing

Contributions, suggestions, and bug reports are welcome.

To contribute:

1. Fork the repository.
2. Clone your fork.
3. Create a new feature branch.
4. Implement your changes.
5. Run the relevant tests.
6. Commit your changes.
7. Open a pull request.

Please include a clear description of the changes in your pull request.

## 22. License

A license has not yet been specified.

Before reusing, modifying, or distributing this project, check the repository for an applicable license. A license should be added to clarify the permissions granted to other developers.

## 23. Acknowledgements

- [Meta for Developers](https://developers.facebook.com/)
- [Ollama](https://ollama.com/)
- [Flask](https://flask.palletsprojects.com/)
- [SQLite](https://www.sqlite.org/)
- [Cloudflare](https://www.cloudflare.com/)

## 24. Project Information

**Project:** InstaAI

**Category:** Python | Artificial Intelligence | Automation | API Integration

**Repository:** https://github.com/vigneshvinu2303/instaAI-automation

**Author:** Vignesh YR

---

*InstaAI is an independent development project. Instagram and Meta are trademarks of their respective owners. This project is not affiliated with or endorsed by Meta.*