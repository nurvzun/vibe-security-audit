# Forgot password: weak reset link

If the "forgot password" page is badly built, someone can find out which emails belong to the tool's customers, or reuse a reset link to take over an account. A link that never expires or that works several times becomes a key left under the doormat. The worst case: the code sends the secret link straight back to the person asking for it, without going through email.

## What to look for in the code

- Look, in the route that handles the reset request (Worker or Supabase function), for a different message depending on whether the email exists or not (for example "unknown email" versus "email sent").
- Look for a JSON response from this route that contains the token, the code or the reset link instead of only sending it by email.
- Look for a token built from the email, the date or a counter, or a short 4 or 6 digit code, instead of a long random value (crypto.getRandomValues or crypto.randomUUID).
- Look, in the D1 table of tokens, for a missing expiry date column, or for no deletion or "used" marking after the reset.
- Look for a link placed in the page address (?token=...) when that page loads external scripts (analytics, fonts, images from another site) with no Referrer-Policy rule.
- Look for a missing limit on the number of requests per email or per IP address.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Read the reset route and check that the message returned is identical in every case, such as "if this account exists, an email has been sent".
- On http://localhost, make a request with the test account (for example test-sheet@example.test) then with a made-up address, and compare the two responses in the browser's Network tab: text and code must be the same.
- On http://localhost, look at the response to the request in the Network tab: no token or link must appear in it.
- On http://localhost, use the link received for the test account once, then reopen the same link: it must be refused.
- Ask Claude Code to read how the token is created, how long it stays valid and whether it is deleted after use.

## Fix

- Always return the same neutral message, whether the email exists or not.
- Generate the token with crypto.randomUUID() or 32 random bytes, and store only a fingerprint (hash) of this token in the database.
- Set a short lifetime (15 to 60 minutes) and delete the token or mark it as used as soon as the reset succeeds.
- Never return the token in the API response: by email only.
- Add Referrer-Policy: no-referrer on the reset page and avoid loading external resources on it.
- Limit requests, for example 3 per hour and per email, with Cloudflare Rate Limiting or a counter in D1.
- Keep the built-in reset feature of Supabase Auth if the tool uses it, rather than rewriting one.

## Example

A coach has a small customer area for her bookings. Her "forgot password" page shows "no account with this email" for unknown addresses: a competitor can test a list of addresses and find out who her customers are. On top of that, the link sent stays valid with no time limit, so an old email that turns up still lets someone in.

*Method adapted from the "hunt-forgot-password" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
