# VIBE SNOSER

A dark-themed desktop helper for preparing factual Telegram abuse reports.

## Features
- Username and incident category fields
- Description of the actual incident
- Evidence file selection (files are not uploaded anywhere)
- Generates a report draft and copies it to the clipboard
- Opens Telegram's official FAQ

## Safety
This app does not contact Telegram APIs, send reports, mass-report accounts, or attempt to disable accounts. It only prepares a draft for a person to review and submit through official Telegram channels. Submit only truthful reports supported by evidence.

## Run from source
Requires Python 3.10+ with Tkinter.

    python src/vibe_snoser.py

## Build on Windows
The GitHub Actions workflow builds VibeSnos.exe on each push to main. Download it from the workflow run's Artifacts section.
