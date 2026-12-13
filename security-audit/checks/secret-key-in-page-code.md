# Secret key sent in the browser code

Everything in the JavaScript of the tool's pages can be read by any visitor. If a Stripe secret key or the Supabase service key is in there, someone can create refunds, read the whole database or erase everything.

## What to look for in the code

- Look for a Stripe key starting with sk_live or sk_test, or a restricted key rk_, in a file used by the page.
- Look for the Supabase service_role key used on the browser side (only the anon key is meant for that, with RLS enabled).
- Look for public environment variables (prefixes NEXT_PUBLIC_, VITE_, PUBLIC_) that contain a secret.
- Look for .env files, .map files or configuration folders published with the site.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to search the tool's repository for secret key patterns and to say which ones end up in the files sent to the browser, giving only the file and the line, with the value masked, and never copying the full key.
- On http://localhost, open the developer tools, Sources tab, and search for sk_ or service_role in the loaded files.
- Check in the repository's deployment settings that .env and .map files are not published.

## Fix

- Keep secret keys on the server side only, in Cloudflare secrets (wrangler secret) or Supabase secrets.
- Revoke any exposed secret key and create a new one in Stripe or Supabase.
- On the page side, use only the Stripe public key (pk_) and the Supabase anon key, with RLS enabled everywhere.

## Example

A jewelry maker put her Stripe secret key in her shop's JavaScript file to go faster. Any visitor can read it and carry out operations on her Stripe account.

*Method adapted from the "hunt-spa-api" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
