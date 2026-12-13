# Quote PDF built from raw input

When a PDF (quote, invoice) is built from an HTML page by an automated browser, the fields typed by the client can be read as code if they are not neutralized. The generator can then fetch internal resources or display content that should not appear.

## What to look for in the code

- Look for an HTML quote template assembled by joining text with the name, address or description typed by the client.
- Look for rendering with innerHTML or a template engine option that turns off escaping.
- Look for the use of a browser rendering service (Cloudflare Browser Rendering, Puppeteer, external PDF service) with no network restriction and JavaScript left on.
- Look for a route that accepts full HTML sent by the browser to convert it into a PDF.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to point out every place where client input is inserted into the PDF template and whether it is escaped.
- On http://localhost, create a test quote with <b>Test Client</b> as the client name: if the PDF shows "Test Client" in bold instead of the text with the angle brackets, the input is not neutralized.
- Check that the generation route only accepts data (name, lines, amounts) and not ready-made HTML.

## Fix

- Escape all input before inserting it into the HTML, or use a template engine that escapes by default.
- Build the HTML on the server side from structured data, never accept HTML supplied by the browser.
- Turn off JavaScript and block network requests in the rendering browser, except to the resources the tool itself needs (logo, font).
- Consider a library that creates the PDF directly without going through a browser.

## Example

A tradesperson generates PDF quotes in a Worker from the fields filled in by the prospect. A prospect types a tag in the "company" field and the generator interprets it. With the fields escaped and the network cut off for the rendering engine, the text simply appears as it was typed.

*Method adapted from the "hunt-file-upload" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
