# Files sent by customers are poorly checked

If the tool accepts files (logo, attachment, supporting document) with no checks, a visitor can upload a file that runs in other users' browsers when it is displayed, for example an SVG image or a disguised HTML page. They can also choose a file name that overwrites another file, or send huge files that drive up the storage bill of the tool's owner.

## What to look for in the code

- Look for an upload route that relies only on the type announced by the browser (Content-Type) or on the extension in the name.
- Look for a file name chosen by the user and reused as is to save it in R2 or Supabase Storage.
- Look for SVG, HTML or XML types being accepted, or a missing list of allowed types.
- Look for a missing size limit checked on the server side.
- Look for files served from the same domain as the application, with no header that forces a download.
- Look for a public Supabase Storage or R2 bucket that contains customer documents.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to show the code that receives and saves the files, and to explain which checks exist.
- On http://localhost, upload a small text file containing "test file" but renamed test.png: if it is accepted as an image, the check relies on the name.
- On localhost, upload a file named "my test with spaces.png" and see what name it is saved under.
- Open a file already uploaded on localhost and look at the response headers in the Network tab (content type, forced download or not).
- Ask Claude Code to search the project's code and configuration files (Supabase migrations, Worker configuration) to see whether the bucket is declared public or private.

## Fix

- Accept only a short list of types (for example JPEG, PNG, PDF) and check the first bytes of the file on the server side, not just the extension.
- Refuse SVG and HTML files, or convert them to a plain image before storing them.
- Rename each file with a random identifier and keep the original name only as displayed data.
- Set a maximum size on the server side (for example 5 MB).
- Make the bucket private and give access through signed links with a limited lifetime, tied to the user concerned.
- Serve files with Content-Disposition: attachment and X-Content-Type-Options: nosniff, ideally from a separate subdomain.

## Example

A quote tool lets the customer upload their logo to personalize it. If a booby-trapped SVG file is accepted and then displayed in the admin area of the tool's owner, it can act with the owner's open session. By accepting only verified PNG and JPEG files stored in a private bucket, the problem goes away.

*Method adapted from the "hunt-file-upload" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
