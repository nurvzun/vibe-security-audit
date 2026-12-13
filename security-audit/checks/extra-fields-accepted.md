# The server accepts fields it should not

If the server saves everything the request contains, a visitor can add unplanned fields such as role, is_admin, verified or price. That way they can give themselves rights or change a price.

## What to look for in the code

- Look for a save that takes the request body as is (update(req.body), insert(body), spreading the received object into the SQL query).
- Look for a users or customers table with sensitive columns (role, admin, payment_status, discount) that can be changed through the same route as the profile.
- Look for row-level security rules (RLS) on Supabase that let the user change their whole row, including the role.
- Look for the lack of a precise list of allowed fields per route.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list, for each write route, the fields that are actually accepted.
- On http://localhost, edit the profile of a test account by adding a role field equal to admin or verified equal to true, then check in the local database that these values have not changed.
- Read the Supabase RLS rules in the repository files to check that the sensitive columns cannot be changed by the user themselves.

## Fix

- Write an allowlist of accepted fields for each route and ignore the rest.
- Validate the format of the data with a schema (for example with a validation library already present in the project).
- Put the sensitive columns in a separate table that only the tool's owner can change, or protect them with dedicated Supabase rules.
- Never let the customer choose their role, payment status or price.

## Example

In a quote tool, the My profile page sends the name and phone number. By adding discount equal to 50 to the request, a customer gives themselves a permanent 50 percent discount on all their quotes.

*Method adapted from the "hunt-api-misconfig" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
