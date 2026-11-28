# InstaAI – AI-Powered Instagram Comment Automation

**An AI-powered application that automates Instagram comment handling using Python, Flask, Ollama, and Meta's Instagram Graph API.**

## Overview

Managing Instagram comments manually can become time-consuming, especially when an account receives a large number of comments.

InstaAI is a Python-based automation project designed to simplify this process. It receives Instagram comment notifications, processes incoming comments, uses a locally hosted AI model to generate relevant responses, and integrates with Instagram's API to publish public comment replies.

The application also supports generating private-message reply drafts.

The project combines backend development, API integration, webhook processing, local AI inference, and database management in one application.

### The Problem

Responding to every Instagram comment manually takes time and makes it difficult to maintain consistent engagement.

### The Solution

InstaAI automates the comment-response workflow by connecting Instagram events with an AI-powered response engine.

### Example

**Incoming Instagram comment:**

> "Amazing product! Love it."

**AI-generated response:**

> "Thank you so much! We're glad you love it."

The application can process the comment and publish the generated public reply through the configured Instagram API workflow.

## Key Features

- **Automated comment processing:** Receives Instagram comment events through Meta Webhooks.
- **AI-powered replies:** Generates relevant responses using a locally hosted Ollama model.
- **Instagram integration:** Communicates with Instagram through the Meta Graph API.
- **Webhook security:** Validates incoming webhook signatures.
- **Duplicate prevention:** Uses SQLite to prevent repeated processing of the same comment.
- **Comment tracking:** Stores original comments, generated replies, and processing status.
- **Private-message drafts:** Generates suggested private responses without automatically sending them.

## My Technical Contribution

This project involves the development and integration of:

- Python backend application using Flask.
- Meta Instagram Webhook integration.
- Webhook verification and HMAC-SHA256 signature validation.
- Local AI model integration through Ollama.
- SQLite database operations and duplicate detection.
- Instagram Graph API integration for public comment replies.
- Application testing and debugging.

## Architecture

```text
Instagram Account
       |
       v
New Comment
       |
       v
Meta Webhook
       |
       v
Flask Backend
       |
       v
Webhook Validation
       |
       v
Comment Processing
       |
       v
Ollama AI Model
       |
       v
Generate Response
       |
       v
Instagram Graph API
       |
       v
Publish Comment Reply
       |
       v
SQLite Database
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web application and webhook handling |
| Meta Webhooks | Instagram event notifications |
| Instagram Graph API | Instagram communication |
| Ollama | Local AI model execution |
| Qwen 2.5 1.5B | Configured AI language model |
| SQLite | Persistent data storage |
| Cloudflare Tunnel | Local webhook testing |
| Git and GitHub | Version control |

---

## Technical Documentation

The following sections cover installation, configuration, API endpoints, database structure, webhook processing, testing, security, troubleshooting, and contribution guidelines.

