# The same slot booked by two customers

Two people who book the same slot at the same moment can both receive a confirmation, because the server checks availability and then saves the booking in two separate steps. The tool's owner ends up with two appointments at the same time and an unhappy customer.

## What to look for in the code

- Look for a query that checks the slot is free, followed by a separate insert of the booking.
- Look for a missing uniqueness constraint in the database on the date and time pair (or resource and slot).
- Look for a number of remaining places that is read, decreased in the code, then written back.
- Look for a Stripe payment started before the place is actually held.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to show the exact path between choosing the slot and saving the booking, and whether there is a window between the check and the write.
- On http://localhost, open two tabs with two test customers (Test One, Test Two), choose the same slot and confirm almost together. Check that only one booking is accepted.
- Inspect the local database to make sure there are not two rows for the same slot.

## Fix

- Add a uniqueness constraint in the database on the slot, so that the second insert always fails.
- Make the booking with a single insert and handle the duplicate error cleanly with a message to the customer.
- For workshops with limited places, decrease the places with a conditional update in a single query.
- Hold the place temporarily before sending the customer to payment, then release it if the payment fails.

## Example

A beautician has an online booking tool. Two customers choose Saturday 10 am at the same moment, both receive a confirmation and turn up together.

*Method adapted from the "hunt-race-condition" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
