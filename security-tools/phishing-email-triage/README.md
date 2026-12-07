# Phishing Email Triage

An educational Python command-line tool for static triage of synthetic `.eml` messages.

The tool reads local email samples, displays selected headers and plain-text bodies, extracts HTTP and HTTPS URLs, and defangs the URLs in its output.

## Features

- Reads `.eml` files from `data/samples/`.
- Displays the `From`, `Reply-To`, and `Subject` headers.
- Reads the plain-text message body.
- Finds HTTP and HTTPS URLs in the body.
- Defangs displayed URLs to reduce accidental clicks.
- Processes all `.eml` samples in the folder.

## Safety and scope

This project uses fictional training messages and domains. It reads local files only.

The tool does not open URLs, make network requests, download files, or execute attachments. A difference between `From` and `Reply-To`, or a URL in a message, is an indicator for review, not proof of phishing.

The sample messages include an `Authentication-Results` header, but this version does not validate or interpret it. In real email analysis, that header should only be trusted when its source is within a known trust boundary.

## Requirements

- Python 3.9 or later.
- No third-party packages are required.

The tool uses Python's standard library, so a `requirements.txt` file is not needed.

## Project structure

```text
phishing-email-triage/
├── README.md
├── data/
│   └── samples/
│       ├── benign.eml
│       └── suspicious.eml
├── reports/
└── src/
    └── email_triage.py