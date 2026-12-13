# Google sign-in not properly verified

The "Sign in with Google" button (or another provider) relies on a round trip between the tool and that provider. If the return address is too broad or if the control parameter (state) is not checked, someone can hijack this return and get into a customer's account, or link their own Google account to another person's. A client secret left in the browser code makes the risk worse.

## What to look for in the code

- Look for a return address (redirect_uri, next, return_to, returnUrl) taken from the URL and used without an exact comparison against a fixed list.
- Look for an address check done with startsWith, endsWith, includes or a regular expression instead of an exact match.
- Look for redirect addresses with a wildcard (*), or localhost test addresses left in production, in the provider's console or in Supabase.
- Look for a state parameter that is missing, fixed, or checked only in the browser instead of on the server.
- Look for a client_secret visible in the code sent to the browser (files in the public folder, JavaScript bundle).
- Look for a return page that keeps the code or the token in the address and loads external scripts (analytics, pixels).
- Look for an account found only by the email returned by the provider without checking that this email is confirmed, or by the sub identifier without taking the provider into account.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the redirect addresses used and to show how each one is checked.
- Read by hand, without changing anything, the list of allowed return addresses in the Google console or in the Supabase Auth settings, and note the wildcards and the unneeded addresses.
- Search the code sent to the browser for the word client_secret: it must never be there.
- On http://localhost, start a sign-in with the test account, then on the return page remove the state parameter from the address by hand and reload: the sign-in must be refused.
- On http://localhost, after signing in, check that the address shown no longer contains a code or a token (cleanup by redirect).

## Fix

- Compare the return address by exact match against a short hard-coded list, or accept only internal paths starting with a single /.
- In the Google console or the Supabase Auth settings, remove by hand the wildcards and unneeded return addresses noted during the check.
- Generate a random state for each sign-in, store it in an HttpOnly cookie and compare it on the server side on return.
- Turn on PKCE (offered by default by Supabase and recent libraries).
- Keep the client_secret only on the server side, in the Worker or Supabase secrets, and change it if it has leaked.
- After the return, exchange the code on the server side then redirect to a clean page with no code in the address; add Referrer-Policy: no-referrer.
- Link an account only if the email is confirmed by the provider, and identify the user by the pair provider plus identifier.
- With Supabase, use the built-in sign-in flow rather than a hand-made flow.

## Example

A photographer lets his customers sign in with Google to see their galleries. His return route accepts any address that starts with his domain name: a rigged address that looks like his can pick up a customer's sign-in code and open their private gallery.

*Method adapted from the "hunt-oauth" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
