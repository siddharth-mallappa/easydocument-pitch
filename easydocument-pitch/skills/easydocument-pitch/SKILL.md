---
name: easydocument-pitch
description: Make a personalised EasyDocument.ai pitch PDF for one prospect, ready to send on WhatsApp. Use when someone asks for an EasyDocument pitch, one-pager, proposal or PDF for a company or customer.
---

# EasyDocument pitch PDF

Makes a one-page pitch for a single prospect in the fixed EasyDocument.ai format and hands it over as a PDF to download and send on WhatsApp. Quiz the person you're talking to, turn their answers into benefits the prospect will care about, fill the template, check the PDF, and give it to them.

The template is `assets/template.html`. It holds a worked example for a fictional manufacturer ("Example Forge Works") so you can see the standard; its proof rows are highlighted placeholders. Never change its design, CSS, branding, layout or fixed wording. The only thing that changes per prospect is the `DATA` block inside its script.

## The format (fixed)

The page reads like a clean letter, made for reading on a phone.

1. **Letterhead:** the EasyDocument.ai logo in brand blue, "Prepared for [client]" on the next line, then a thin rule. No date.
2. **Opening, always exactly:** "**ChatGPT for all your company documents, but better.**" in bold, then on a new line: "EasyDocument understands how your document processes work, matches and validates every document, and acts on it." Never change it.
3. **Bridge:** "Here is what that looks like at [client]."
4. **Three use cases.** Each shows a phone, then a bold heading and one or two short sentences. The phone is a small line outline: the top of a real phone with its notch, the conversation right under it, fading out just below the actions. Inside it looks like a Claude chat: the question in a brand-blue bubble on the right, EasyDocument's reply in plain English, then three suggested actions as a stacked list.
5. **Proof:** "What our customers have seen", one overall line, then three short results: Money leakage stopped, Business grown, Productivity.
6. **Call to action:** the page ends with a big blue "Chat with us on WhatsApp" button that opens a WhatsApp chat with this message filled in: "Hey, I'm interested to know how EasyDocument.ai can help me with my document process." Nothing comes after it.
7. **Look:** one font, one text size. Only the title, headings and proof labels are bold. Thin rules only between major sections.

## Brand voice

Plain, direct and confident. Short sentences, no jargon, no hype. Cut every word that doesn't earn its place. Never reword a line the person gives you.

## Step 1: Research the prospect

Ask for the prospect's company name and website if you don't have them. Read the website (WebFetch or web search): what they make or do, their industry, their customers, any certifications. Use it to make your questions specific, never to replace the person's answers.

## Step 2: Quiz the person

This is a conversation, not a form. Ask open questions and let them type and explain in their own words, in plain chat or with free-text questions. Use multiple choice only where it truly saves typing. Ask one round at a time. If an answer is vague, thin or contradictory, ask a follow-up before moving on. Keep going until you could explain the prospect's situation back to them clearly.

**Round 1, the prospect**
- The company's full name, and the short name to use in the text.
- Anything you couldn't tell from their website: what they do and who handles their documents today.

**Round 2, the use cases (the most important round)**
- Ask: "Which specific document problems are we helping them with? Walk me through them." Follow up until each one is concrete: which documents, who handles them today, what goes wrong and what it costs.
- Sort them under the three fixed headings:
  - **Stop money leakage:** catching overbilling, duplicates, missed claims or unbilled work.
  - **Find growth:** winning, pricing or selling better.
  - **Give your team its time back:** removing searching, checking and data entry.
- Write each description around ONE concrete situation from their business (a bill being paid, an enquiry arriving, an audit coming up), in one or two short sentences, the same situation the phone will show. Say what happens and what the prospect gets, not technical features. Example: "Every supplier bill is matched to its purchase order and goods receipt before it's paid. If the rate or quantity is off, you know before the money goes out." Not: "We cross-check POs against GRNs."
- Show the draft headings, descriptions and phone conversations, and adjust them until the person is happy.

**Round 3, proof and contact**
- Ask for real results from EasyDocument customers: money saved or recovered, a growth result, and time saved. Each becomes one short line with its number, such as "₹1.2 crore a year back in the bank." Never repeat the use-case wording.
- Never invent proof. If they don't have a number for a row, write that result in words without a number, or ask whether to leave the row out.
- Ask which WhatsApp number the button should open (with country code). The default is EasyDocument's: +91 98454 81547.

## Step 3: Fill DATA

Copy `assets/template.html` to your working folder as `EasyDocument for [short name].html` and replace only the `DATA` object:

- `client`, `short`: full and short company name.
- `processes`: exactly three, in the order above. Each has:
  - `name`: the benefit heading.
  - `what`: one or two short sentences, under 35 words.
  - `chat.q`: what someone at the prospect would type, under 55 characters.
  - `chat.a`: the reply in plain English, under 130 characters, with believable illustrative numbers in the prospect's currency and scale (for example "₹48.6 lakh across 126 invoices").
  - `chat.acts`: exactly three `[label, doneLabel]` pairs, labels under 24 characters. The first is the main action, such as "Upload to ERP".
- `proof`: three `[heading, sentence]` pairs, from real results only.
- `whatsapp`: the number, digits only with country code (for example "919845481547").
- `message`: leave as it is.

Never invent customer names. Never use placeholders like X or N.

## Step 4: Make the PDF

The person receives a PDF made for WhatsApp: one tall page at phone width, so the prospect scrolls through it on their phone with no zooming and no page breaks. The HTML is only how it's built.

1. Run: `python scripts/make_pdf.py "EasyDocument for [short name].html" "EasyDocument for [short name].pdf"`
   It uses Playwright if available, otherwise any Chrome or Chromium on the machine. If both are missing, install Playwright: `pip install playwright` (add `--break-system-packages` if pip asks), then `python -m playwright install chromium`.
2. Before handing it over, render the PDF page to an image and look at it as a phone reader would. Is it easy to read and scan without zooming? Does each phone match the template, with its reply and three actions inside? Is the WhatsApp button at the end and a working link? Is it one phone-width page? Fix anything that isn't right and make the PDF again.
3. Give the person the PDF to download, without the HTML unless they ask.
4. Reply in one or two lines that it's ready, and mention any proof row you left without a number.
