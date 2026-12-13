# Abuse limit based on an address that can be faked

If the tool's form limits the number of submissions per IP address but reads that address from a header the visitor can write themselves, the limit is useless. The form can then be used to send hundreds of emails or text messages in the name of the tool's owner, at their expense.

## What to look for in the code

- Look for X-Forwarded-For, X-Real-IP or True-Client-IP being read to identify the visitor in a Cloudflare Worker.
- Look for contact, newsletter signup, quote request or code sending forms with no limit at all.
- Look for a limit that exists only in the page (disabled button) and not on the server side.
- Look for a form that sends an email or a text message to an address or a number typed freely.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to search the code for every place an IP address header is read and to say which ones are reliable.
- Read each public form and note whether it has a server-side limit and a bot protection.
- Before the next test, check that real sending of emails and text messages is switched off or in test mode on the local copy. Use only a fictitious test address, for example test@example.invalid.
- On http://localhost, submit the form three times in a row with the name Test Limit and check that the planned limit kicks in.

## Fix

- On Cloudflare Workers, use the CF-Connecting-IP header provided by Cloudflare and ignore the others, or better, Cloudflare's built-in rate limiting feature.
- Also limit per account, per target email address and per period (for example 3 submissions per hour).
- Add a simple bot protection such as Cloudflare Turnstile on public forms.
- Never send free content typed by the visitor to an address they choose.

## Example

A graphic designer's quote request form sends a copy to the visitor. Without a real limit, someone can use it to send thousands of emails to strangers, and the designer's domain ends up on spam lists.

*Method adapted from the "hunt-business-logic" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
