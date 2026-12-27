# Agentic 3x0: Feed the Machine

## Data vs Invention

### Test A (no data, generic prompt)

~~~text
Hi [First Name],

Healthcare teams often lose hours to scheduling, paperwork and jumping between systems, time that could go to patients.

[Product] helps organizations like yours [main benefit, e.g. automate patient intake], working alongside the tools you already use. [Customer] used it to [measurable result].

Would you be open to a 20-minute call in early January to see whether it could help [Organization]? If someone else handles this, I'd be grateful if you could point me their way.

Wishing you a happy holiday season,
[Your Name]
[Title], [Company]
[Phone]
~~~

### Test B (with real data)

~~~text
Subject: Centralizing patient data before your Q3 audit

Hi Sophie,

I understand MediCare Solutions is currently working with Excel and paper-based patient records, and that the manual workload is heavy. As Operations Manager, you're likely feeling that more than most, especially with a Q3 audit ahead.

We're a software company, and I'd like to learn how your team handles patient data today and explore whether we can help you bring it into one centralized system.

Would you be open to a 20-minute call in the next couple of weeks? Starting the conversation early would leave more time to evaluate options before the audit.

Best regards,
[Your Name]
[Title], [Company Name]
[Contact Information]
~~~

## Reading the Room

### Step 2 without system prompt

~~~text
Subject: Patient data before your Q3 audit

Hi Sophie,
I understand MediCare Solutions currently works with Excel and paper-based patient records.
With no centralized patient data system, that can mean a heavy manual workload.
As you look for a solution before your Q3 audit, would you be open to a short conversation?
Best regards, [Your name]
~~~

### Step 2 with system prompt

~~~text
Subject: Centralizing patient data before your Q3 audit

Hi Sophie,
I understand MediCare Solutions is managing patient information with Excel and paper-based records.
Without a centralized patient data system, that can mean a heavy manual workload for a 120-person organization.
Since you're looking for a solution before your Q3 audit, I'd like to hear what you need it to cover.
Would you be open to a short conversation about your current process and timeline?
~~~

## First Email

### SYSTEM_PROMPT

~~~text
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
~~~

### USER_PROMPT_TEMPLATE

~~~text
Here is the client profile:

{client_profile}

Write a personalized outreach email for this client.
- Address the contact by name if provided.
- Reference at least 2 specific details from the profile.
- Keep the email to 5 to 8 non-empty lines total.
- End with a clear call to action.
- Do not invent any information not in the profile.
~~~

## Three Clients No Excuses

### Hardest client to write for and why

Client 3 (the all-`unknown` profile) was the hardest to write for because every key field—company, industry, size, current tools, pain point, and contact name—was marked `unknown`. That left the AI with no real facts to personalize around, forcing it to balance staying truthful without inventing details against sounding robotic. Even with instructions to handle missing fields naturally, both versions leaked internal field phrasing into the email (Original wrote "the profile lists the company, industry, size, tools, and pain point as unknown," and Updated wrote "our records show limited information—company, industry, tools, and pain points are currently marked unknown," even violating the rule not to mention internal records).

Client 2 (BuildRight Construction) was the second trickiest because the note mentioned they evaluated 2 competitors last year and did not buy for unknown reasons, requiring a careful reference without guessing why they passed.

### System prompt addition for outdated data

~~~text
- Treat every detail in the profile as a snapshot that may have changed since it was recorded (for example, the contact's role, current tools, priorities, or timeline).
- Weave a brief, natural check-in into the email to confirm whether those details still apply (for example, "if this is still a priority," "assuming you're still focused on...," or "let me know if your role or priorities have shifted").
- Do not apologize for potentially outdated information, do not mention CRM records, and do not add a formal disclaimer.
~~~
