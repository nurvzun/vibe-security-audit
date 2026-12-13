# Secret keys readable by any visitor

If a secret key (Stripe, Supabase service_role, AI API key) ends up in the files sent to the browser, anyone can read it and use it in place of the tool's owner: create refunds, read the whole database, use up their AI credit. "Source map" files (.map) published in production also make it possible to rebuild all of the tool's source code in readable form. A key exposed once stays compromised even after a new deployment.

## What to look for in the code

- Look for a string starting with sk_live_ or sk_test_ (Stripe secret key) anywhere other than the server's secrets.
- Look for the word service_role or the Supabase service key in a file of the front-end folder (src, public, pages, components).
- Look for variables prefixed with VITE_, NEXT_PUBLIC_ or PUBLIC_ that contain a secret: this prefix makes them public.
- Look for a .env or .dev.vars file missing from .gitignore, or present in the public folder.
- Check whether, in the build configuration (vite.config, next.config), the sourcemap option is turned on for production.
- Look for files ending in .map in the output folder (dist, build, .next/static).

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to search the whole project for the patterns sk_live, sk_test, service_role, secret, api_key, and to say for each result whether it is on the server side or the browser side.
- Check that .env, .env.local and .dev.vars are listed in .gitignore, and ask whether any of them has already been committed to the git history.
- Ask Claude Code to read the build configuration to see whether source maps are turned on in production, and to list the .map files already present in the output folder, without running any command.
- Open the tool on http://localhost, then the browser's developer tools, Sources tab: if the original code shows up readable with its comments, source maps are being served.
- Still on localhost, search the loaded JavaScript files (Network tab) for the beginning of the tool's secret keys.

## Fix

- Move every call that uses a secret key into the Cloudflare Worker (secret added by the tool's owner themselves in the Cloudflare dashboard) or into a Supabase server function.
- On the browser side, keep only the keys meant to be public: the Stripe publishable key pk_ and the Supabase anon key, with RLS rules enabled.
- Turn off source maps in production (for example build.sourcemap set to false in Vite) or delete them before deployment, then clear the CDN cache.
- If a key has been exposed, regenerate it immediately in the service's dashboard (Stripe, Supabase, AI provider): redeploying is not enough.
- Add the environment files to .gitignore and, if needed, ask Claude Code how to remove them from the history.

## Example

A quote tool calls Stripe directly from the page to create a payment link, with the sk_live key written in the JavaScript file. A curious visitor opens the browser tools, copies the key and can issue refunds on the Stripe account of the tool's owner. The fix: the browser asks the Worker to create the link, and only the public key stays visible.

*Method adapted from the "hunt-source-leak" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
