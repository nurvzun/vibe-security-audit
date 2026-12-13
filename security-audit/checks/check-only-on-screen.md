# Check shown on screen but missing on the server

The screen can hide a button as long as the email is not confirmed or the deposit is not paid, but if the server does not check, calling the route directly is enough. A step that the tool's owner believes is mandatory then gets bypassed.

## What to look for in the code

- Look for conditions like if verified then show, only in the page's code (React, Vue, HTML).
- Look for server routes that perform the action (confirm a booking, activate an account, download an invoice) without reading the verified or paid status from the database again.
- Look for a verified or paid status stored in a cookie, in the browser's local storage or in an address parameter that can be changed.
- Look for an email confirmation token that is not tied to the account using it, or that stays valid after use.
- Look for a step in a flow (step 1, 2, 3) that can be skipped by calling the next step directly.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list each condition shown on screen and to say whether the same rule exists on the server side.
- On http://localhost, with an unconfirmed test account named test-unverified, call the route of the restricted action directly and check that it is refused.
- On localhost, use a test confirmation link twice, and check that it works only once and only for the right account.

## Fix

- Redo every check on the server side, reading the status from the database, before any sensitive action.
- Never trust a status coming from the browser.
- Tie each confirmation token to a specific account, give it a short lifetime and invalidate it after use.
- Save in the database the step reached in a multi-step flow, and refuse to skip a step.

## Example

A booking tool for a photographer shows the Confirm button only after the deposit is paid. But the confirmation route does not check the deposit: a customer can block a wedding Saturday without paying anything.

*Method adapted from the "hunt-business-logic" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
