# Promo code or credit used more than once

If the server first checks that a code has not been used, then marks it as used in a second step, two requests sent at the same moment both go through. A single-use code or a gift credit can then be spent several times.

## What to look for in the code

- Look for a database read (is the code still valid?) followed later by a separate write (mark as used).
- Look for a balance or a counter recalculated in the code and then written back, instead of a direct update in the database.
- Look for a missing uniqueness constraint in the database on the pair customer and promo code, or customer and offer.
- Look for a protection that only greys out the button after the first click.
- Look for a two-step process: immediate check, then the benefit granted later.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to find every limited action (promo code, gift card, welcome offer, free trial) and to say whether the check and the update happen in a single operation.
- On http://localhost, create a single-use test code TEST-PROMO-SINGLE-USE, apply it in two tabs, then confirm both almost at the same time, and check that only one goes through.
- Check in the local database that the usage counter is correct after the test.

## Fix

- Do the check and the update in a single query, for example an update that only touches the row if the code is still free, then check that a row was actually modified.
- Add a uniqueness constraint in the database to make double use impossible.
- On Supabase, group the operation in a database function. On D1, use a single query or an atomic batch.
- For Stripe, use Stripe promo codes with a usage limit rather than a home-made system.

## Example

A yoga teacher offers a WELCOME code valid once per person. By clicking twice very quickly, or from two tabs, a customer gets two free classes.

*Method adapted from the "hunt-race-condition" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
