# Outside code running in the tool's pages

If text typed by a visitor (name, message, booking comment) is displayed again as is, the browser can read it as code. That code then runs with the rights of the person viewing the page, for example the tool's owner in their admin dashboard. It can act on their behalf or read their session data. The most serious case is text saved in the database and then shown to other people, because it triggers on every view.

## What to look for in the code

- Look for places where text coming from a form, the URL or the D1/Supabase database is inserted into hand-built HTML, for example a string that assembles tags with variables in a Cloudflare Worker.
- Search for the use of innerHTML, outerHTML, document.write, insertAdjacentHTML, or in React dangerouslySetInnerHTML, in Vue v-html, with data typed by a visitor.
- Search for calls to eval, new Function, or setTimeout and setInterval that receive text instead of a function.
- Look for links whose address comes from a visitor (customer's website, link in a note) with no check that it starts with https:// or http://.
- Check whether file upload accepts SVG images or HTML files and serves them back from the tool's domain.
- Look for error or search pages that copy a parameter from the address (for example ?message= or ?q=) into the page.
- Check for a missing Content-Security-Policy header, or for unsafe-inline in that header.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list, by reading the code only, every place where data coming from a visitor ends up in HTML, and to say whether it is escaped.
- On http://localhost, fill in a form with a visible test name containing special characters, for example Test-Client-4821 "apostrophe' <i>italic</i>, then open the page that displays it.
- Treat the display as unprotected if the text appears in italics instead of showing the < and > signs as they are. If the characters appear as they are, it is fine.
- Open the page source in the browser (right click, then View page source) and check that the value appears as &lt;i&gt; and not <i>.
- Check in the browser tools (Network tab) whether the response from http://localhost contains a Content-Security-Policy header.

## Fix

- Display visitors' text as text: textContent instead of innerHTML, or let the framework (React, Vue, Svelte) do the automatic escaping without bypassing it.
- For hand-built HTML in a Worker, pass each value through an escaping function that replaces & < > " and ' with their safe equivalents.
- If a little formatting really has to be allowed, use a recognized cleaning library (for example DOMPurify), kept up to date, with a short list of allowed tags.
- For links supplied by a visitor, accept only addresses that start with https:// or http://.
- Refuse SVG and HTML at file upload, or serve them as a forced download (Content-Disposition: attachment header) from another domain.
- Add a strict Content-Security-Policy header, without unsafe-inline, as a safety net.

## Example

A booking tool shows the list of appointments in the admin area with the "customer message" field. The Worker assembles the HTML table by pasting this message in directly. A malicious visitor could slip in code that would run when the solopreneur opens their dashboard, with their administrator rights. Fix: escape the message before inserting it, or display it with textContent.

*Method adapted from the "hunt-xss" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
