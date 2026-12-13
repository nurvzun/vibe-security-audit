# Someone takes over an account

A poorly designed forgotten password feature, an email change with no confirmation, or a magic login link that is too permissive can let a stranger take over an account. They could then change the prices, hijack the payment links or read customer data. The victim can end up locked out of their own account.

## What to look for in the code

- Look for a reset link built from the address received in the request (Host or X-Forwarded-Host header) instead of a site address set in the configuration.
- Look for short reset codes (for example 6 digits) with no limit on the number of attempts.
- Look for reset tokens with no expiry date, that can be reused several times, or that stay valid when a new one is requested.
- Look for an email or password change accepted without asking for the current password again or sending a confirmation to the old address.
- Look for a reset page that loads external scripts (analytics, fonts) while the token is in the address.
- Look for a magic link or code login that opens a session from the email or number alone, without checking the code.
- Look for a pending account (invitation not accepted, email not confirmed) that another email can be attached to.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to describe the "forgotten password" and "change email" flows step by step, and to say where the address of the link that gets sent comes from.
- On http://localhost, with a test account and a test mailbox, request a reset, use the link once, then use it again: the second time must fail.
- On localhost, request two reset links in a row for the test account: the first one must have become invalid.
- On localhost, try to change the test account's email without entering the current password: the tool must ask for it.
- Read the code to check that a limit on attempts exists for code entry.

## Fix

- Build all links sent by email from a site address set in the configuration.
- Use long, random, single-use tokens that are valid for a short time (for example 30 minutes), and cancel the old ones on each new request.
- Limit the number of attempts on codes and logins.
- Require the current password to change the email or password, and notify the old address by email.
- Add Referrer-Policy: no-referrer on the reset page and avoid loading third-party scripts there.
- With Supabase Auth, leave email confirmation and double confirmation on address change turned on, and set the site address in the settings.

## Example

A photographer manages bookings in a small tool. The "change email" page does not ask for the password again: someone who finds the computer left open replaces the email with their own, requests a new password and takes the account, along with the Stripe links and the customer list.

*Method adapted from the "hunt-ato" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
