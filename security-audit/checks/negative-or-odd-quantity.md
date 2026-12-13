# Negative or decimal quantities are accepted

If the server multiplies price by quantity without checking the quantity, a line with a negative quantity lowers the total. An order can then cost almost nothing, or even a negative amount.

## What to look for in the code

- Look for a calculation like quantity times price with no check that the quantity is a whole number greater than or equal to 1.
- Look for fields for number of people, number of hours or number of seats that accept 0, negative values or decimals such as 0.0001.
- Look for a missing upper limit (for example 500 participants for a workshop with 10 seats).
- Look for a discount or promo code that can bring the total below zero.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list every numeric field the server receives and the validation rule for each one.
- Before the test, check that automatic email sending is switched off or in test mode on the local copy, so that no quote is sent to the outside.
- On http://localhost, create a test quote named TEST-QUANTITY with a quantity of -1, then 0, then 1.5, and check that the server refuses with a clear message.
- Check that the final total can never go below a sensible minimum (never negative).

## Fix

- Validate on the server: a whole number, at least 1, at most a reasonable limit that fits the business.
- Reject the whole request if a single line is invalid, rather than correcting it silently.
- Block any total less than or equal to zero before creating the payment.
- Also add a constraint in the database (CHECK on the quantity column) as a safety net.

## Example

A home caterer offers an online quote with several dishes. By adding a dessert line with a quantity of -5, the total drops from 400 to 150 euros and the quote is sent to the client automatically.

*Method adapted from the "hunt-business-logic" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
