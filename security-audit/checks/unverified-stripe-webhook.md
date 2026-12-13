# Stripe payment confirmation accepted without a signature

The tool receives a message from Stripe saying that the payment succeeded. If the signature of this message is not verified, anyone can send a fake message and get the service without paying.

## What to look for in the code

- Look for a route that receives Stripe events (often /webhook or /stripe), reads the JSON and marks the order as paid without calling Stripe's signature verification function.
- Look for a missing read of the stripe-signature header or of the webhook secret (whsec_...).
- Look for the webhook secret written in plain text in the code instead of an environment variable or a Cloudflare/Supabase secret.
- Look for the same event being able to be processed twice (no record of the event identifiers already seen).
- Look for a return page such as thank-you or success that validates the order on its own, just because the customer lands on it.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to show the exact line where the signature is verified, and what happens if it is missing or wrong.
- Ask Claude Code, on http://localhost, to send the tool's local webhook route a fake event with no signature, with an order identifier TEST-WEBHOOK, and check that the response is a refusal and that nothing changes in the database.
- Open the local thank-you page directly without having paid and check that no booking is confirmed.

## Fix

- Use Stripe's official verification function (constructEvent or its asynchronous version for Workers) with the raw body of the request and the webhook secret.
- Reject with an error any request without a valid signature.
- Save the identifier of each processed event and ignore duplicates.
- Validate an order only from the verified webhook, never from the return page.
- Also check that the amount and currency of the event match the expected order.

## Example

A trainer sells access to an online module. Her Worker unlocks access as soon as it receives a message saying payment succeeded. Someone who guesses the webhook address could give themselves access to all the modules without paying.

*Method adapted from the "hunt-business-logic" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
