# Confirm a problem before fixing it

When Claude Code or a tool reports a flaw, it can be wrong: an error code read the wrong way, an answer invented by an AI, or a simple status change with no real leak. Believing a false alert wastes time or leads to breaking something that worked, while ignoring a real alert leaves customer data exposed.

## What to look for in the code

- Look for routes where the login check is not the first thing done, or is missing on some routes only.
- Look for error responses that do not tell "not logged in" (401) apart from "invalid data" (400).
- Look for access checks based on an identifier passed in the URL or the form with no comparison to the logged-in user.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- For each alert, ask Claude Code to reproduce it on http://localhost step by step, stating what a stranger would actually get.
- For an access problem, use two test accounts: from A, try to read a piece of B's test data. Only B's content displayed in A's account proves the problem, a simple 200 code is not enough.
- To test whether a route requires a login, send a well-formed, empty request (an empty JSON object) without being logged in: a 401 response shows that the protection works, a 400 error on a badly formed body proves nothing.
- Compare the content of the responses and not only their status code.
- Redo each test twice, in a fresh session.
- Write down the false alerts that were ruled out and why, so they do not come up again next time.

## Fix

- Put the login check at the very start of each Worker route or each server function, before any reading of the received data.
- Return clear and consistent codes: 401 if not logged in, 403 if not allowed, 400 if the data is invalid.
- Fix first what is proven (access to someone else's data, exposed key) and deal later with minor points such as a missing header with no demonstrated consequence.
- Keep a small tracking file for alerts: confirmed, fixed, or ruled out with the reason.

## Example

Claude Code reports that a booking route "accepts requests without a login" because it returns a format error. When a well-formed empty object is sent without being logged in, the route answers 401: the protection works, the alert was false. It is noted as ruled out and you move on to the next one.

*Method adapted from the "triage-validation" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
