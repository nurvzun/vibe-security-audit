# Database queries built from the text a visitor types

If the tool pastes what a visitor types straight into a database query, someone can change the meaning of that query. They can then read other customers' quotes or bookings, or even change or delete rows. A single poorly protected search box is enough to expose the whole customer file.

## What to look for in the code

- Look for a prepare() call in a Worker with D1 that contains a string with ${...} or + signs instead of question marks followed by bind().
- Look for any SQL query made by assembling text (concatenation or template) from request.url, URL parameters, the form body or a cookie.
- Examine sorting and filters: look for a parameter like ?sort= or ?order= copied as is after ORDER BY or into a column name.
- Look for a Postgres function on Supabase, called by rpc(), that uses EXECUTE with assembled text, or a server-side call to a raw SQL query.
- Look for headers like User-Agent or Referer saved to the database through a hand-assembled query.
- Look for database error messages sent back as is to the browser.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list every place in the code that talks to the database and to say, for each one, whether the values go through bind() or parameters, or whether they are pasted into the text.
- Read the search, filter and sort functions in particular.
- On the local copy http://localhost, type into the search a test name containing an apostrophe, for example Test O'Brien: the result must be a normal search, with no database error shown.
- On the local copy, try a sort with an unknown value such as ?sort=test-column: the tool must refuse or fall back to the default sort, not crash.

## Fix

- Always use parameterized queries: with D1, write prepare('SELECT ... WHERE id = ?').bind(value) instead of inserting the value into the text.
- For Supabase, go through the official client (.eq(), .ilike(), etc.) rather than raw SQL; in a Postgres function, use parameters or format() with %L / %I, never a plain concatenation.
- For sorts and column names, use a closed list of allowed values (for example date, amount, name) and refuse everything else.
- Never send the raw database error message back to the visitor: show a generic message and keep the detail in the logs.
- Turn on and check the row-level access rules (RLS) in Supabase to limit the damage if a query is badly written.

## Example

A booking tool on a Cloudflare Worker offers a search for time slots by customer name. The code does prepare(`SELECT * FROM reservations WHERE name = '${name}'`). A malicious visitor could misuse this box to display all the bookings, with phone numbers and addresses. The fix is to write prepare('SELECT * FROM reservations WHERE name = ?').bind(name).

*Method adapted from the "hunt-sqli" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
