# Visitor input inserted into an API address

When the tool's server builds the address of another service (Supabase, Stripe, the tool's own API) by pasting visitor input into it, characters such as / ? # & can change the request. The visitor can then read another record or a hidden field.

## What to look for in the code

- Look for an address built by concatenation with a received value, for example the Supabase REST API followed by the name typed in.
- Look for missing encoding of the values inserted into paths or parameters (no encodeURIComponent).
- Look for routes for search, password reset, or looking up a booking by name or by code.
- Look for detailed error messages sent back as is to the browser.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list every place where an address is built with visitor data.
- On http://localhost, type a test value such as test/abc?x=1 into a search field and check that the server treats it as plain text.
- Check that the visible error messages stay generic.

## Fix

- Encode each value with encodeURIComponent or go through the functions of the official client (supabase-js, Stripe SDK) rather than building addresses by hand.
- Validate the expected format (for example only letters, digits and hyphens for a booking code).
- Send back short error messages and keep the detail in the logs.

## Example

A tool lets people find their booking by typing its code. The Worker pastes this code into the address of the Supabase API; with special characters, it can be made to return other bookings or other columns.

*Method adapted from the "hunt-api-misconfig" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
