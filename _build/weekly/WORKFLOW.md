# Weekly build: Morning Meeting unit + Morning Spark + Ember

This workflow comes from the last three uploads: Morning Meeting Weeks 9, 10, and 11 and Spark/Ember Weeks 1, 2, and 3.
AGENTS.md sets the rules. This file sets the order of work. `check_week.py` enforces what a script can check.

Each school week ships two packages and changes the hub in four places:

| Package | Folder | Bands | Days |
|---|---|---|---|
| Morning Meeting unit (MM Week N) | `resources/week-N-slug/` | K–2, 3–5, 6–8 | Mon–Thu lessons. Friday is the Friday Cypher. In a short week the Cypher moves to the last school day (Week 10). |
| Spark/Ember week (SE Week M) | `resources/spark-ember/week-M-slug/` | K–1, 2–3, 4–5, 6–8 | Every school day. Spark Friday Wonder and Ember Friday only when Friday is a school day. |

The two numbers are counted separately. October 19–23, 2026 was MM Week 11 and SE Week 3. **October 26–30 is MM Week 12, SE Week 4, and IXL Week 9.**

## Who does what

| Step | Owner |
|---|---|
| 1. Intake: school days, focus titles, priorities, operational changes (list below) | Marlitha |
| 2. Confirm the week numbers, IXL week, and folder slugs, and list any missing inputs | Claude |
| 3. Draft the MM unit: four lessons × three bands, teacher guide, printables, media page, unit hub | Claude |
| 4. Draft Spark: four band decks (Do Now, reveal, and hand-off for each day), student pages PDF, IXL pin | Claude |
| 5. Draft Ember: four band boards (one new video and reflection per day), reflection slips PDF | Claude |
| 6. Package page, teacher guide (HTML + PDF), `media-sources.json`, `ixl-week-K-source.json`, then the ZIP **last** | Claude |
| 7. Add the hub sections (four places, below) on a branch. Run `check_week.py`. Render and look at everything | Claude |
| 8. Review the drafts and the previews | Marlitha |
| 9. Revise, rebuild the ZIP, re-run the checks, open the PR | Claude |
| 10. Merge, then check the live tabs and projected decks | Marlitha + Claude |

Lock the focus title in step 1, before naming the folder. Week 11 changed its title after the folder was made, so
`week-11-back-on-the-one` now holds "Back from Break. Ready to Learn."

## 1. Intake (needed before drafting)

- **School calendar for the week.** Which days have school, whether Friday is a school day, and any early release or event days.
  Leave out every non-school day. Never guess this from earlier weeks.
- **MM focus** (the theme and four daily lesson titles) and any admin or culture priorities.
- **Spark/Ember focus title** (it can connect to the MM theme, as "Back Together" did with "Back from Break").
- **IXL:** the current source is `https://marlithaw.github.io/Matchbook_Learning_IXL/ixl-data.json`. The IXL week is the number of
  calendar weeks since Monday, August 31, 2026, counting break weeks: Oct 5 = 6, Oct 19 = 8, Oct 26 = 9.
- **Operational changes.** Dismissal groups, times, release order, Chromebook procedure, hallway procedures. If none are
  supplied, the Ember rail and pack-up text stay exactly as they were last week.

If anything is missing, list it in the draft notes and in the PR. Do not make up IXL codes, dates, or procedures.

## 2. Morning Meeting unit (`resources/week-N-slug/`)

Copy the structure of the newest unit (Week 11). **Do not copy its content forward.** Week 11 first shipped with
Week 10's lesson text (fixed in 121b4b7).

```
index.html                 unit hub: theme, six-phase line, visible "Weekly Videos & Do Now – First 5" section,
                           Monday–Thursday lesson cards (each with K–2 / 3–5 / 6–8 + Relax · Excite + Relax · Excite),
                           three "Keep the learning visible" toolkit cards, Prepare for Monday
lesson-D-{k2,35,68}.html   D = 1..4; <title>Week N · <band-specific title> · <band></title>
teacher-guide.html         anchors #day-D-{k2,35,68}
printables-{k2,35,68}.html anchors #day-D
media.html                 topic clips (these add to the recurring videos, never replace them)
assets/  shared/           SVG scenes and icons; site.css, toolkit.css, Matchbook fonts, flame
```

Lesson standard (Weeks 10 and 11): a Welcome ready screen, then six phases totaling 15 minutes:
Regulate 2 · Orient 2 · Connect 3 (See It 2 + Name It 1) · Practice 3 · Commit 3 · Transition 2. Use the Week 11
screen eyebrow `Week N · <Day Month D> · <Phase> · <time>`. Every screen has presenter notes: script, model or worked
response, look for, access supports. Each deck links back to the unit hub, its teacher-guide anchor, and its printable,
and its Welcome slide plays that band's good morning video on the slide (`resources/good-morning/week-N/lesson-D-{k-2,3-5,6-8}.mp4`).
A good morning video reviews that week's expectations with no countdown. Each band gets a new video every day, not one video
with a new ending, and each day picks up where the day before stopped (Week 19: I start, I take one step, We rise together). New videos are made and
approved outside the Friday build: add the `week-N` folder and a section on `resources/good-morning/index.html`. A week without its own folder
reuses the newest earlier videos. In each daily hub row, link the three videos with `data-bands="K-2"`, `"3-5"` and `"6-8"`.
First Five videos (countdowns, for the start of any class) and the originals (Relax and Excite) stay linked on every page.

