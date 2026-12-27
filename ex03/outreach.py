#!/usr/bin/env python3
"""
outreach.py
--------
Exercise 03 script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads all 3 client profiles from clients.txt
  3. Generates Version 1 emails (original system prompt)
  4. Generates Version 2 emails (with outdated-data handling)
  5. Writes both versions into index.html

Usage:
    ./outreach.py
    python3 outreach.py
"""

import html as html_lib
import json
import os
import re
import sys
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS  = 1500   # Enough room so emails finish completely

SCRIPT_DIR                      = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE                = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER         = "<!-- CLIENT_EMAILS -->"
HTML_EMAILS_UPDATED_PLACEHOLDER = "<!-- CLIENT_EMAILS_UPDATED -->"
CLIENTS_FILE                    = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">Version 1 &mdash; Original Emails</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS -->
        </div>

        <h2 class="section-title">Version 2 &mdash; Updated Emails (Outdated-Data Handling)</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS_UPDATED -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        document.querySelectorAll(".emails-list").forEach((list) => {
            if (list.children.length === 0) {
                list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
            }
        });
    </script>
</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(
    system_prompt: str,
    user_prompt: str,
) -> str:
    """Send a system prompt and a user prompt to the AI via Groq."""
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def generate_html(
    emails: list,
    placeholder: str = HTML_EMAILS_PLACEHOLDER,
    version_label: str = "Original",
    html_file: str = HTML_OUTPUT_FILE,
    reset: bool = True,
) -> None:
    """
    Inject generated email cards into the chosen placeholder in index.html.
    Use reset=True for the first call and reset=False for the second call.
    """
    if reset or not os.path.exists(html_file):
        template = HTML_TEMPLATE
    else:
        with open(html_file, "r", encoding="utf-8") as f:
            template = f.read()

    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{html_lib.escape(line.strip())}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">{version_label} &mdash; Client {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )

    all_emails = "\n\n".join(html_emails)
    output_html = template.replace(placeholder, all_emails)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(output_html)

    print(f"  [{version_label}] {len(emails)} email(s) written to '{html_file}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """
You are a sales representative at a software company writing short, personalized outreach emails to warm leads.

Rules:
- Never invent, assume, or guess any information about the prospect, their company, your product name, or customer results.
- Use only facts explicitly stated in the client profile.
- Address the contact by their first name if a name is provided; if a field is missing or marked unknown, acknowledge it naturally without guessing.
- Reference at least 2 specific details from the profile when available.
- Keep the entire email between 5 and 8 non-empty lines total (including subject line, greeting, body, and sign-off).
- Match the email to the prospect's industry, tools, and pain point rather than using a generic template.
- End with a clear, low-friction call to action.
- Do not include bracketed placeholders like [Your Name], [Title], or [Company]; end with a simple sign-off such as "Best regards,".
"""

OUTDATED_DATA_ADDITION = """
- Treat every detail in the profile as a snapshot that may have changed since it was recorded (for example, the contact's role, current tools, priorities, or timeline).
- Weave a brief, natural check-in into the email to confirm whether those details still apply (for example, "if this is still a priority," "assuming you're still focused on...," or "let me know if your role or priorities have shifted").
- Do not apologize for potentially outdated information, do not mention CRM records, and do not add a formal disclaimer.
"""

SYSTEM_PROMPT_UPDATED = SYSTEM_PROMPT.rstrip() + "\n" + OUTDATED_DATA_ADDITION.strip() + "\n"

USER_PROMPT_TEMPLATE = """
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
- Address the contact by name if provided.
- Reference at least 2 specific details from the profile.
- Keep the email to 5 to 8 non-empty lines total.
- End with a clear call to action.
- Do not invent any information not in the profile.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    original_emails = []
    updated_emails = []

    print("\n  --- Version 1: Original emails ---")
    for i, profile in enumerate(clients, start=1):
        print(f"  [Original] Client {i}/{len(clients)}")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=profile)
        original_emails.append(
            call_ai(
                SYSTEM_PROMPT,
                user_prompt,
            )
        )

    print("\n  --- Version 2: Outdated-data handling ---")
    for i, profile in enumerate(clients, start=1):
        print(f"  [Updated] Client {i}/{len(clients)}")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=profile)
        updated_emails.append(
            call_ai(
                SYSTEM_PROMPT_UPDATED,
                user_prompt,
            )
        )

    generate_html(
        original_emails,
        placeholder=HTML_EMAILS_PLACEHOLDER,
        version_label="Original",
        reset=True,
    )
    generate_html(
        updated_emails,
        placeholder=HTML_EMAILS_UPDATED_PLACEHOLDER,
        version_label="Updated",
        reset=False,
    )
    print(f"\n  Open '{HTML_OUTPUT_FILE}' in your browser to see both versions.\n")
