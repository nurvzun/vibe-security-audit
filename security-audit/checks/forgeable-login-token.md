# JWT login token accepted without real verification

Many tools keep the person logged in with a token (often a long string starting with eyJ). If the tool's code checks this token's signature badly, someone can make a fake one that says "I am the administrator" or "I am such-and-such customer". They would then see other people's data, or could even change everything.

## What to look for in the code

- Look for a token that is only decoded (jwt.decode, atob, JSON.parse on the middle part) instead of being verified with a verification function.
- Look for a verification function that does not set the expected algorithm and accepts the one the token itself announces, including "none".
- Look for the same code accepting both tokens signed with a public key (RS256) and tokens signed with a shared secret (HS256).
- Look for a signing secret that is short, simple ("secret", "changeme") or written in plain text in the code instead of a Wrangler secret or an environment variable.
- Look for code that reads an address or a file from the token header to find the key (fields kid, jku, x5u, jwk) without a fixed allowed list.
- Look for a missing check of the expiry date (exp), or tokens valid for months.
- Look for a role (admin) or an organization identifier taken from the token without being checked again in the D1 or Supabase database.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to find every line where the token is read and to say, for each one, whether the signature is verified with a fixed algorithm.
- Check that the signing secret comes from wrangler secret or an environment variable, and that it is long and random.
- On http://localhost, logged in with the test account, copy that account's token, change a single letter at the end, then send it: the response must be a refusal (401).
- On http://localhost, wait for a test token to expire (or create one with a very short lifetime) and check that it is refused afterwards.
- Check in the code that every admin page reads the role from the database again rather than trusting the token.

## Fix

- Use a well-known library (for example jose on Cloudflare Workers) and always pass the list of allowed algorithms, preferably just one.
- Refuse any token whose algorithm is "none" or different from the expected one.
- Ignore the kid, jku, x5u and jwk fields coming from the token, or compare them to a fixed list of known keys.
- Use a secret of at least 32 random bytes, stored with wrangler secret put, and change it if it has already been published.
- Enforce a short expiry (for example 1 hour) and check exp on every request.
- For sensitive rights (admin, access to an organization), check again on the server side in the database.
- With Supabase, let Supabase verify the tokens and protect the tables with RLS rules rather than decoding the token yourself.

## Example

A trainer has an admin dashboard on a Worker. Her code reads the "role" field of the token with a simple decode, without verifying the signature. Any logged-in customer could change their token to give themselves the admin role and see all the bookings and payments.

*Method adapted from the "hunt-jwt-crypto" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
