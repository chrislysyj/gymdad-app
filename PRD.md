# Gym Dad App: Requirements

Dec 1, 2026 · @Chris Lysyj

## Overview

Gym Dad is a companion app for Jim's audience of about 700,000 TikTok followers: a free library of his exercises, workouts and recipes, plus a moderated place to ask him questions. It turns a following built on his age, humour and habit of helping people in the gym into a daily tool for beginners. Version one is a library and a forum; tracking and a paid tier come later.

## Goals and priorities

Utility comes first, audience growth second, and income third.

1. **Daily usefulness.** Give followers something they open at the gym: clear workouts, exercises and recipes from Jim.
2. **Audience growth.** Bring TikTok and Instagram followers into the app, and send app users back to his channels.
3. **Income, later.** Jim wants to earn more from his brand, but the route is not settled. A Patreon-style paid tier is the leading idea and is treated as a separate piece of thinking.

## Audience

The core user is a beginner who feels a little intimidated by the gym.

- **Primary:** younger women starting their gym journey, plus beginner men who are less confident.
- **Secondary:** established gym-goers who follow Jim mainly for the comedy and entertainment, not for day-to-day training.
- **What that means:** simple, friendly and low pressure, not a hardcore lifting log.
- **Why they follow Jim:** his age, and his habit of helping people in the gym, from using a machine to fixing one that is broken.

## Version 1 scope

Version one is a content library from Jim plus a moderated Q&A forum, with no tracking yet.

| Area | Included in version 1 |
| --- | --- |
| Exercise library | Jim's exercises, with his clips and how-to tips for using each machine |
| Workout library | Jim's workouts, built from those exercises |
| Recipes and meal prep | Jim's meals and meal-prep ideas with a macro breakdown, images, and a way to save them |
| Social links | Links and embeds for his TikTok and Instagram |
| Forum | Followers ask questions and Jim answers publicly; Jim and moderators join threads |
| Posting for Jim | The simplest possible way for Jim to add content, with help from Chris or helpers; linking to his TikTok if allowed |
| Sign-up | Date of birth at sign-up, 16 and over only |

## Safeguards and moderation

The forum is not a free-for-all: 16 and over only, public threads only, and automated flagging backed by human moderators.

- **Minimum age 16.** Date of birth entered at sign-up. This is deliberately simple, with no ID checks in version one, to avoid cost and friction. It is easy to falsify, so it is a first line, not a guarantee.
- **No direct messages.** Conversation stays in public threads where moderators can see it, because 16 and 17 year olds will be present.
- **Automated flagging.** Every post and comment is scanned as it is submitted for abuse, self-harm talk, spam, and adults trying to get personal with younger users. Flagged items go to a moderator queue, and the worst can be held back until someone approves them.
- **Human moderators.** Chris, Jim and one or two helpers make the final call. The scanner will sometimes miss things or over-flag, so it is a first filter only.
- **Later option.** Stronger age verification, such as ID or face-based checks through a third party, can be added if needed.

## Later phases

Version one is the library and the forum; each later phase builds on it, in an order still to be decided.

- **Follow and track workouts.** Users link into Jim's workouts and log how they do against them, so the app becomes a day-to-day gym tracker, starting with beginners. How users connect to a workout still needs design; the prototype previews it by letting users tick off each set, without saving anything.
- **Meal logging.** Calorie and macro tracking for each user's day, building on the recipe macros from version one.
- **Paid tier.** A Patreon-style subscription with behind-the-scenes footage, deeper insights and possibly one-to-one coaching. The free tier keeps the library and the forum.

## Branding, platforms and approach

