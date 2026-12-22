# Asking the team

## Asking the team

`submit_support_request` files a request with the Carusela team for the club this call acts on,
the same report the owner files at `/admin/support`. Use it for a feature that neither these
tools nor the club's admin screens have (`kind: "feature_request"`) and for something that should
work and does not (`kind: "bug"`).

0. **Before a `feature_request`, check the help and the admin screens.** Call
   `search_carusela_help` with what the owner wants, showing them the question as you ask it (if it is not in `tools/list`, say you cannot
   check the help from here, and that the owner can look in the admin screens or ask on
   `/admin/support`). If it names a screen that does it, send the owner there and stop: that is the
   answer, not a request. Only if the owner, told where the screen is, still wants Claude to be
   able to do it, offer a `feature_request` whose title says it is for Claude. Otherwise only what
   no tool and no screen does is a `feature_request`. A screen that fails is still a `bug`.
1. **Say it plainly, then offer.** "This is not supported here yet. Shall I send it to the
   Carusela team? They answer on your Support page." In the owner's language. Never promise that it
   will be built, or when.
2. **Show what you will send.** A title of one line and a description in the owner's words: what
   they asked for, what they were trying to achieve, which tool refused or was missing and what it
   answered. The title is 3 to 200 characters, the description 10 to 5000. No passwords, card
   numbers or a member's personal details. No club name or address in
   the arguments; the call already knows the club.
3. **File after their yes**, with a new `request_id` for each new request (reusing one for
   different content is refused as `conflict`). If the answer is uncertain,
   retry once with the same `request_id` and identical content; that never files twice.
4. **Report** the `follow_up` it returns: the team has been notified, and the answer and status
   appear on the club's `/admin/support` page.

Then carry on with whatever part of the goal the tools can do.

A tool answer that sends the club "to support" (a refund that failed at CardCom,
`payment_not_settled` when the member says they were charged, `order_refund_not_here`) is a
`kind: "bug"` request, filed the same way.

If the tool is not in `tools/list`, the owner files the same request on the Support page of their
club's admin (`/admin/support`). On `rate_limit` that page is refused too: tell the owner the
request can be sent once the oldest of the day's requests is a day old, or they can write to
support@carusela.com now. A seat that is not the owner or an admin cannot file one: ask the club's
owner to send it. Anyone can write to support@carusela.com. There is always one of these.
