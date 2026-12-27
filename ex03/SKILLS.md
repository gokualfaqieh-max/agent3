# SKILLS.md — Sales
<!--
    This is your Sales SKILLS.md.
    Do not overwrite your files from the previous projects.
    You now have 4 SKILLS.md files total.

    Fill in each section as you complete the exercises.
    Raw data (test results, prompts pasted) goes in README.md.
    This file is for your insights, decisions, and reflections only.
-->

## Data vs Invention
<!--
    Fill this in after Exercise 00.
    The Test A and Test B results go in README.md — not here.
-->

**Which specific details appeared in Test B, and why it is more effective (3 sentences):**
Test B used Sophie Nguyen's first name and Operations Manager role, the company name MediCare Solutions, her current tools (Excel and paper-based patient records), the heavy manual workload, the need for one centralized patient data system, and the upcoming Q3 audit. By referencing those real details directly in the subject line and opening paragraph, the email shows actual homework instead of falling back on placeholders like [First Name], [Product], and [Customer] as Test A did. That makes it much more effective because Sophie immediately recognizes her own workflow and has a clear, time-sensitive reason to reply before the audit rather than deleting another generic pitch.

**What would happen without "Do not invent" (1 sentence):**
Without that instruction, the AI would likely fill in gaps with fabricated details—such as invented compliance issues, fake customer results, specific product features, or unstated assumptions about her team—which would break trust the moment Sophie noticed something untrue.

---

## Reading the Room
<!--
    Fill this in after Exercise 01.
    The two Step 2 results go in README.md — not here.
-->

**What changed, and why "do not invent" matters in sales (2 sentences):**
With the system prompt added, the email shifted to a sharper subject line ("Centralizing patient data before your Q3 audit"), incorporated an extra explicit profile detail ("a 120-person organization"), dropped the `[Your name]` sign-off placeholder, and replaced the single generic question with two concrete discovery lines asking what the solution needs to cover and about her process and timeline. Although neither run invented facts here because Sophie's profile was complete and the user prompt already forbade invention, locking the "do not invent" rule into the system prompt matters in sales because a single fabricated claim, wrong assumption, or filled-in guess—especially on incomplete CRM leads—immediately erodes credibility and kills the reply.

---

## First Email
<!--
    Fill this in after Exercise 02.
    The system prompt and user prompt template go in README.md — not here.
-->

**What the email would look like without the client data (2 sentences):**
Without the client data passed into the prompt, the AI would fall back on a generic, template-style sales email filled with vague industry problems and placeholders like [First Name], [Company], or [Product]—just like Test A in Exercise 00. It could not reference Sophie Nguyen, MediCare Solutions, Excel and paper-based records, or the Q3 audit, leaving the recipient with no clear sign the sender did their homework and very little reason to reply.

---

## Three Clients No Excuses
<!--
    Fill this in after Exercise 03.
    Which client was hardest and what you added to the system prompt go in README.md.
-->

**How the AI handled the uncertainty, and whether the email still felt natural (2 sentences):**
For Clients 1 and 2, the AI handled potential staleness smoothly without apologizing or adding a disclaimer by adding brief conditional check-ins ("If a unified data platform is still a priority for you" and "If real-time visibility is still a priority"), and in Client 2 it also worked in the past competitor evaluation naturally. Those two emails still felt mostly natural despite repeating the same "15-minute call next week" ending, whereas Client 3 felt awkward because it echoed the raw schema wording ("our records show limited information—company, industry, tools, and pain points are currently marked unknown") instead of phrasing the gap like a real salesperson would.

**3 tips for personalized content from data:**
1. Lock a "use only provided facts" rule in the system prompt, and forbid unstated product claims too: even with strict rules on client data, the model still slipped in generic claims like "secure, searchable hub" and "delays are eliminated," so be explicit about what the AI cannot invent on either side.
2. Tell the AI how to phrase missing or `unknown` fields in human language: feeding raw CRM placeholders without example wording caused Client 3 to mention internal "unknown" fields and "our records," so give it a short, natural fallback sentence pattern to follow when a profile is empty.
3. Frame profile data as a snapshot and push for varied calls to action: adding conditional language ("if X is still a priority") protects against outdated records without sounding apologetic, and asking the model to match the CTA to each client's situation avoids every email ending with the same "15-minute call next week."
