# ChatGPT_Cleaner

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Built with Claude Code](https://img.shields.io/badge/built%20with-Claude%20Code-b083f0.svg)](https://claude.com/claude-code)

**A checklist for mass-deleting your chatgpt.com conversation history.**
ChatGPT_Cleaner drops a small panel into the chatgpt.com page itself,
listing every conversation in your **Recents** sidebar with a checkbox next
to it, so you can tick the ones you don't want and delete them all in one
pass — instead of hunting down and trashing chats one at a time.

> **Want everything gone?** You don't need this tool: chatgpt.com's own
> **Settings → Data controls → Delete all chats** wipes your whole history in
> one click. ChatGPT_Cleaner is for when you want to **pick which** chats to
> delete and keep the rest.

<img src="screenshots/chatgpt-cleaner.png" width="380" alt="The cleaner panel listing recent conversations with checkboxes (made-up titles)">

## Usage

There are two ways to run it. Both run the exact same code in your
chatgpt.com tab; the bookmarklet just saves you opening the console.

### Option A — bookmarklet (one click)

A *bookmarklet* is a bookmark whose address is JavaScript instead of a web
page: clicking it runs that code in the tab you're looking at.

**One-time setup (easiest):** from a local clone, run
`open browser/install.html` and drag the green **ChatGPT Cleaner** button
onto your bookmarks bar. (It has to be opened from a clone: GitHub won't
render a page or a link that contains JavaScript.)

**Or set it up by hand:**

1. Copy the contents of
   [`browser/chatgpt-cleaner.bookmarklet.txt`](browser/chatgpt-cleaner.bookmarklet.txt)
   (one long line starting with `javascript:`). From a local clone:
   `pbcopy < browser/chatgpt-cleaner.bookmarklet.txt`.
2. Make a bookmark and replace its address with what you copied:
   - **Safari:** bookmark any page (`⌘D`), then Bookmarks ▸ Edit Bookmarks,
     right-click it ▸ **Edit Address…**, paste, and rename it
     "ChatGPT Cleaner".
   - **Chrome/Edge:** Bookmark manager (`⌘⌥B`) ▸ ⋮ ▸ **Add new bookmark**,
     name it "ChatGPT Cleaner", paste into **URL**.
   - **Firefox:** right-click the bookmarks toolbar ▸ **Add Bookmark…**,
     paste into **URL**.

**Each time:** open [chatgpt.com](https://chatgpt.com) (logged in), click
the **ChatGPT Cleaner** bookmark, and the panel appears. When the project
is updated, repeat the setup to pick up the new version — the bookmark
holds its own copy of the code.

### Option B — paste into the console

1. Log in to [chatgpt.com](https://chatgpt.com) in your browser.
2. Open the JavaScript console:
   - **Safari:** `⌘⌥C`. *(First time only: Safari ▸ Settings ▸ Advanced ▸
     "Show features for web developers", to reveal the Develop menu this
     belongs to.)*
   - **Chrome/Edge/Firefox:** `⌘⌥I` / `F12`, then the **Console** tab.
3. Copy [`browser/chatgpt-cleaner.console.js`](browser/chatgpt-cleaner.console.js).
   From a local clone: `cat browser/chatgpt-cleaner.console.js | pbcopy`.
4. Paste it into the console and press **Enter**. A panel appears in the
   top-right corner, listing your recents with checkboxes.
5. Tick the conversations you want gone, click **Delete selected**, confirm.

### The panel

| Control | Action |
|---|---|
| **Filter by title** box | Show only conversations whose title contains the text (any case) |
| Checkbox next to a conversation | Toggle it |
| **Select all** | Tick every conversation the filter is showing |
| **Select none** | Untick everything, shown or not |
| **Refresh** | Reload the list from chatgpt.com |
| **Delete selected** | Confirm, then delete every ticked conversation (the prompt says how many are hidden by the filter) |
| **×** (top-right) | Close the panel |

Re-running the script (click the bookmark or paste it again) removes the old panel and starts
fresh — the panel doesn't survive a page reload. Deleting matches exactly
what the trash icon in the chatgpt.com sidebar does — it cannot be undone
from this tool.

> **AI-authored:** every line of this project — code and docs — was written
> by [Claude Code](https://claude.com/claude-code), Anthropic's agentic
> coding tool. Review the source before pointing it at your real account.

## ⚠️ Disclaimer — use at your own risk

This project is provided **as-is, with no warranty, and no affiliation with
or endorsement by OpenAI.**

- **It's not an official API.** There's no public, documented API for a
  user's own conversation history. This drives OpenAI's private,
  reverse-engineered `backend-api` endpoints, which can change, break, or
  start rejecting requests **at any time, without notice**.
- **Deletion is permanent.** There's no undo, trash-recovery, or
  confirmation beyond the one dialog this tool shows. **Double-check your
  selection before confirming.**
- **Automating chatgpt.com may be against OpenAI's Terms of Service.** This
  is your decision and your risk — run it only against your own account.
- **No liability.** Licensed [MIT](LICENSE), provided "AS IS." The
  author(s) and Anthropic aren't responsible for lost conversations,
  account restrictions, or any other consequence of using this tool.

Read the code before you run it — it's a single, dependency-free file with
no build step and no calls to any host but `chatgpt.com`.

## How it works

This runs as plain JavaScript **pasted into your browser's own console
while chatgpt.com is open** — not a separate program, not an extension. It
calls `fetch()` from inside the page you're already logged into, so the
browser attaches your session cookie itself; you never see or copy a
session token. That also sidesteps OpenAI's Cloudflare bot-management,
which blocks external HTTP clients (a Go program, curl, etc.) even with a
valid cookie — a request from *inside* the already-authenticated page isn't
a separate client trying to prove itself, so there's no challenge to fail.

## Project layout

```
browser/
  chatgpt-cleaner.console.js   The entire tool: paste into the console
  chatgpt-cleaner.bookmarklet.txt  The same code as a javascript: bookmark (generated)
  install.html                 Local page: drag a button to your bookmarks bar (generated)
  make-bookmarklet.py          Regenerates both from the console script
tools/screenshot/
  shot.sh                      Re-renders the screenshot against a mock backend
```

## License

MIT — see [LICENSE](LICENSE). Designed and built by
**[Claude Code](https://claude.com/claude-code)**.
