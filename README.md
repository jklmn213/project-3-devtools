# COMP 484 Project 3 - Chrome DevTools, Part One

This Project 3 copy of the Giga Pet site demonstrates Chrome DevTools console logging, browser diagnostics, console filtering, and JavaScript debugging.

## Project 2 preservation

This repository is a separate copy. The original Project 2 repository was not modified.

## DevTools Lab controls

- **Run console demonstrations** creates info, log, warning, error, table, group, and `%c` custom messages.
- **Trigger 404 network error** requests a missing JSON file.
- **Trigger TypeError** attempts to read a property from `null`.
- **Trigger performance violation** runs a deliberately long click handler.
- **Run debugging example** exposes variables for a Sources-panel breakpoint.

The intentional TypeError and long task are temporary demonstration controls. They do not affect the original Giga Pet functionality.

## Required screenshots

Capture screenshots in Chrome with DevTools open for every item in `assets/SCREENSHOT-CHECKLIST.md`, then place the images in `screenshots/` and update the PDF in `assets/`.

## Live site

After enabling GitHub Pages, replace the URL below with your repository's actual Pages URL and submit that URL through Canvas:

**[Open the Giga Pet site](https://YOUR-GITHUB-USERNAME.github.io/comp484-project2/)**

## Features

- Treat increases Buddy's happiness and weight.
- Play increases happiness, decreases weight, and uses energy.
- Exercise decreases weight and energy.
- Rest restores energy and increases happiness.
- Weight, happiness, and energy are prevented from dropping below zero.
- Buddy displays a message after every action.

## Unique jQuery methods

The two methods selected for this project are not listed as already used or claimed in the provided sign-up sheet:

- [`on()`](https://api.jquery.com/on/) - handles the pet button events.
- [`html()`](https://api.jquery.com/html/) - displays Buddy's response message.

## Running locally

Open `index.html` in a browser. An internet connection is needed for the jQuery CDN script.

## GitHub Pages setup

1. Upload the project files to your GitHub repository.
2. Go to **Settings > Pages**.
3. Under **Build and deployment**, select **Deploy from a branch**, choose `main`, and select `/ (root)`.
4. Save, wait for GitHub Pages to publish, then update the live-site link above if your username or repository name differs.
