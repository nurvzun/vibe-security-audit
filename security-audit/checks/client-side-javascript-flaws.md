# Flaws in the JavaScript that runs in the browser

Some flaws exist only in the JavaScript run by the browser, and the server sees nothing go by. A page that listens to messages from other windows without checking where they come from can obey any site. A page that sends a token or an identifier to "all windows" can let it leak.

## What to look for in the code

- Search for addEventListener('message', ...) or onmessage calls whose function does not compare event.origin to an exact address.
- Look for loose origin checks: indexOf, includes, endsWith, or a regular expression with no anchor, instead of a strict equality.
- Search for postMessage(..., '*') calls that send a token, a session identifier, a code or customer data.
- Follow data read from location.hash, location.search or document.referrer and then sent into innerHTML, location, eval or the address of a script.
- Look for global variables (window.config, window.settings) read further on to build an address or HTML, while the page also displays HTML supplied by visitors.
- Check whether a "theme" or "custom CSS" field is left open to visitors.
- Search for a service worker file (sw.js) or a way to upload .js files served from the tool's domain.
- Look for an old version of jQuery (before 3.5.0) combined with .html() or .append() on visitor content.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to read each message handler and to say, for each one, which exact origin it accepts and where the received data goes.
- Ask for the list of all postMessage calls and their second argument: '*' must be justified and must never go with sensitive data.
- Have the jQuery version checked in package.json or in the included files, if it is used, without installing or updating anything during the check.
- On http://localhost, open a page with a harmless test fragment, for example #Test-Anchor-4821, and check that it is not copied into the page as HTML.
- Check by reading the code whether a free style field is offered to visitors.

## Fix

- In each message handler, compare event.origin to a list of exact addresses (for example https://checkout.stripe.com) and ignore everything else.
- Never treat received data as HTML or code; check its shape (expected type, expected fields).
- Replace '*' with the exact address of the receiving window in postMessage.
- Do not read configuration information through global variables that HTML could shadow; declare them as constants in the code.
- Update jQuery, or remove it if it is no longer used.
- Do not allow free CSS; offer a choice of colors from a fixed list.
- Do not serve files uploaded by visitors from the same domain as the application.

## Example

A quoting tool embeds a payment widget in an embedded window. The main page listens to messages to display "payment successful" and to record the quote as paid. If it does not check the origin, any site that opens the tool can send a fake "paid" message. Fix: check the exact origin, and above all confirm the payment on the server side using the signed Stripe webhook.

*Method adapted from the "hunt-dom" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
