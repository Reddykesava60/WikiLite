# WikiLite 📚

A simple Wikipedia-like online encyclopedia built with **Django** and **Markdown**. This project allows users to browse, search, create, edit, and view random encyclopedia entries stored as Markdown files and rendered as HTML.

---

## 🚀 Features

- **📄 View Entries:** Browse all encyclopedia topics from the homepage.
- **🔍 Smart Search:** Exact matches redirect to the entry; partial matches show search results.
- **➕ Create Content:** Add new encyclopedia entries using Markdown.
- **✏️ Edit Entries:** Modify existing pages through a dedicated edit view.
- **🎲 Random Page:** Discover new information by jumping to a random entry.
- **🔄 Markdown Conversion:** Seamlessly converts Markdown text into clean HTML.

---

## 🛠️ Tech Stack

- **Python 3**
- **Django**
- **markdown2**
- **HTML / CSS**

---

## 📁 Project Structure

```text
wiki/
│
├── encyclopedia/        # Main application logic
│   ├── templates/       # HTML templates for the wiki
│   ├── urls.py          # App-level routing
│   ├── views.py         # Views for search, edit, and display
│   └── util.py          # Helper functions for file management
│
├── entries/             # Folder containing .md entry files
│   └── *.md
│
├── wiki/                # Project configuration
│   ├── settings.py
│   └── urls.py
│
├── manage.py            # Django command-line utility
└── README.md
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/wikilite.git
cd wikilite
```

### 2. Install dependencies

```bash
pip install django markdown2
```

### 3. Run the development server

```bash
python manage.py runserver
```

Open your browser and navigate to:

```
http://127.0.0.1:8000/
```

---

## 📝 Markdown Support

The wiki supports standard Markdown syntax. Here is a quick reference:

- **Headings:** `# Heading 1` or `## Heading 2`
- **Bold:** `**Bold Text**`
- **Links:** `[Link Text](https://url.com)`
- **Lists:** `- Item 1` or `1. Item 1`

### Example Entry:

```markdown
# Django

Django is a **Python web framework** for rapid development.
```

---

## 🎯 Usage

- **View:** Click an entry title from the homepage to read it.
- **Search:** Use the sidebar search bar to find specific entries.
- **Create:** Select "Create New Page" to add a new topic.
- **Edit:** Click "Edit" on an entry's page to update its content.
- **Random:** Use the "Random Page" link to explore the wiki.
