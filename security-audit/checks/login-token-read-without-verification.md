# Login token read without checking its signature

If the tool's server reads the contents of the login token without checking its signature, anyone can make a token that says I am the administrator. All the login protection falls apart.

## What to look for in the code

- Look for a decoding of the token (decode, atob on the middle of the token) with no verification function.
- Look for a verification that accepts the algorithm stated in the token itself, or accepts none.
- Look for a signing secret that is weak, written in the code, or the same in test and production.
- Look for a role read from the token in a Worker and then used to grant rights, with no check in the database.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to show where each token is verified, with which library, which enforced algorithm and where the secret comes from, without displaying its value.
- On http://localhost, send a request with an obviously fake token (for example the text test-invalid-token) and check that it is refused.
- Check in the repository that the signing secret is not written in the code and that it is read from the Cloudflare or Supabase secrets.

## Fix

- Use Supabase's verification function (getUser) or a well-known library, enforcing the expected algorithm.
- Store the secret in the platform's secret variables and change it if it has been exposed.
- Read the user's role from the database again rather than trusting the token for sensitive actions.

## Example

A consultant wrote a Worker that reads the email address in the token sent by the browser to display invoices. Without signature verification, someone can put in another customer's email and see their invoices.

*Method adapted from the "hunt-api-misconfig" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
