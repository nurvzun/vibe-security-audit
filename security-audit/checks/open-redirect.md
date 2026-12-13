# Open redirect to any website

If the tool sends the visitor to an address read from the URL (after login, after payment, after logout), someone can craft a link that starts with the tool's domain name but ends up on a fake site. Customers trust the link because it seems to come from the tool's owner. With a login through Google or another service, this can also leak a login code.

## What to look for in the code

- Look for parameters such as next, redirect, return, returnTo, url, dest, continue, success_url, cancel_url read from the URL and then used to redirect.
- On the Worker side, search for Response.redirect(valueReadFromTheURL) or a Location header built from a parameter.
- On the browser side, search for location.href, location.assign, location.replace or window.open receiving a value read from location.search or location.hash.
- Look for weak checks on the address: startsWith('/') alone (which lets //other-site through), includes('mydomain'), endsWith('mydomain').
- Check whether the Stripe return addresses (success_url, cancel_url) are built from what the visitor sends.
- Look for any function that fetches, on the server side, an address supplied by the visitor.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list every redirect in the code and, for each one, where the destination address comes from.
- On http://localhost, open for example http://localhost:8787/login?next=//localhost:9999/test-redirection and look at the Location header returned in the Network tab, without logging in. If it points to port 9999, the redirect is not restricted.
- If the redirect only happens after login, do not give credentials to Claude Code: either read the redirect code, or the solopreneur logs in personally with a local test account.
- Run the same test with next=/dashboard to confirm that normal internal redirects still work.
- Check by reading the code that the Stripe return addresses are set on the server side.

## Fix

- Accept internal paths only: the value must start with a single / and not with // or /\.
- Better still, use a closed list of destinations (for example ?return=quote translated into /quote in the code).
- If a full address is needed, parse it with new URL() and compare the host against an exact list of allowed domains.
- Set Stripe's success_url and cancel_url in the server code, never from data sent by the visitor.
- If a value is rejected, redirect to a default page of the tool.

## Example

A booking tool uses /login?next=... to send the customer back to their booking after login. Without a check, a link sent by email can show the tool's domain and then switch to a fake payment page that imitates the tool's own. Fix: accept only internal paths or a closed list of pages.

*Method adapted from the "hunt-open-redirect" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
