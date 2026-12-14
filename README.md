# Team Name: Customer Name's Photo Site (built on CITPics)

**Team members:** names here
**Customer:** name, organization, and how to reach them
**Course:** CIT 313 Web Programming II, Spring 2027

## How to run

Work in VS Code on your own computer. If you haven't yet, do the one-time **Week 1 Computer Setup** in Blackboard (VS Code, Python, Git). Then in VS Code use **File > Open Folder** and open this repo's folder (the one you cloned from GitHub).

1. The first time only: **Terminal > Run Task... > Install Flask** (or `py -m pip install -r requirements.txt` on Windows, `python3 -m pip install -r requirements.txt` on a Mac).
2. Menu **Terminal > Run Task... > Run Flask** (or `py -m flask --app app run --debug --port 3000` on Windows, `python3 -m flask --app app run --debug --port 3000` on a Mac). Leave that terminal open.
3. Open http://localhost:3000 in your browser. Refresh it to see your edits. Press Ctrl+C in the terminal to stop the server.
4. The first run creates the database from `schema.sql`. Admin login: admin@citpics.com / adminofPics
5. To look at the data: `py -m flask --app app sql "SELECT * FROM user"` (Mac: `python3 -m flask ...`) in a second terminal.
6. To start the database over: stop Flask (Ctrl+C), then **Terminal > Run Task... > Reset Database**. This deletes every user, photo and comment.
7. Teammates: each of you clones the team repo and runs it on your own computer. Pull (**Sync Changes**) before you start work and push when you finish.

## Customer features

| # | Feature the customer asked for | Where it is (routes/templates) | Status |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |

## Database changes

(Tables or columns you added to schema.sql, and why.)

## Who did what

(Each member's main contributions. Must match the commit history.)

## Sources

(Websites, plugins, images, videos and AI tools used, and what for.)

## Submitting

In the Source Control panel, write a commit message, **Commit**, then **Sync Changes** (or `git add .`, `git commit -m "message"`, `git push`). Your last push before the deadline is what gets graded.
