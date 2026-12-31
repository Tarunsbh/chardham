# QA report, 31 December 2026

## Passed
- 101 pages built; 3,519 internal links and assets resolve
- 567 WhatsApp links, all to 919555009712
- No duplicate titles or descriptions; one H1 and one canonical per page; structured data parses as JSON
- No horizontal overflow on any page at 360, 768 or 1366 px (Chromium, web fonts blocked)
- Planner builds the WhatsApp message and rejects mismatched traveller counts; mobile menu opens; no JavaScript errors

## Not tested
- External official links (this build environment cannot reach them)
- Real Android, iPhone, Safari or WhatsApp app behaviour
- Email sending (no address is set)
- Page speed scores; Google's rich-results validator

## Before going live
1. Add your email in assets/config.js
2. Submit sitemap.xml in Google Search Console
3. Open each official link once (registration, HeliYatra, temple committee)
4. Check package durations and outlines match what you can sell
5. Have someone who knows the route read the Dham, trek and stay pages; they are written from general knowledge, not on-ground checks
6. Replace illustrations with licensed photos: put photos/<page-name>.jpg beside build.py (for example photos/kedarnath.jpg) and rebuild

## Still open
- Hindi pages and Hindi/Hinglish keyword research; no keyword tool or Search Console data was used
- Real photographs, embedded videos, interactive map tiles
