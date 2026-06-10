# WanderSquad — Travel Buddy Finder System

A full-featured Django web application that helps travel enthusiasts discover and join travel groups, connect with fellow adventurers, and coordinate trips via group chat.

---

## Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| Frontend  | HTML5, CSS3 (custom design system), Vanilla JS |
| Backend   | Python 3.10+, Django 4.2           |
| Database  | MySQL 8.0                           |
| ORM       | Django ORM (via mysqlclient)        |
| Auth      | Django's built-in auth (custom User)|
| Media     | Pillow (image uploads)              |

---

## Features

### User Module
- Register with full profile (name, email, travel style, bio, avatar)
- Login / logout with email-based authentication
- Edit profile at any time

### Group Discovery
- Browse all travel groups with card view
- Search groups by name or destination
- Filter by travel type (Adventure, Trekking, Beach, Wildlife, etc.)

### Group Management
- Create groups with cover image, dates, member limit
- Set group as **Public** or **Private**
- Edit group details (owner only)

### Membership & Access Control
| Action | Public Group | Private Group |
|--------|-------------|---------------|
| View details | ✅ Anyone | ✅ Anyone |
| View chat | ✅ Anyone | ❌ Members only |
| Post chat | ✅ Members | ✅ Members |
| Join | ✅ Instant | 📬 Requires approval |

### Owner Controls (Private Groups)
- View all pending join requests
- **Approve** / **Reject** / **Block** members
- Unblock a previously blocked member

### Chat
- Real-time-style group chat (page refresh)
- Public groups: anyone can read, members can post
- Private groups: approved members + owner only

---

## Project Structure

```
wandersquad/
├── manage.py
├── requirements.txt
├── .env.example
├── database/
│   └── schema.sql              # SQL schema reference
├── static/
│   ├── css/main.css            # Full design system
│   └── js/main.js              # Frontend interactions
├── templates/
│   ├── base.html               # Layout + navbar
│   ├── users/
│   │   ├── login.html
│   │   ├── register.html
│   │   ├── dashboard.html
│   │   └── profile.html
│   └── groups/
│       ├── group_list.html     # Explore / search
│       ├── group_detail.html   # Chat, members, requests
│       ├── group_form.html     # Create / edit
│       ├── my_groups.html
│       └── partials/
│           └── group_card.html
├── wandersquad/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── apps/
    ├── users/                  # Custom User model, auth
    ├── groups/                 # TravelGroup, GroupMembership
    └── chat/                   # ChatMessage
```

---

## Setup & Run

### 1. Prerequisites
- Python 3.10+
- MySQL 8.0 running locally
- pip

### 2. Clone & virtual environment
```bash
cd wandersquad
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure environment
```bash
cp .env.example .env
# Edit .env with your MySQL root password
```

### 4. Create database
```bash
mysql -u root -p -e "CREATE DATABASE wandersquad_db CHARACTER SET utf8mb4;"
```

### 5. Run Django migrations
```bash
python manage.py makemigrations users groups chat
python manage.py migrate
```

### 6. Create superuser (optional, for /admin)
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```

Open **http://127.0.0.1:8000** in your browser.

---

## URL Map

| URL                          | View                         |
|------------------------------|------------------------------|
| /register/                   | User registration            |
| /login/                      | Login                        |
| /dashboard/                  | User dashboard               |
| /profile/                    | Edit profile                 |
| /groups/                     | Explore / search groups      |
| /groups/create/              | Create new group             |
| /groups/my/                  | My owned & joined groups     |
| /groups/\<id\>/              | Group detail + chat          |
| /groups/\<id\>/edit/         | Edit group (owner only)      |
| /groups/\<id\>/join/         | Request to join              |
| /groups/\<id\>/member/\<uid\>/manage/ | Approve/reject/block |
| /chat/\<id\>/post/           | Post a chat message          |
| /admin/                      | Django admin panel           |

---

## Adding Features

**New travel type**: Add to `GROUP_TYPES` in `apps/groups/models.py` and add a CSS gradient in `--grad-<type>` in `static/css/main.css`.

**Email notifications**: Install `django-anymail` and hook into the `GroupMembership` save signal.

**Real-time chat**: Replace the form-based chat with Django Channels + WebSockets.
