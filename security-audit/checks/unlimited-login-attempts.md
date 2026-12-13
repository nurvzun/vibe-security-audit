# Unlimited login or code attempts

If the tool accepts an unlimited number of attempts on login, on a code received by SMS or email, or on a promo code, a bot can guess the right value by trying over and over. A 6-digit code with no limit falls sooner or later, and the account with it. Different error messages ("unknown user" versus "wrong password") also reveal who is registered.

## What to look for in the code

- Look for login, code verification, promo code or sign-up routes that do not count failures and never block.
- Look for a limit based only on a header the visitor can write themselves (X-Forwarded-For, X-Real-IP) instead of the address provided by Cloudflare (CF-Connecting-IP set by Cloudflare, or request.cf).
- Look for error messages that differ depending on whether the account exists or not.
- Look for a password check that responds much faster when the user does not exist (no hash calculation in that case).
- Look for short verification or promo codes, with no expiry date, that can be reused.
- Look for a complex regular expression (nested repeated groups) applied to a field filled in by the visitor.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Read the login, code and promo code routes, and check whether there is a failure counter and a temporary block.
- On http://localhost, with the test account, deliberately type 6 wrong passwords by hand: a block, a delay or a "too many attempts" message must appear.
- On http://localhost, compare the message shown for the test account with a wrong password and for a made-up address: it must be the same.
- Ask Claude Code to list every place where a code or a password is checked, and to say for each one whether there is a limit.

## Fix

- Limit attempts per account and per IP address, for example 5 failures then a 15-minute wait, with Cloudflare Rate Limiting or a counter in D1.
- For the IP address on a Worker, use only CF-Connecting-IP provided by Cloudflare, never an X-Forwarded-For header sent by the client.
- Make single-use codes expire within a few minutes and invalidate them after 3 to 5 wrong entries.
- Return a single message such as "incorrect credentials" in every case.
- Do the same hash calculation even if the user does not exist, so that the response time gives nothing away.
- Add Cloudflare Turnstile to sign-up and login if abuse appears.
- Replace complicated regular expressions with simple checks (maximum length, allowed characters).

## Example

A tradesman sends a 6-digit code by email to give access to the tracking of his quotes. His verification route has no limit: a bot can try the codes one after another until it opens a customer's area and sees their quotes and contact details.

*Method adapted from the "hunt-brute-force" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
