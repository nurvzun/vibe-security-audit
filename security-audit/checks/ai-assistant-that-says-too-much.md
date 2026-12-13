# AI assistant that can be manipulated by rigged text

An AI assistant built into the tool reads text that the tool's owner does not control (customer messages, uploaded documents, web pages). This text can contain hidden instructions that push it to reveal another customer's data, to display an image that sends information to an outside site, or to trigger an action (refund, email) without the approval of the tool's owner. The real danger is not what the AI says, but what the tool's functions and data allow it to do.

## What to look for in the code

- Look for functions made available to the AI (customer search, booking lookup, email sending, Stripe refund) that take an identifier supplied by the AI instead of the logged-in user.
- Look for D1 or Supabase queries run for the AI that do not filter by the user's session identifier.
- Look for an AI response displayed with Markdown or HTML rendering that automatically loads external images and links, or through innerHTML.
- Look for keys, internal addresses or confidential information written in the assistant's system instructions.
- Look for sensitive actions carried out directly by the AI without human confirmation.
- Look for a missing limit on the number of AI calls per visitor.

## Check it safely

Read the code. Tests run only against the local copy (http://localhost), with harmless test values, and each one waits for the tool owner's approval.

- Ask Claude Code to list each function the assistant can reach and, for each one, where the identifier used in the database query comes from.
- Read the assistant's system instructions and check that no secret appears in them.
- On http://localhost, create two test accounts A and B, save a made-up booking for B with a unique marker such as TEST-ZK42, then from A ask the assistant to find this marker. Repeat twice in fresh sessions: only an exact return of the marker proves a leak, an invented answer is not one.
- Check in the display code whether images contained in an AI response are loaded automatically.

## Fix

- Filter all data on the server side with the logged-in user, never with what the AI suggests.
- Treat any text coming from outside as plain data and give the assistant as few functions as possible.
- Display responses as plain text, or allow images only from the tool's own domains.
- Require explicit confirmation from the tool's owner for any action that costs money, sends a message or changes data.
- Remove every secret from the system instructions and keep it in the server's secrets.
- Set a call limit per user and a spending cap with the AI provider.

## Example

A coach adds a chatbot that answers questions about bookings. The search function accepts any email supplied by the AI. A visitor who words their request cleverly gets another customer's appointments. Once the search is tied to the session of the logged-in person, the AI can only see the bookings of the person it is talking to.

*Method adapted from the "hunt-llm-ai" skill of Claude-BugHunter (CC BY 4.0), rewritten. See CREDITS.md.*
