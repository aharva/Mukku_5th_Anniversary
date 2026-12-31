# Five Years of Us — 5th Anniversary Surprise for Mukku ❤️

A cinematic, mobile-first, interactive romantic anniversary experience built with **Python**, **Streamlit**, and custom **HTML/CSS/JavaScript** animations.

## Project Structure

```text
Mukku_5th_Anniversary/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── assets/
    ├── first_photo.jpg       # Scene 3: Our very first photograph together
    ├── first_page.jpg        # Scene 4: 10 Memories (first_page.jpg .. tenth_page.jpg)
    ├── second_page.jpg
    ├── ...
    ├── tenth_page.jpg
    ├── final_kiss.jpg        # Scene 7: Final surprise reveal (only loaded in Scene 7)
    └── romantic_music.mp3    # Optional background music track
```

## Customizing Captions, Letters & Music

Open `app.py` and edit the `# EASY CONFIGURATION SECTION` at the top of the file:
- `TEN_MEMORIES_CAPTIONS` — Personalise captions for `first_page.jpg` to `tenth_page.jpg`.
- `TEN_THINGS_I_LOVE` — Edit the 10 flip-card messages.
- `LOVE_LETTERS` — Add or edit sealed love letters.
- `QUIZ_QUESTIONS` — Customise the gossip game questions and responses.
- Replace `assets/romantic_music.mp3` with any `.mp3` track (or add `assets/first_photo.jpg` if not yet placed).

## Run Locally

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Start the app:
   ```bash
   streamlit run app.py
   ```
3. Open the local URL shown in your terminal (usually `http://localhost:8501`).

## Upload to GitHub

1. Create a new **private** repository on GitHub (recommended since it contains personal photos).
2. In your project folder, run:
   ```bash
   git init
   git add .
   git commit -m "Five Years of Us — 5th Anniversary Surprise"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<your-repo-name>.git
   git push -u origin main
   ```

## Deploy on Streamlit Community Cloud (Free)

1. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
2. Click **Create app** -> **Yup, I have an app**.
3. Select your repository, branch (`main`), and main file path (`app.py`).
4. Click **Deploy!**
5. Once live, share the generated `https://*.streamlit.app` URL with Mukku! ❤️
