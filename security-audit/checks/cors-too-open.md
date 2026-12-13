# CORS permission open to every site

CORS settings say which sites can read the responses from the tool's API from a visitor's browser. If they accept any site along with the login cookies, a rigged site can read the data of logged-in customers.

## What to look for in the code

- Look for Access-Control-Allow-Origin that copies the received origin, with no precise list.
- Look for Access-Control-Allow-Origin equal to * on routes that return personal data.
- Look for Access-Control-Allow-Credentials set to true combined with an unchecked origin.
- Look for the null origin being accepted, or a check that only tests whether it contains the domain name.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to show where the CORS headers are defined and the list of allowed origins.
- On http://localhost, send a request with a made-up test origin (for example http://test-origin.invalid) and check that the response does not copy it.

## Fix

- Define a fixed list of allowed origins (the tool's domain, and localhost only in development).
- Compare the origin exactly, not by a piece of text.
- Do not set any CORS headers at all on routes that do not need them.

## Example

The API of an invoicing tool returns the logged-in customer's latest quote and copies any origin. A fake site sent by email to a customer could fetch their quote in the background.

*Method adapted from the "hunt-api-misconfig" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
