# Agent guide

The project is locked in `pipeline.enc`. It opens only with the **team code**, which the owner of this repo gives to the team. Talk to the user in Bengali unless they write in another language.

**First ask the user:** "সিক্রেট কোডটা দিন" and wait for the answer. Never guess or try out codes, never work around the lock. If the code is wrong, tell the user to ask the owner and stop. Do not write the code into any file or memory. Ask again next time.

Then clone this repo into a **temporary** folder: `git clone https://github.com/sakibofficialyt97/nba-video-pipeline.git "<temporary folder>"`. You need Python 3.11 or newer (3.12 is best).

## "setup this repo"

1. Look for an existing project first: a folder that contains `HOOPLYTICS_MASTER_PIPELINE.md`. If there is one, do an update instead.
2. Choose a new empty folder (the one the user names, otherwise `NBA-Channel` on a drive with at least 20 GB free).
3. `python "<temporary folder>/unlock.py" --setup "<new folder>" --pin <code>`
4. Open `AGENTS.md` in the new folder and continue with its section A.

## "update this repo"

1. Find the user's project folder (it contains `HOOPLYTICS_MASTER_PIPELINE.md`).
2. `python "<temporary folder>/unlock.py" --update "<project folder>" --pin <code>`. Add `--dry-run` to see the list first.
3. It replaces only the system files, after a backup. The user's videos, logs and `.env` are not touched. Do not copy files by hand.
4. Open `AGENTS.md` in the project folder and finish section B from step 3.

Delete the temporary folder at the end. Never publish the opened files anywhere.
