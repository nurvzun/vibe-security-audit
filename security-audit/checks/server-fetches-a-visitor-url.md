# Server fetches an address supplied by the visitor

If the tool's server fetches a page or an image from an address given by a visitor, that visitor can push it to query internal or private addresses. They can then get hold of information that was never meant to leave, such as keys or responses from internal services. The server can also be used as a relay to send requests elsewhere in the name of the tool's owner.

## What to look for in the code

- Look for a server-side fetch() (Worker, Supabase Edge function, API route) whose address comes from a parameter such as url, link, image, source, webhook or callback.
- Look for a feature that previews a link, imports from an address, generates a PDF or takes a screenshot from a page supplied by the user.
- Look for a field where the customer can save their own notification address (webhook) that the tool's server will then call.
- Look for an address check done before the request, but with redirects then followed automatically.
- Look for a list of forbidden addresses (blocklist) instead of a list of allowed addresses.
- Look for a quote PDF generator that accepts free HTML typed in by the customer.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the outgoing network calls made by the server and to say where the address used comes from.
- For each one, check whether there is a closed list of allowed domains and whether redirects are turned off or checked again.
- On the local copy http://localhost, type into the field concerned an address outside the allowed list that points to the local copy of the tool itself, for example http://localhost:8787/test-page: the tool must refuse with a clear message.
- On the local copy, type an address that leads to nothing real, such as file:///nonexistent-test-file or ftp://localhost/test: the tool must refuse anything that is not https, without trying to open it.

## Fix

- Avoid letting the visitor choose an address that the server will call. If it cannot be avoided, accept only a closed list of known domains.
- Accept only the https protocol and refuse raw IP addresses, localhost and private ranges.
- Turn off automatic redirect following (redirect: 'manual' in fetch) or check each destination again.
- For a quote PDF, generate the document from the tool's own templates and escape the text entered, without accepting free HTML.
- Limit the response time and the size of the responses fetched, and do not send the raw response back to the visitor.

## Example

A quote tool lets the customer paste the address of their logo so that it appears on the PDF. The Worker downloads this address with no check. Someone could put an internal address there to make private information show up in the PDF. The fix: accept only an image file upload, or only https addresses from a short list of domains.

*Method adapted from the "hunt-ssrf" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
