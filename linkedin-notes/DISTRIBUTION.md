# HCM Monday notes: distribution plan

Every Monday at **08:00 IST**, one note goes out from Dr. Niladri Bihari Nayak's own accounts. LinkedIn first, then the same note repurposed to the other channels. Notes are made and approved one episode at a time, never in bulk.

## Accounts (confirmed 17 Dec 2026)

- **LinkedIn:** personal profile (primary, posts as Dr. Niladri Bihari Nayak) and the business page (secondary, same note a few hours later or as a reshare).
- **Facebook:** business Page (verified). Personal profile is not auto-posted.
- **Instagram:** business account (verified), linked to the Facebook Page.
- **Personal Facebook and Instagram accounts:** not part of the automated run.

## Channel matrix

| Channel | Format | How it goes out | Automation status |
|---|---|---|---|
| LinkedIn (personal profile) | The note image, or a PDF carousel; hook, 3 bullets, 1 question | Pabbly (LinkedIn: multi-image / carousel / share text with image) or LinkedIn's own scheduler | Phase 1, start 24 Dec 2026 |
| Facebook (Page) | Same image + short caption | Pabbly (Facebook Pages: page photo / multi-image post) | Phase 2. Pages only; personal profiles cannot be API-posted |
| Instagram (Business/Creator) | 4:5 image or carousel, hashtags | Pabbly (Instagram for Business: photo / carousel) | Phase 2. Needs the account linked to the Facebook Page |
| Threads | Image + up to 500 characters | Pabbly (Meta Threads) | Phase 2 |
| Pinterest | Tall pin, title, description, link to the repo hub | Pabbly (Pinterest: Create Pin) | Phase 2 |
| YouTube (video) | 30 to 60 s vertical video of the note, voiceover | vidIQ (YouTube is connected, upload with a publish time) | Phase 3 |
| YouTube Shorts | Same vertical video, under 60 s, "#Shorts" in title | vidIQ | Phase 3 |
| Instagram Reels | Same vertical video | Pabbly (Create Reel Video) or Facebook/Instagram Reel actions | Phase 3 |
| WhatsApp (Channel / Community) | Image + 2-line caption | Manual, or WhatsApp's own scheduling where available. Pabbly's WhatsApp actions send 1:1 and template messages only, not Channels or groups | Phase 4, manual |
| Substack | Short article built from the note + the image | Manual, using Substack's built-in scheduler (no public posting API) | Phase 4, manual |
| Medium | Same article, canonical link to the Substack post | Manual. Medium no longer issues new API tokens | Phase 4, manual |
| TagMango | Community post or lesson drop with the note and the hub link | Manual (no confirmed post-to-community automation found) | Phase 4, manual |

## How the weekly run works

1. **Master calendar** (one Google Sheet, one row per week, from `schedule.csv`): date, note image link, caption per channel, status.
2. **Approve:** Niladri sets Status = Approved by Wednesday evening. Only approved rows post.
3. **Fire:** a Pabbly Schedule workflow runs every Monday 08:00 IST (account time zone set to IST), reads that week's approved row and posts to the connected channels in parallel.
4. **Failures:** Pabbly emails on any failed step. Fix and re-run the same day.
5. **Manual batch (about 15 minutes a week):** schedule the Substack article and Medium story, the WhatsApp update and the TagMango post for the same Monday.

## Caption variants (written per episode)

- **LinkedIn:** one hook line, three bullets, one question. Keep external links out of the body; put the hub link in the first comment.
- **Facebook / Instagram:** two lines + 5 to 8 hashtags.
- **Threads:** under 500 characters, one idea, one question.
- **Pinterest:** title under 100 characters, keyword-rich description, link to the stream hub.
- **Video:** 3-second hook on the title banner, then the 8 boxes at reading speed.
- **Substack / Medium:** 300 to 500 words that retell the note, with the image on top.

## Rollout

| Phase | When | Adds |
|---|---|---|
| 1 | Mon 28 Dec 2026 (Week 0) | LinkedIn only |
| 2 | From Mon 11 Jan 2027 (Week 2) | Facebook Page, Instagram, Threads, Pinterest |
| 3 | From Week 4 | Vertical video: YouTube, Shorts, Reels |
| 4 | From Week 4 | Substack, Medium, WhatsApp, TagMango (manual batch) |

## Before launch

- Connect LinkedIn, Facebook Page, Instagram, Threads and Pinterest in Pabbly (each is a hosted login page).
- Confirm Instagram is Business or Creator and linked to the Facebook Page.
- Set the Pabbly account time zone to Asia/Kolkata.
- Keep a 2-week buffer: the next two episodes drawn and approved before each Monday.

## Rules

- Posts go out only from Niladri's own accounts, only after he marks the row Approved.
- Illustrative line stays on every note: fictional OmniVerse case, not tenant-tested.
- Soft call to action only: link to the stream hub.
