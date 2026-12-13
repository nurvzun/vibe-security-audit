# Restricted pages reachable without permission

A restricted page or action (dashboard, customer export, refund, marking a payment as received) can remain reachable without logging in, or by an ordinary customer. Hiding a button in the interface protects nothing if the server does not check. Someone could then export the tool's data or confirm an unpaid order.

## What to look for in the code

- Look for routes such as /admin, /export, /api/delete, /api/reset where some check the login and others do not (the forgotten route is often the most recent one).
- Look for a role check done only in the browser (showing a button or not) with no equivalent check in the Worker or the API.
- Look for a role or an is_admin field accepted from the request body or read from a token without checking its signature.
- Look for a Stripe webhook that marks an order as paid without checking Stripe's signature (no call to constructEvent or equivalent, or webhook secret missing).
- Look for old routes or API versions (/v1, /old, /test) still active alongside the new ones.
- Look for passwords or access codes hard-coded in the code, or a "debug" mode that skips the login.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to draw up the list of all routes and to say, for each one, which access check applies (none, logged in, administrator).
- On http://localhost, open a private browsing window without being logged in and visit each administration page: they must all redirect to the login or answer 401/403.
- On localhost, log in with a test customer account and try the administration addresses: they must be refused.
- Read the Stripe webhook handler to confirm that the signature is checked before any database update.

## Fix

- Put the login and role check in a shared place (a middleware) applied to all sensitive routes, rather than route by route.
- Always decide the role on the server side, from the session or the database, never from a value sent by the browser.
- Check the signature of Stripe webhooks with the webhook secret and reject any unsigned call.
- Remove old, test or debug routes before going live.
- If the tool uses tokens (JWT), check the signature with a fixed algorithm and refuse tokens with no signature.

## Example

A booking tool has an /admin/export page that downloads the customer list as a CSV. The button only shows for the owner, but the Worker route checks nothing: anyone who knows the address gets the file.

*Method adapted from the "hunt-auth-bypass" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
