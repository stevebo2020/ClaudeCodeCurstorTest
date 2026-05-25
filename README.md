# My First Web App

A tiny web app built with **Python** and **Flask**. You type your name to get a greeting, and click a button to increment a counter.

## Project layout

```
first-web-app/
├── app.py              # Python code — runs the web server
├── requirements.txt    # Python packages to install
├── templates/
│   └── index.html      # HTML the browser shows
└── static/
    └── style.css       # Colors, fonts, layout
```

## Run it locally

### 1. Open a terminal in this folder

In Cursor: **Terminal → New Terminal** (it should already be in `first-web-app`).

### 2. Create a virtual environment (one-time)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies (one-time)

```bash
pip install -r requirements.txt
```

### 4. Start the server

```bash
python app.py
```

You should see something like:

```
 * Running on http://127.0.0.1:5000
```

### 5. Open in your browser

Visit: **http://127.0.0.1:5000**

To stop the server, press `Ctrl+C` in the terminal.

## Try changing something

- Edit `templates/index.html` — change the heading text, save, refresh the browser.
- Edit `static/style.css` — change `background` on `body` to a color you like.
- Edit `app.py` — change the greeting message in the template.

With `debug=True`, Flask reloads when you save files.

## What you learned

| Piece | Role |
|-------|------|
| **Flask** | Python library that handles HTTP requests and serves pages |
| **Route** | URL path (`/`) mapped to a function in `app.py` |
| **Template** | HTML with placeholders like `{{ name }}` filled in by Python |
| **Static files** | CSS (and later images/JS) served as-is |

## Next steps (when you're ready)

- Add a second page (e.g. `/about`)
- Store the counter in a file so it survives restarts
- Deploy for free on [Render](https://render.com) or [PythonAnywhere](https://www.pythonanywhere.com)
