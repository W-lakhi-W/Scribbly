# Scribbly

Scribbly is a full-stack blogging application for discovering posts and publishing stories. It pairs a responsive React interface with a Django REST API, JWT authentication, and persistent PostgreSQL storage in production.

**Live application:** [scribbly-zeta.vercel.app](https://scribbly-zeta.vercel.app)

**Backend API:** [scribbly-backend.vercel.app](https://scribbly-backend.vercel.app)

## Features

- Browse published blog posts and read individual posts.
- Register and sign in with JWT-based authentication.
- Create, edit, and delete your own posts.
- Manage your posts from a private dashboard.
- Write posts with a rich-text editor.
- Use a local SQLite database for development and PostgreSQL in production.

## Screenshots

| Landing page | Explore blogs |
| --- | --- |
| ![Scribbly landing page](./screenshots/landing_page.png) | ![Blog list](./screenshots/home_page.png) |

| Dashboard | Create a blog |
| --- | --- |
| ![Author dashboard](./screenshots/user_blogs.png) | ![Blog editor](./screenshots/create_blog.png) |

## Technology

- **Frontend:** React, Vite, React Router, Axios, Tailwind CSS, Tiptap
- **Backend:** Python, Django, Django REST Framework, Simple JWT
- **Development database:** SQLite
- **Production database:** PostgreSQL (Neon)
- **Hosting:** Vercel

## Repository layout

```text
Scribbly/
├── front_design/       # React and Vite frontend
├── myproject/          # Django REST API
│   ├── myapp/           # API views, serializers, and models
│   ├── myproject/       # Django project settings and URL configuration
│   ├── manage.py
│   └── requirements.txt
└── screenshots/
```

## Run locally

You will need Node.js with npm and Python 3.12 or later.

### 1. Start the Django API

In a terminal:

```bash
cd myproject
python -m venv .venv
```

Activate the virtual environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

Install dependencies, create the local database schema, and start the API:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The API is available at `http://127.0.0.1:8000`. By default, local development uses the SQLite database at `myproject/db.sqlite3`.

### 2. Start the frontend

Open a second terminal:

```bash
cd front_design
npm install
npm run dev
```

Open the Vite URL printed in the terminal (normally `http://localhost:5173`). In development, the frontend defaults to the local Django API at `http://127.0.0.1:8000`.

To use a different API URL, set `VITE_API_BASE_URL` in `front_design/.env.local`:

```dotenv
VITE_API_BASE_URL=http://127.0.0.1:8000
```

The variable is embedded in the frontend bundle and must not contain secrets.

## API overview

All endpoints are prefixed with `/api/`.

| Method | Endpoint | Access | Description |
| --- | --- | --- | --- |
| `POST` | `/api/register/` | Public | Create an account |
| `POST` | `/api/login/` | Public | Sign in and receive JWT tokens |
| `POST` | `/api/token/refresh/` | Public | Refresh an access token |
| `GET` | `/api/blogs/` | Public | List blog posts |
| `POST` | `/api/blogs/` | Authenticated | Create a blog post |
| `GET` | `/api/blogs/{id}/` | Public | Read a blog post |
| `PUT`, `PATCH`, `DELETE` | `/api/blogs/{id}/` | Post owner | Update or delete a blog post |
| `GET` | `/api/dashboard/blogs/` | Authenticated | List the signed-in user's posts |

For authenticated requests, send the access token in the `Authorization` header:

```http
Authorization: Bearer <access-token>
```

## Production deployment

The frontend and backend are deployed as separate Vercel projects. The frontend’s Production environment needs:

```text
VITE_API_BASE_URL=https://scribbly-backend.vercel.app
```

Configure these backend variables in the Vercel project settings:

- `DATABASE_URL` — PostgreSQL connection URL.
- `DJANGO_SECRET_KEY` — a private, randomly generated Django secret.
- `CORS_ALLOWED_ORIGINS` — comma-separated trusted frontend origins, including `https://scribbly-zeta.vercel.app`.

Keep database credentials and Django secrets in Vercel environment variables; never commit them to the repository. Apply schema changes with Django migrations when deploying backend changes.

Production uses a separate PostgreSQL database and does not include records from the local SQLite database. New production users should register through the live application.

## Tests and build

Run the backend tests from `myproject/`:

```bash
python manage.py test
```

Build the frontend from `front_design/`:

```bash
npm run build
```

## License

No license is currently included in this repository.
