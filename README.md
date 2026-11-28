# Hunar se Udyam

A Kannada-first voice guide for skilled workers in Karnataka. A tailor, carpenter, mason, electrician or plumber speaks for about 20 seconds. The app tells them which central and Karnataka schemes fit, in what order, which documents they have or are missing, and prints a one-page summary to take to a Common Service Centre (CSC).

Built for the Scaler x Wispr Flow "India Runs on Voice" hackathon, Round 2. **This extends my Round 1 idea.**

## Run with Docker (one command)
```
docker compose up
```
Then open http://localhost:8088 (localhost allows the microphone). No other steps, no keys, no database. Live version: https://xmahaveer.github.io/hunar-se-udyam/

## Install it as an app (Android)
Open the live link in Chrome on your phone, tap **Install app** (or the browser menu, then *Add to Home screen*). It gets a home-screen icon, opens full screen like an app, and works offline after the first visit (speech recognition itself still needs a connection in Chrome).

## Try it
Use Chrome or Edge. Speech recognition needs https or localhost.

- Live: enable GitHub Pages on this repo and open the link.
- Local: run `python -m http.server 8000` in this folder and open http://localhost:8000

Say: "ನಾನು ಟೈಲರ್, ಎಂಟು ವರ್ಷದಿಂದ ಹೊಲಿಯುತ್ತಿದ್ದೇನೆ, ಬ್ಯಾಂಕ್ ಖಾತೆ ಇದೆ". The app then asks the remaining questions (mobile linked to Aadhaar? ration card?) and you can answer by voice or with the big Yes/No buttons.

## What it does
1. Speech to profile: trade, years of experience, age, and which documents the worker has. It understands "no bank account" as a no, picks the first trade mentioned, and reads Kannada digits and number words.
2. Follow-up questions by voice for anything missing, so a worker never faces a form.
3. Real eligibility checks: age limits, a 5-year prior-loan check for PM Vishwakarma, and proof of 90 days' work for the construction board.
4. Ranked schemes with a reason, the documents with a tick or cross, where to apply, a source link, the last-checked date and how well each rule is verified.
5. Honest routing: electricians and plumbers are told PM Vishwakarma does not cover them and are sent to the construction workers' board and loan schemes.
6. Read aloud (needs a Kannada voice on the device) and a printable CSC summary.
7. Rejected application helper: pick the reason, get the next steps and a draft request letter in Kannada or English. It is a fixed template, not AI-generated advice.
8. Kannada and English, switchable at any time. Typing and buttons always work if speech fails. The text box also accepts dictation from any tool, including Wispr Flow.

## Safety
- Nothing is stored or sent anywhere. There is no backend, no login and no analytics.
- If someone says or types an Aadhaar number, a long number or an OTP, the text is thrown away and the user is told why.
- Community category is optional and never stored.
- Every result ends with "confirm at your CSC or Seva Sindhu".
- No auto-submission to government portals.

## Honest limits
- The catalogue has 9 entries checked against government sources on 27 Nov 2026 (see CATALOGUE.md for what is and is not verified). One entry is only a pointer ("ask your corporation"). Each card shows its own verification level. Always confirm at a CSC.
- Parsing uses keyword rules, not a language model, for the 5 trades listed.
- Kannada speech recognition and Kannada voice output depend on the browser and device. Chrome on Android is the most reliable.
- The Kannada text was written with an AI assistant and needs review by a native speaker.
- It cannot make a bank or corporation approve a loan.

## Tests
`python tests/test_app.py` runs the browser checks (parsing, voice flow with a mocked microphone, ranking, eligibility rules, privacy guard, print layout, rejection helper, installable-app manifest, offline mode). Needs Playwright and Chrome; edit the Chrome path at the top of the script if yours differs.


Docker proof and how to verify: see [DOCKER_PROOF.md](DOCKER_PROOF.md).
