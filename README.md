# 🎓 AutoClass Helper

<div align="center">

![Python Version](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

**An automation tool for students and teachers**

Organize tasks, reminders, and study files from one place, integrating with Notion and Google Drive.

[Features](#-features) •
[Installation](#-installation) •
[Usage](#-usage) •
[Configuration](#-configuration) •
[Contributing](#-contributing)

</div>

---

## 📋 Description

**AutoClass Helper** is a command-line tool designed to automate academic task management. It allows students and teachers to:

- 📝 Manage tasks and reminders from Notion
- 📁 Organize study files in Google Drive
- ⏰ Schedule automatic reminders
- 📊 Visualize pending task progress
- 🔔 Receive notifications for upcoming tasks

## ✨ Features

### Version 1.0

- ✅ **Notion Integration**: Connect with your Notion database to manage tasks
- ✅ **Google Drive Integration**: Access and organize study files
- ✅ **Reminder System**: Schedule automatic notifications
- ✅ **Complete Logging**: Record all executed actions
- ✅ **Friendly Interface**: Interactive console menu with colors
- ✅ **Flexible Configuration**: Use environment variables to customize

## 🛠️ Technologies Used

- **Python 3.10+**: Main language
- **Notion API**: For task and database management
- **Google Drive API**: For file management
- **Schedule**: For scheduled tasks
- **Colorama**: For colorful console interface
- **Python-dotenv**: For secure credential management

## 📦 Installation

### Prerequisites

- Python 3.10 or higher
- Notion account (optional)
- Google account (optional)

### Steps

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/autoclass-helper.git
cd autoclass-helper
```

2. **Create a virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```bash
pip install -r requirements.txt
```

4. **Configure environment variables**

```bash
cp .env.example .env
```

Edit the `.env` file with your credentials:

```env
NOTION_API_KEY=your_notion_token
NOTION_DATABASE_ID=your_database_id
GOOGLE_DRIVE_FOLDER_ID=your_folder_id
```

## 🚀 Usage

### Run the application

```bash
python main.py
```

### Main Menu

```
╔════════════════════════════════════════╗
║      🎓 AUTOCLASS HELPER v1.0         ║
╚════════════════════════════════════════╝

1. 📝 View Notion tasks
2. 📁 View Google Drive files
3. ➕ Add new task
4. ⏰ Configure reminders
5. 📊 View statistics
6. 🔄 Sync all
7. ❌ Exit

Choose an option:
```

## ⚙️ Configuration

### Configure Notion API

1. Go to [Notion Developers](https://www.notion.so/my-integrations)
2. Create a new integration
3. Copy the integration token
4. Share your database with the integration
5. Copy the database ID

### Configure Google Drive API

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable the Google Drive API
4. Create OAuth 2.0 credentials
5. Download the `credentials.json` file and place it in the project root

## 📁 Project Structure

```
autoclass_helper/
├── main.py                 # Main entry point
├── modules/
│   ├── __init__.py
│   ├── notion_api.py      # Notion API management
│   ├── google_drive_api.py # Google Drive API management
│   └── scheduler.py       # Reminder system
├── data/                   # Local data and cache
├── utils/
│   ├── __init__.py
│   └── helpers.py         # Helper functions
├── requirements.txt        # Project dependencies
├── .env.example           # Environment variables template
├── .gitignore             # Files ignored by Git
└── README.md              # This file
```

## 📝 Usage Examples

### List pending tasks

```python
from modules.notion_api import NotionAPI

notion = NotionAPI()
tasks = notion.get_pending_tasks()
for task in tasks:
    print(f"- {task['title']} (Due: {task['due_date']})")
```

### Schedule a reminder

```python
from modules.scheduler import TaskScheduler

scheduler = TaskScheduler()
scheduler.add_reminder("09:00", "Review daily tasks")
scheduler.start()
```

## 🤝 Contributing

Contributions are welcome. For major changes:

1. Fork the project
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License. See the `LICENSE` file for more details.

## 👤 Author

**Rubén García**

- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your profile](https://linkedin.com/in/yourprofile)

## 🙏 Acknowledgments

- Notion for their excellent API
- Google for the Drive API
- The Python community for the libraries used

---

<div align="center">

**⭐ If this project was useful to you, consider giving it a star ⭐**

Made with ❤️ by Rubén García

</div>