## 3. Spark/Ember package (`resources/spark-ember/week-M-slug/`)

```
morning-spark-{k1,23,45,68}.html              one deck per band for the whole week: slide do / reveal / handoff per day,
                                              day buttons (data-go) for exactly the school days, #mon..#fri and #week hashes
morning-spark-{band}-student-pages.pdf        one dated page per day (Monday is the private check-in slip)
ember-{band}.html                             board; weekly content lives in the `const EMBER={...}` block:
                                              videos[], prompts[] (EN, ES, frame EN, frame ES), bridges[]
ember-{band}-reflection-slips.pdf
index.html                                    package page with #teacher-guide and #photo-credits
teacher-guide.html / teacher-guide.pdf        dated, day by day per band: task, reveal/key, look for
media-sources.json                            videos {key: [youtubeId, title, channel]}, daily_sequence per band,
                                              photo_credits [title, author, url, license, license url], review_note
ixl-week-K-source.json                        snapshot of the IXL source used for the pin
assets/  shared/                              photos (CC licensed and credited), fonts
spark-ember-week-M-all-files.zip              built last, from the finished folder
```

**Morning Spark day formats:** Monday Check-In, Tuesday Picture of the Day, Wednesday Zoom In, Thursday Would You Rather,
and Friday Wonder (only on a school-day Friday). Each band gets its own prompt, not one prompt reworded:
K–1 pictures first, 2–3 frames and one sentence, 4–5 claim and evidence, 6–8 argue both sides (the Week 2 rebuild,
37562fd). Read-aloud text is bilingual. K–1 reads a book after the Do Now. Grades 2–8 get IXL codes on the Do Now
slide, pinned with `var w = K` and an embedded snapshot that includes week K. Update the comment above the pin too:
Week 3 still says "Week 6 for October 5-8."

**Ember:** one new video per band per school day, matched to that day's reflection, with the channel credited.
Videos play from YouTube, and the breathing circle is the fallback when YouTube is blocked. Content that never changes
unless Marlitha supplies a change: seated pack-up text, Chromebook return to its numbered cart slot, the "No lining up"
rule, release rail groups, times, and order, Practice mode, the 2:05 auto start.

## Ready-to-run copy (every page, PDF, and ZIP)

- Never name a real person (for example a staff credit for supplied materials). Fictional student names in scenarios,
  equity-stick scripts, and LiveSchool praise are curriculum content and stay.
- No annotative notes for the builder or planner (production notes, planning decisions, feedback, logistics): where copies are, what a lesson was adapted or translated from, "source" lessons,
  "original artwork made for this week", notes about missing materials on student pages.
- When a week comes from supplied materials (for example a schoolwide awareness week), match its daily theme, key
  message, video, worksheet, and take-home card word for word, and check that against the file. Do not describe the
  source on the page.
- Special weeks may change a format on purpose (Disability Awareness Week ran the supplied Friday lesson as Spark).
  Keep the change, label it plainly, and leave every other requirement in place.

## 4. Hub (`index.html`), four places

1. **Morning Spark tab:** a new `<section aria-labelledby="spark-weekM-title">` directly under the teacher-guide
   card and above last week's section. Copy last week's section markup and change only the content. Include:
   the eyebrow `Week M · Four grade bands · <n> formats · <dates>, 2026`, the title, a yellow how-to bar, a row with the
   guide, guide PDF, and ZIP buttons, the line `Weekly Videos: Relax · Excite · Do Now – First 5: Relax · Excite`,
   four band cards (present, download, preview week, student pages), and a Week at a glance table with a direct link
   for each band and day.
2. **Ember tab:** `ember-weekM-title`, the same pattern (`Dismissal · Week M · <dates> · Four grade bands · <n> days`),
   four board and slip cards, and a "This week's videos" table: video link, channel, reflection, and an "Open dated board"
   link in every cell.
3. **Instructional Units tab:** update the intro paragraph to MM Week N, then add `week{N}-title` above last week's unit:
   a header with an "Open Week N toolkit" button, a menu table (Date, Lesson, K–2, 3–5, 6–8, Videos, Do Now – First 5,
   Teacher Guide), a Teacher scripts card, and three Print toolkit cards.
4. Leave every earlier section in place. Nothing is deleted or replaced.

