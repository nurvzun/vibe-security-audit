# A customer sees another customer's data

If the tool shows a quote, a booking or an invoice based on a simple number in the address, someone can change that number and see another customer's document. In serious cases, they can also change it or delete it. The tool then exposes names, addresses and amounts, which is a problem for trust and for GDPR.

## What to look for in the code

- Look for addresses or routes like /quotes/:id, /bookings/:id, /invoice?id= in the Worker or the API.
- Look for D1 queries such as SELECT ... WHERE id = ? with no extra condition on the owner (user_id, client_id, email of the logged-in account).
- On the Supabase side: look for tables without RLS enabled, or RLS rules like "true" that let everything through.
- On the Supabase side: look for the service_role key used in browser code (it ignores all the rules).
- Look for an account or organization identifier read from the body of the request sent by the browser, instead of being worked out from the session on the server side.
- Look for numbers that follow each other (1, 2, 3...) for quotes or bookings, which are easy to guess.
- Look for a resource where reading (GET) is protected but changing or deleting (POST, PUT, DELETE) is not.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the routes that receive an identifier and, for each one, to say whether the query checks the owner.
- On http://localhost, create two test accounts named "Test A" and "Test B", create a quote with account A, then open that quote's address while logged in as B: the server must refuse (403 or 404 error).
- Still on localhost, logged in as B, try to change the title of A's quote to "test attempt" through the interface or the browser's network tool: the change must be refused.
- In local Supabase, check in the dashboard that RLS is enabled on every table that contains customer data.

## Fix

- Always add the owner to every query: WHERE id = ? AND user_id = ? with the identifier taken from the session on the server side, never from the browser.
- Apply the same check to all actions (read, change, delete), not only to display.
- In Supabase, enable RLS on all tables and write rules like auth.uid() = user_id; keep the service_role key on the server side only.
- Use long, random identifiers (UUID) for shared links, on top of the owner check (it is not enough protection on its own).
- Return an identical response (404) whether the object does not exist or belongs to someone else, so that nothing can be guessed.

## Example

A coach sends each customer a link mytool.example/quotes/42. A curious customer types /quotes/41 and discovers another customer's quote, name and price, because the Worker looks up the quote by its number only.

*Method adapted from the "hunt-idor" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
