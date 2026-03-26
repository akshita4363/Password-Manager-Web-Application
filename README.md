# 🔐 Password Manager

A secure, web-based password manager built with Flask. Generate strong passwords, store them encrypted, and export your vault — all from a clean browser interface.

---

## ✨ Features

- **User Authentication** — Register and log in with bcrypt-hashed passwords
- **Password Generation** — Customize length, strength (weak / medium / strong), uppercase count, symbol count, and optional custom words
- **Label Support** — Tag each password with a website or app name, with autofill suggestions
- **Encrypted Storage** — All passwords are encrypted at rest using Fernet symmetric encryption
- **Password History** — View, manage, and delete previously generated passwords
- **CSV Export** — Download your password vault as a CSV file (ID, Label, Password)
- **Session Management** — Secure login sessions with logout support

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python, Flask |
| Database | SQLite |
| Encryption | `cryptography` (Fernet) |
| Password Hashing | `bcrypt` |
| Frontend | HTML, Jinja2 Templates |
| Export | `pandas` |

---

## 📁 Project Structure

```
password-manager/
│
├── app1.py              # Main Flask application & routes
├── database1.py         # SQLite database setup & queries
├── encryption1.py       # Fernet encryption/decryption logic
│
├── templates/           # HTML templates (Jinja2)
│   ├── login.html
│   ├── signup.html
│   └── dashboard.html
│
├── passwords.db         # SQLite database (auto-created, gitignored)
├── secret.key           # Encryption key (auto-created, gitignored)
├── passwords.csv        # Exported CSV (gitignored)
│
├── .env                 # Environment variables (gitignored)
├── .gitignore
└── requirements.txt
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/password-manager.git
cd password-manager
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
SECRET_KEY=your_super_secret_flask_key
```

> ⚠️ Never commit your `.env` file or `secret.key` to version control.

### 5. Run the application

```bash
python app1.py
```

Visit `http://127.0.0.1:5000` in your browser.

---

## 📦 Requirements

```
flask
python-dotenv
bcrypt
cryptography
pandas
```

Install all at once:

```bash
pip install flask python-dotenv bcrypt cryptography pandas
```

---

## 🔒 Security Notes

- User passwords are hashed with **bcrypt** before storage — they are never stored in plain text.
- Generated passwords are encrypted using **Fernet** (AES-128-CBC) before being saved to the database.
- The encryption key (`secret.key`) is auto-generated on first run and persisted locally — **back it up** and never share it.
- The `.env`, `secret.key`, `passwords.db`, and `passwords.csv` files are all excluded from version control via `.gitignore`.

---

## 🚀 Usage

1. **Sign up** for a new account at `/signup`
2. **Log in** at the home page
3. On the **dashboard**, configure your password options (length, strength, custom word, label)
4. Click **Generate** to create and auto-save a password
5. View your **history**, copy passwords, or delete entries
6. Click **Export** to download your vault as a CSV file
7. **Logout** when done

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
