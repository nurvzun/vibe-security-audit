# Admin page reachable without logging in

A page reserved for the tool's owner (dashboard, customer export, time slot management) can stay open to everyone if nothing checks the login on the server side. An unpublished address is not protection: it turns up in the page's code or in a shared link.

## What to look for in the code

- Look for routes such as /admin, /dashboard, /internal, /export or /api/admin with no session or role check.
- Look for protection that relies only on a complicated address or a password written in the page's code.
- Look for addresses of internal pages visible in the JavaScript files sent to the browser.
- Look for a recently added route that does not use the same check function as the others.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the server's routes and, for each one, the access check applied.
- On http://localhost, in a private browsing window without being logged in, open each admin page and check that it is refused.
- On localhost, log in with a test customer account and check that it cannot open the admin pages.

## Fix

- Put in place a shared login and role check, applied by default to all admin routes.
- Prefer a proven login system (Supabase Auth, Cloudflare Access) over a home-made password.
- Do not rely on an address being secret.

## Example

A naturopath has a /admin/export page that downloads the list of customers with their contact details and notes. The page is protected only because the address is not shown on the site.

*Method adapted from the "hunt-business-logic" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
