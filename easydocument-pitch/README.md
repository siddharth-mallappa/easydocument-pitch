# [EasyDocument](https://easydocument.ai) pitch

Make a personalised EasyDocument.ai pitch PDF for any prospect, ready to send on WhatsApp.

## How it works

1. Ask Claude: "Make an EasyDocument pitch for [company]", or type `/easydocument-pitch`.
2. Claude reads the prospect's website, then asks you about them: which document problems you're solving, and your real customer results.
3. Claude turns your answers into three clear benefits (stop money leakage, find growth, give your team its time back), shows you a draft, and builds the page.
4. You get a phone-width PDF to download and send. It ends with a "Chat with us on WhatsApp" button.

## Install

- **Claude (web or desktop):** download `dist/easydocument-pitch.skill` from the repo and upload it in Customize > Skills. Code execution must be on.
- **Claude Code:** `/plugin marketplace add siddharth-mallappa/easydocument-pitch` then `/plugin install easydocument-pitch@easydocument`.

## Contents

- `skills/easydocument-pitch/SKILL.md`: the instructions Claude follows
- `skills/easydocument-pitch/assets/template.html`: the fixed page design
- `skills/easydocument-pitch/scripts/make_pdf.py`: turns the page into a phone-width PDF
