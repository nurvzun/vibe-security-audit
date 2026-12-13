# Screen protected, but the API behind it left open

The tool's interface can require a login while the API routes it calls check nothing. Since the page's code lists all these routes, anyone can call them directly and read or change the tool's data.

## What to look for in the code

- Look for API routes with no session check, while the page that calls them asks for a login.
- Look for a group of routes added later that does not use the shared check function.
- Look, on Supabase, for tables without row level security (RLS) enabled, or with rules that allow everyone.
- Look for routes that return a missing field error instead of a refusal when you are not logged in.
- Look for responses that return unnecessary columns or detailed technical errors.
- Look for test or development routes left active.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the API routes and, for each one, the login check and owner check applied.
- On http://localhost, without being logged in, call a reference protected route to see what a refusal looks like, then call the other routes in read mode and compare.
- On localhost, log in with two test accounts (Test Customer A, Test Customer B) and check that A cannot read B's data by changing the identifier.
- Read the Supabase migration files in the repository, or the local Supabase instance, to check that RLS is enabled on every table, and read the rules.

## Fix

- Apply the login check by default to all routes, and explicitly open only the public routes.
- Also check that the requested record really belongs to the logged-in user.
- Enable RLS on all Supabase tables with per-user rules.
- Remove the test routes before going live and return generic errors.

## Example

A quoting tool has a My quotes page protected by a login. The /api/quotes route that supplies the list does not check the session: by calling it directly, you get every customer's quotes with names and amounts.

*Method adapted from the "hunt-spa-api" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
