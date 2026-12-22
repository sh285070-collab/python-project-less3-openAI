# OpenAI Chat API

פרויקט המבוסס על FastAPI, המאפשר שליחת הודעות למודלים של OpenAI וקבלת תשובות.

## דרישות מקדימות
- Python
- uv
- מפתח API של OpenAI

## התקנה והגדרה

1. יש לשכפל את המאגר:
   ```bash
    git clone https://github.com/sh285070-collab/python-project-less3-openAI.git
   ```

2. להיכנס לתיקיית הפרויקט:
   ```bash
    cd python-project-less3-openAI
      ```

3. להתקין את התלויות:
   ```bash
   uv sync
   ```

4. ליצור קובץ בשם `.env` על בסיס `env.example` ולהכניס אליו את מפתח ה־API האישי.

## הפעלת השרת

```bash
uv run fastapi dev main.py
```

לאחר הפעלת השרת ניתן להיכנס לתיעוד ולבדיקת הבקשות בכתובת:

http://127.0.0.1:8000/docs

## נקודות קצה

### GET /models
מחזירה את רשימת המודלים הנתמכים.

### POST /chat
מקבלת בקשת JSON עם שני שדות:
- `model` – שם המודל.
- `message` – ההודעה שנשלחת למודל.

השרת מחזיר את התשובה שהתקבלה מ־OpenAI.

כל בקשה עצמאית ואינה שומרת היסטוריית שיחה.