# Technical files and test pages left public

Test, diagnostic or API documentation pages left online can reveal the full list of the tool's routes, software versions or configuration details. They hand a ready-made map to someone with bad intentions, and sometimes unprotected admin routes.

## What to look for in the code

- Look for routes named debug, test, admin, info, version, health, status that return more than a simple "ok".
- Look for automatic API documentation (swagger, openapi, api-docs) turned on with no environment condition.
- Look for files such as package.json, Dockerfile, .DS_Store or a configuration file copied into the public folder.
- Look for a route that returns the environment variables or the Worker's env object to "help with debugging".

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list all the routes of the Worker or the application and, for each one, whether it requires being logged in.
- List the contents of the public folder (or the static assets) and spot anything that is not an image, a style sheet or an intended page.
- On http://localhost, open the diagnostic routes you found and look at what they display, without sending anything.

## Fix

- Delete the test routes, or protect them with a server-side administrator check.
- Limit health routes to a minimal response (for example "ok") with no version or configuration.
- Turn off the API documentation in production or put it behind authentication.
- Remove every technical file from the public folder and add .DS_Store to .gitignore.

## Example

During the development of a booking tool, a /debug route displayed the contents of the bookings table for testing. Forgotten, it stays reachable in production without logging in and shows the names, phone numbers and time slots of all the customers.

*Method adapted from the "hunt-source-leak" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