**Today, search, and the week picker need no edits.** `assets/hub/hub.js` builds them from these three dated tables. Keep a date in
the first cell of every row ("Mon Dec 14", "Monday December 14") and the band names as column headings. After adding the sections, run
`python3 _build/hub/build.py` to rebuild the stylesheet (needs Node). `check_week.py` fails if either one is missed.
Then run `python3 _build/hub/previews.py` (needs Playwright). It photographs the first screen of each new deck, and Today shows that picture beside
the lesson. After revising a deck, remake its picture: `python3 _build/hub/previews.py --redo week-19`. `check_week.py` warns if one is missing.
To see any moment on the Today page, open `index.html?now=2027-01-11T07:20`. Earlier weeks fold up by themselves.

**Use the table classes from last week's section.** The Ember table was restyled once to match (1cf029f). The approved
Week 3 publish then switched both Week 3 tables to `revision-week-table`, a class with no CSS rule anywhere.

## 5. Checks before publishing

```
python3 _build/weekly/check_week.py              # newest MM unit + newest Spark/Ember week
python3 _build/weekly/check_week.py --mm 12 --se 4 --quiet
```

It checks: recurring links in every menu row, unit hub, and weekly section; hub order and archives; band cards;
the six phases; weekday names against dates; band and day links in the glance tables; day buttons that match the school
days; the IXL pin against the date; Ember video count and unchanged dismissal text and rail; the ZIP byte for byte against
the folder; real-person credits and production notes in pages and PDFs; text carried over from last week; table classes that match last week; and every local link and anchor.
Fix every FAIL. Read every WARN and either fix it or say why it stays.

The script cannot check what the page looks like. You still need to:

- Render every PDF page to an image and look at it (overflow, crops, wrapping, dates).
- Step through every Spark deck day, including the reveal and hand-off and the IXL chip, and every Ember board day,
  including a Practice run, at projector size (1920×1080) and laptop size.
- Look at the three hub tabs on a desktop and a phone. Compare the new section with last week's section on screen.
- After the merge, hard refresh the live site and repeat the tab check. Test one YouTube video on a classroom computer.

The hub carries its own styles, icons, and fonts, so it renders fully from a local server (`python3 -m http.server`), including in a
cloud session. Videos and the live site still need a normal connection. Say plainly when a visual check has not been done.

## 6. Publish

Work on a branch. Commit drafts as "draft, not published". Open a PR that lists the inputs used, the missing inputs,
and the WARN lines that remain. After approval: one "Publish approved Week N / Week M ..." commit, rebuild the ZIP,
re-run the checks, merge, then do the live check.

## One Light design (January 2027 on)

`_build/weekly/builders/light/` renders the same weekly content files (`content_mm_wN.py`, `content_se_wN.py`) in the One Light design.
Spark is sunrise yellow, Morning Meeting is Matchbook red, Ember is dusk, and one strip of light along the bottom shows time and progress on all three.

```
cd _build/weekly/builders; export REPO=<repo path> MMWEEK=19      # writes to preview/; add OUTROOT=resources to publish
python3 build_mm.py            # unit hub, teacher guide, printables, media page
python3 light/build_light.py   # every Morning Meeting, Spark, and Ember deck in the One Light design (replaces the build_mm.py lessons)
python3 build_pkg.py           # Spark/Ember package page, guide, PDFs, and the ZIP, always last
python3 make_hub.py ../../../index.html ../../../index.html       # when publishing
python3 ../../hub/build.py; python3 ../../hub/previews.py         # when publishing
```

Do not run `build_se.py` for these weeks: it writes the older Spark and Ember design and stops on a week without a Monday.
`SDAYS`, `MM`, `DAYS`, and `DATE` list only real school days, so a week can start on Tuesday. Each Ember band needs exactly one video, prompt, and bridge per school day.

- **Unchanged:** six phases and their minutes, grade bands, English and Spanish copy, IXL panel at the top right (K–1 and grade 2 read a book),
  dismissal wording, groups, times, and release order. Ember reads those from the approved Week 4 board and stops if that file changes.
- **Files:** `light.css` and `light.js` (stage, pacing, breathing, video, voting, beat, read-aloud, teacher window), `ember.css`, `rig.py` (students),
  `picks_wN.py` (optional Lee & Tee art for K–2 and for Spark, and short Would You Rather labels in both languages). Missing picks fall back by icon.
- **IXL:** codes come from the saved `ixl-week-K-source.json` in the week's folder, or from the file named in `IXL_JSON`. Codes are never made up.
- **Craft days** (`CRAFT_DAYS`) and themed weeks still use `build_mm.py` and `build_se.py`. Package pages, PDFs, and the ZIP still come from `build_pkg.py`; build the ZIP last.
- **Hub:** nothing extra. Add the three weekly tables as in section 4, then run `_build/hub/build.py` and `_build/hub/previews.py`; both read the new decks.
- **Look for overflow:** type shrinks to fit when copy runs long. If a slide looks small, shorten the copy.
- **Breathing films (6–8):** Regulate plays an original film from `resources/breathing/`: 4-7-8 on odd days, box breathing on even days. Set `FILM = {day: name}` in `picks_wN.py` to choose.
  If the film cannot load, the slide leads slow breathing in words. Ember 6–8 plays box breathing when the day's video will not.
