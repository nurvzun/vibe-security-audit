# A JavaScript object merge that contaminates the whole server

In JavaScript, carelessly merging a received object into an existing object can change a value shared by every object in the program. The behavior of the whole server can change, for example an access check that starts saying yes.

## What to look for in the code

- Look for deep merge functions (merge, deepMerge, Object.assign in a loop, extend) applied to data received from the browser.
- Look for user settings or preferences merged recursively with a default configuration.
- Look for missing filtering of the special keys __proto__, constructor and prototype.
- Look for checks like if user.admin, where the property may be missing from the object.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to search for every object merge that touches received data and to check that they block the special keys.
- Check that the merge libraries in use are up to date in the dependency file, without installing anything.
- On http://localhost, send a preferences route a __proto__ field containing a simple marker test set to visible, check that it does not show up anywhere else, then restart the local server.

## Fix

- Copy only known fields instead of merging the whole received object.
- Reject any key named __proto__, constructor or prototype.
- Create configuration objects without a prototype (Object.create(null)) or use Map objects.
- Write access checks by reading the object's own properties, with a default value that refuses.

## Example

A booking Worker merges the display preferences sent by the customer with default settings. A special key slipped into those preferences makes admin show up as true for every session.

*Method adapted from the "hunt-api-misconfig" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
