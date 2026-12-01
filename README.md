# Gym Dad app prototype

A clickable prototype of **Gym Dad**, a companion app for Jim ([@gymdad_jim](https://www.tiktok.com/@gymdad_jim)): a library of his exercises, workouts and recipes, plus a moderated place to ask him questions.

**Try it:** https://chrislysyj.github.io/gymdad-app/

Designed for iPhone first; it also resizes for a Mac screen.

## What's in it

- Simple 16+ date-of-birth check at sign-up
- Home: today's workout pick, Latest on TikTok, dad joke of the day, meal prep and machine how-to carousels
- Latest on TikTok: Jim's live feed via TikTok's official creator embed, so new posts appear without uploading anything (loaded only when opened)
- Library: exercises, workouts and recipes with search; recipes show macros and scale by servings; workouts can be ticked off set by set (preview only, nothing is saved)
- Ask Jim: public Q&A forum with a simulated automatic flagging scan
- Jim's corner: posting to the library and a moderator flag queue

## Notes

- This is a prototype, not an App Store app. Everything resets when you reload.
- Workouts, recipes, macros and the food/exercise photos are **sample content** (photos from [Unsplash](https://unsplash.com)), not Jim's real advice.
- One self-contained `index.html` with no build step. It needs an internet connection for Google Fonts and the Unsplash photos.
- Try another accent colour with `?accent=FFB020`.
