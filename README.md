# WikiLite

A simple Wikipedia-like online encyclopedia built with **Django** and **Markdown**.  
This project allows users to browse, search, create, edit, and view random encyclopedia entries stored as Markdown files and rendered as HTML.

---

## 🚀 Features

- 📄 View encyclopedia entries
- 🔍 Search entries (exact and partial match)
- ➕ Create new entries using Markdown
- ✏️ Edit existing entries
- 🎲 Visit a random entry
- 🔄 Automatic Markdown to HTML conversion

---

## 🛠️ Tech Stack

- Python 3
- Django
- markdown2
- HTML / CSS

---

## 📁 Project Structure

wiki/
│
├── encyclopedia/
│ ├── templates/
│ │ └── encyclopedia/
│ ├── urls.py
│ ├── views.py
│ ├── util.py
│
├── entries/
│ └── *.md
│
├── wiki/
│ ├── settings.py
│ └── urls.py
│
├── manage.py
└── README.md


## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/wikilite.git
cd wikilite

---
### 2. Install dependencies
pip install django markdown2

### 3. Run the development server
python manage.py runserver

### Open your browser and navigate to:
http://127.0.0.1:8000/

📝 Markdown Support

Entries are written in Markdown and support:

*Headings
*Bold text
*Links
*Lists
*Paragraphs

development.
🎯 Usage
* Click an entry from the homepage to view it

* Use the search bar to find specific entries

* Create new pages from the sidebar

* Edit existing pages directly from their entry view

* Discover content using the random page option