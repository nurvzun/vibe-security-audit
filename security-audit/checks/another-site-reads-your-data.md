# Another site reads data meant for logged-in people

CORS settings say which other sites are allowed to read the responses from the tool's server. If they are too broad, a rigged site can read data meant for logged-in people, through a customer's browser or the browser of the tool's owner. This can expose the list of quotes, bookings or personal information.

## What to look for in the code

- Look for a server that copies the received Origin header into Access-Control-Allow-Origin without comparing it to a list.
- Look for Access-Control-Allow-Credentials: true combined with a copied origin or with the value null.
- Look for an origin comparison done with includes(), indexOf(), startsWith() or endsWith() instead of an exact equality.
- Look for an origin regular expression with an unescaped dot or with no end anchor.
- Look for http (not secure) origins accepted alongside https.
- Look, in the browser code, for a message listener (addEventListener('message')) that does not examine event.origin.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to find every place that sets the Access-Control headers and to explain the rule applied.
- Check that the list of allowed origins is hard-coded and contains only the tool's exact domains in https.
- On the local copy http://localhost, ask Claude Code to send a request to a test route with an invented Origin header, for example https://test-site.example: the response must not send back this origin. No request is sent to this invented site, it is only used as a header value.
- Read each message listener in the browser and check that it compares event.origin to an exact value before using the data.

## Fix

- Keep a closed list of exact origins (for example https://my-tool.example) and send back the origin only if it appears in the list exactly as is.
- Never accept the null origin and do not set Allow-Credentials to true without this strict list.
- If a route only serves public data, do not use cookies or credentials with it.
- If a regular expression is really necessary, escape the dots and anchor the start and the end.
- In the browser, compare event.origin by strict equality before any processing of a message.

## Example

A small booking platform on a Worker always sends back the received origin with Allow-Credentials set to true, to make testing simpler. A rigged page visited by a logged-in customer could then read their booking history and contact details. The fix: replace the copying with a comparison to the list https://my-tool.example and https://www.my-tool.example.

*Method adapted from the "hunt-cors" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
