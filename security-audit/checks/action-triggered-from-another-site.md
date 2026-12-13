# Actions triggered from another site without the tool's owner knowing

When the tool's owner is logged in to their dashboard, another site can sometimes make their browser send a request to the tool, using their session. It can then change the account's email address, change a price, cancel a booking or create a payment link without the owner wanting it. This can go as far as losing control of the account.

## What to look for in the code

- Look for forms or routes that change data (POST, PUT, DELETE) with no anti-forgery token and no check of where the request comes from.
- Look for changes made by a simple GET request, for example /cancel?id=12 or /delete?id=12.
- Look for a session cookie without the SameSite attribute, or with SameSite=None.
- Look for an API route that expects JSON but also accepts a body sent as text/plain or as a classic form.
- Look for a check of the Origin header done by a simple text search (contains the domain name) instead of an exact comparison.
- Look for a Stripe receiving route (webhook) that does not check the signature sent by Stripe.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the routes that change something and to say, for each one, which protection exists (token, origin check, SameSite cookie).
- Read the session cookie configuration: search for HttpOnly, Secure and SameSite=Lax or Strict.
- Check that no change action can be reached through a simple GET link.
- On the local copy http://localhost, log in yourself in the browser with a test account (never give a password to Claude Code). Then send a request to change the display name with the value TEST-VISIBLE but without a token: the request must be refused and the name must stay unchanged.
- On the local copy, send the Stripe webhook route a POST request with a made-up body such as {"test":"test-value"} and no signature header: the route must refuse. No Stripe key and no Stripe tool is needed for this test.

## Fix

- Set SameSite=Lax (or Strict) on the session cookie, with HttpOnly and Secure.
- Add an anti-forgery token to every form that changes data, checked on the server side and tied to the session.
- On the server side, compare the Origin header to the exact value of the tool's domain and refuse everything else.
- Use only POST, PUT or DELETE for changes, never GET.
- On JSON routes, refuse any request whose Content-Type is not exactly application/json.
- For Stripe, always check the webhook signature with the webhook secret key, stored in a secret variable and never written in the code.

## Example

A coach has a dashboard on a Worker to manage prices and Stripe payment links. The /pricing/update route accepts a form without a token and the cookie has no SameSite. If the coach visits a rigged page while the session is open, the price could be changed to 1 euro. The fix: SameSite=Lax cookie, exact check of the origin and a token on the form.

*Method adapted from the "hunt-csrf" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
