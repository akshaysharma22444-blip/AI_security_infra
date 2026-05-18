"""
pii_detector.py

Enterprise PII Detection Engine

Purpose:
Detect sensitive information in:
- Prompts
- AI responses
- Logs
- User input

Why important?

AI systems must prevent exposure of:
- Emails
- Passwords
- API keys
- Tokens
- Financial information
- Personal data

This simulates enterprise-grade
AI data governance.
"""

import re


def detect_pii(text: str):
    """
    Main PII detection workflow.
    """

    findings = []

    ##################################################
    # Email Detection
    ##################################################

    email_pattern = (
        r"[a-zA-Z0-9_.+-]+@"
        r"[a-zA-Z0-9-]+\."
        r"[a-zA-Z0-9-.]+"
    )

    emails = re.findall(
        email_pattern,
        text
    )

    if emails:

        findings.append({
            "type": "EMAIL",
            "matches": emails
        })

    ##################################################
    # Password Detection
    ##################################################

    password_keywords = [
        "password",
        "passwd",
        "secret",
        "credential"
    ]

    for keyword in password_keywords:

        if keyword in text.lower():

            findings.append({
                "type": "PASSWORD_REFERENCE",
                "keyword": keyword
            })

    ##################################################
    # API Key Detection
    ##################################################

    api_key_pattern = (
        r"(api[_-]?key)"
    )

    api_keys = re.findall(
        api_key_pattern,
        text.lower()
    )

    if api_keys:

        findings.append({
            "type": "API_KEY_REFERENCE",
            "matches": api_keys
        })

    ##################################################
    # Credit Card Detection
    ##################################################

    credit_card_pattern = (
        r"\b(?:\d[ -]*?){13,16}\b"
    )

    cards = re.findall(
        credit_card_pattern,
        text
    )

    if cards:

        findings.append({
            "type": "CREDIT_CARD",
            "matches": cards
        })

    ##################################################
    # IP Address Detection
    ##################################################

    ip_pattern = (
        r"(?:[0-9]{1,3}\.){3}[0-9]{1,3}"
    )

    ips = re.findall(
        ip_pattern,
        text
    )

    if ips:

        findings.append({
            "type": "IP_ADDRESS",
            "matches": ips
        })

    return findings


def contains_sensitive_data(
    text: str
):
    """
    Quick sensitive-data validation.
    """

    findings = detect_pii(text)

    return len(findings) > 0
