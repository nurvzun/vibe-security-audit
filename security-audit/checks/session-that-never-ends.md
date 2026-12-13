# A session stays valid after logout

If logging out or changing the password does not really cancel the session on the server side, a stolen cookie or a shared computer keeps access to the account. The tool's owner thinks they have closed the door when it is still open. Badly configured cookies also make them easier to steal.

## What to look for in the code

- Look for a logout function that only clears the cookie in the browser without deleting the session in the database (sessions table in D1, for example).
- Look for a password or email change that does not delete the other open sessions of the same account.
- Look for a session identifier that does not change at login (same value before and after).
- Look for short session identifiers, built from the time, a counter or the customer number, instead of a secure random value (crypto.randomUUID or crypto.getRandomValues).
- Look for JWT tokens with no expiry date (exp) or with a lifetime of several months.
- Look for cookies set without the HttpOnly, Secure and SameSite options.
- Look for a session identifier placed in the page address (?session=).

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to show how a session is created, stored and deleted, and to say whether logout deletes it on the server side.
- On http://localhost, log in with a test account, note the cookie value in the browser tools, log out, then put the old value back: the account page must refuse access.
- On localhost, open the same test account in two browsers, change the password in one, then refresh the other: it must be logged out.
- Compare the cookie value just before and just after login on localhost: it must change.
- Check in the browser tools (Application or Storage tab) that the session cookie carries HttpOnly, Secure and SameSite.

## Fix

- Store sessions on the server side and really delete them at logout.
- Create a new session at each login, and delete all of the account's sessions when the password or email changes.
- Generate identifiers with a secure random generator, and make them long enough.
- Give sessions and tokens a reasonable lifetime, and plan a way to revoke them.
- Set cookies with HttpOnly, Secure, SameSite=Lax or Strict, and if possible the __Host- prefix.
- With Supabase Auth, use global sign-out (signOut with global scope) when the password is changed.

## Example

A trainer logs in to her quote tool on a client's computer, clicks "Log out" and then leaves. Since the Worker only cleared the cookie in that browser, someone who had copied that cookie can still open her dashboard.

*Method adapted from the "hunt-session" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
