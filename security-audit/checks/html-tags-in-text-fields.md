# Page layout hijacked through a text field

Even without running code, a visitor can slip in tags that change the look of the tool's pages or emails. They can add a fake button, a fake login form or a link to another site, which seem to come from the tool's owner. Automatic emails (confirmation, admin alert) are often the most exposed.

## What to look for in the code

- Look for email templates (booking confirmation, new quote notification) that insert the customer's name, subject or message without escaping.
- Look for error or confirmation pages that display a URL parameter, for example ?error= or ?message=.
- Search for any HTML assembled by string concatenation with visitor data, on the Worker side or the browser side.
- Look for any rendering of Markdown or rich text without sanitizing.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the email templates and pages that display a field typed by a customer, and to check the escaping of each one by reading the code.
- On http://localhost, type Test <b>Bold-4821</b> as the customer name, then look at the confirmation page and the admin area: the word must appear with the < and > signs visible, not in bold.
- For emails, send nothing: have Claude Code read the function that builds the email's HTML. If a local email capture tool is already in place, it can be used, without installing a new one.
- Open http://localhost/an-error-page?message=Test-Message-4821 and look at whether the text is copied, and in what form.

## Fix

- Always escape any visitor data before inserting it into an HTML page or email.
- For emails, use a template engine that escapes by default, or send a plain text version.
- Do not display an error message that comes from the URL: use an error code (for example ?error=2) translated into fixed text in the code.
- Sanitize rendered Markdown with a well-known library.

## Example

A quote tool sends the solopreneur an email "New quote from {name}". If the name is not escaped, someone can slip in a link "Click here to confirm the payment" that leads elsewhere, and the email looks legitimate. Fix: escape the name in the email template.

*Method adapted from the "hunt-html-injection" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
