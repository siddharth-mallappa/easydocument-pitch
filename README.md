# [EasyDocument](https://easydocument.ai) pitch

A Claude skill that makes a personalised [EasyDocument.ai](https://easydocument.ai) pitch PDF for any prospect, ready to send on WhatsApp.

You tell Claude about the prospect. It asks follow-up questions until it understands their document problems, turns your answers into three clear benefits, and gives you a phone-width PDF to download and send.

## What the PDF looks like

- **Opening:** "ChatGPT for all your company documents, but better. EasyDocument understands how your document processes work, matches and validates every document, and acts on it."
- **Three use cases**, each with a small phone showing a real question, EasyDocument's answer and three actions:
  - Stop money leakage
  - Find growth
  - Give your team its time back
- **What our customers have seen:** your real results.
- **Chat with us on WhatsApp:** a button that opens a WhatsApp chat with a message already filled in.

## Install

**Claude (web or desktop app)**

1. Download [`dist/easydocument-pitch.skill`](dist/easydocument-pitch.skill).
2. In Claude, open Customize > Skills and upload the file. Code execution needs to be turned on.

**Claude Code**

```
/plugin marketplace add siddharth-mallappa/easydocument-pitch
/plugin install easydocument-pitch@easydocument
```

## Use it

Ask Claude: "Make an EasyDocument pitch for [company name]", or type `/easydocument-pitch`. Answer its questions in your own words, check the draft, and download the PDF.

## What's inside

- `easydocument-pitch/skills/easydocument-pitch/SKILL.md`: the instructions Claude follows
- `easydocument-pitch/skills/easydocument-pitch/assets/template.html`: the fixed page design
- `easydocument-pitch/skills/easydocument-pitch/scripts/make_pdf.py`: turns the page into a phone-width PDF
- `.claude-plugin/marketplace.json`: lets Claude Code install it as a plugin
