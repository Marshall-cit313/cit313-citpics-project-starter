# Team Name: Customer Name's Photo Site (built on CITPics)

**Team members:** names here
**Customer:** name, organization, and how to reach them
**Course:** CIT 313 Web Programming II, Spring 2027

## How to run

### In GitHub Codespaces (class default)

Open your repo on GitHub, then **Code > Codespaces > Create codespace on main**. It opens VS Code in your browser with everything installed. Flask is installed for you the first time.

1. Menu **Terminal > Run Task... > Run Flask** (or type `python3 -m flask --app app run --debug --port 3000`). The first run creates the database from `schema.sql`.
2. The site opens in a new tab. If it doesn't, open the **Ports** tab and click the globe icon next to port 3000.
3. Admin login: admin@citpics.com / adminofPics
4. To start the database over from `schema.sql`: stop Flask (Ctrl+C), then **Terminal > Run Task... > Reset Database**. This deletes every user, photo and comment.
5. To look at the data: `python3 -m flask --app app sql "SELECT * FROM user"` in a terminal.

### On your own computer (optional)

```
python -m venv venv
venv\Scripts\Activate.ps1        # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug --port 3000
```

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