- **Name:** Gym Dad, which is also Jim's social handle and plays on his first name.
- **Brand assets:** Chris has shared Jim's logo and imagery: the sketch-style Gym Dad logo, a blue GD mark and GYM DAD wordmark banners, a headshot of Jim, and a yellow-and-black Gymdad Jim poster (gym, comedy, help).
- **App style:** dark mode only. Near-black backgrounds and charcoal cards, with electric blue (#1FC8FF) for headings, buttons and highlights. Yellow marks the dad joke and posts waiting for Jim; red marks flagged posts. There is no light mode.
- **Logo:** the approved logo (EST. 2026) only exists with an APPROVED stamp over it, so the prototype uses the earlier EST. 2024 version until a clean file arrives.
- **Platforms:** iPhone first, with a Mac version as a bonus. The prototype is designed for iPhone and resizes for a Mac screen.
- **Today's output:** this requirements document and a clickable prototype, published at [chrislysyj.github.io/gymdad-app](https://chrislysyj.github.io/gymdad-app/) from the public repo [chrislysyj/gymdad-app](https://github.com/chrislysyj/gymdad-app). It is not an App Store app; a real iPhone build comes later.

## Prototype

The clickable prototype is live at [chrislysyj.github.io/gymdad-app](https://chrislysyj.github.io/gymdad-app/) and covers every version 1 area with sample content.

| Screen | What it shows |
| --- | --- |
| Sign-up | Jim's portrait and the date-of-birth check; under-16s are turned away, an empty date asks for one, and future dates can't be picked |
| Home | Today's workout pick, Latest on TikTok and Instagram cards, dad joke of the day, swipeable meal prep and machine how-to rows, saved items, Jim's latest answer, and a Meet Jim card with the poster and social links |
| Jim's latest | TikTok and Instagram tabs. TikTok shows Jim's live feed (profile, counts and newest videos) through TikTok's creator embed. Instagram shows his latest reels through Instagram's post embed. Each loads only when its tab is first opened |
| Library | Exercises, workouts and recipes as photo cards, with search and save for later |
| Recipe page | Calories plus protein, carbs and fat per serving as a ring and bars; a servings button that scales the ingredients; method steps |
| Workout page | Jim's tip and the moves with sets and reps; Start workout lets users tick off each set (not saved) |
| Exercise page | A placeholder for Jim's clip (TikTok embed or upload) and how-to steps |
| Ask Jim | Post a question; the simulated scan holds flagged posts; Helpful votes on threads |
| Jim's corner | Post to the library with an optional TikTok link; a box to paste Instagram links into the feed; the flag queue to approve or remove posts |

It is a single web page with no build step. The food and exercise photos are Unsplash stock, and all recipes, macros and workouts are samples, not Jim's advice.

## Feedback and fixes

Bugs and change requests go in as GitHub issues on [chrislysyj/gymdad-app](https://github.com/chrislysyj/gymdad-app/issues). Tagging @claude in an issue starts Claude in GitHub, which replies in the thread and opens a pull request; nothing goes live until Chris merges it. Only Chris's account can trigger it, because the repo is public.

The @claude setup is in place but not working yet: Claude rejected the saved token (401 invalid token), so a fresh one needs saving as the CLAUDE_CODE_OAUTH_TOKEN repo secret. Until then, fixes are made in Claude Code and pushed straight to the site.

| Date | Fix | Issue |
| --- | --- | --- |
| 1 Dec 2026 | TikTok and Instagram buttons in the Meet Jim card centred under the poster, with shorter labels so both fit on one line on iPhone | [#2](https://github.com/chrislysyj/gymdad-app/issues/2) |
| 1 Dec 2026 | Date of birth picker no longer jumps or resets while picking; an empty date asks for one, and future dates can't be picked | [#1](https://github.com/chrislysyj/gymdad-app/issues/1) |

## Open questions and risks

- [ ] **Monetisation:** what sits behind the paid tier, and at what price? Jim is not yet sure how to build this.
- [ ] **TikTok:** showing Jim's feed works today. The prototype uses TikTok's official creator embed, which updates by itself when he posts, with no uploads. Filing new videos into the library with one tap needs TikTok's developer API: Jim approves access once, TikTok reviews the app, and a small server keeps the connection fresh. Still to decide: build that for version 1, or later?
- [ ] **Instagram:** Instagram has no feed embed and blocks other sites from showing a profile, so the prototype embeds Jim's latest reels one by one; each new post needs its link pasted in Jim's corner. Fully automatic needs Instagram's developer API (a Creator or Business account, Meta review and a small server) or a paid feed service. Which, and when?
- [ ] **Workout tracking:** how do users link into Jim's workouts and log against them?
- [ ] **Recipes:** how do users save or download recipes, insights and images?
- [ ] **Content supply:** who produces and uploads the exercise, workout and recipe content, and how often?
- [ ] **Qualifications:** does Jim hold any coaching or nutrition qualifications? This affects what advice and coaching the app can offer.
- [ ] **Moderation load:** who covers the flag queue, and how quickly are flagged posts reviewed?
- [ ] **Age check:** a date of birth is easy to fake. At what point would stronger verification be added?
- [ ] **Regulation:** check what UK online safety and children's data rules require for a public forum that includes 16 and 17 year olds, before launch.
- [ ] **Logo file:** Chris to get a clean export of the approved EST. 2026 logo, without the APPROVED stamp.
- [ ] **Photos and image rights:** replace the Unsplash stock with Jim's own photos and clips before launch, and confirm the rights to all brand imagery.
- [ ] **Website:** Jim's poster promotes www.gymdadjim.com. Should the app link to it?
- [ ] **Workout preview in version 1:** keep set-by-set ticking (not saved) in version 1, or hold it for the tracking phase?
- [ ] **Public prototype:** the prototype site and repo are public and include Jim's images. Is Jim happy with that, or should they move somewhere private?
- [ ] **@claude token:** Chris to save a fresh Claude token as the CLAUDE_CODE_OAUTH_TOKEN repo secret, revoke the first one, then test @claude on issue #3.
- [x] **Branding:** Chris to share Jim's logo and colours.
