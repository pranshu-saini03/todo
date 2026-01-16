# API Reference — todo_list

This document describes the backend endpoints, what the frontend must send, and what the backend returns (current server-side-rendered behavior). It is written for the current code in `app.py`.

**Auth**: session cookie stored by Flask (`session`). All requests that require authentication expect the browser to send the session cookie.

**Content type**: endpoints expect HTML form submissions (`application/x-www-form-urlencoded`).

**Notes for the frontend team**:
- The app currently returns rendered HTML pages and redirects (not JSON). If you need a JS single-page frontend, request JSON endpoints from the backend (see "Recommended JSON alternative").

**Endpoints**

- **`GET /`**: Login page
  - Purpose: Show login form.
  - Request: none.
  - Response: `login.html` (HTML). Frontend action: render login form; normal browser navigation handles this.

- **`POST /login`**: Authenticate user
  - Purpose: Log a user in.
  - Request (form fields): `username` (string), `password` (string)
  - Response: On success, redirect to `/dashboard` and sets session cookie. On failure, returns plain text `Invalid username or password` (HTTP 200).
  - Frontend requirements: submit form via POST; if using JS `fetch`, follow redirects or handle response; store/allow cookies.
  - Example (form POST):
    - Fields: `username`, `password`

- **`GET /dashboard`**: Show user's todos
  - Purpose: Render `index.html` with the user's todos.
  - Request: requires authenticated session cookie.
  - Response: `index.html` with template variable `todos` (list of DB rows). The template expects each todo to include at least: `id`, `task`, `user_id`, `completed`.
  - Frontend requirements: display `todos` from rendered HTML. If using a JS client, backend must be adapted to return JSON.

- **`POST /todo`**: Create / Update / Patch / Delete todo
  - Purpose: All CRUD actions are multiplexed on this route using an optional `_method` form field.
  - Request: form-encoded with one of these behaviors:
    - Create (no `_method`): fields: `task` (string) — creates a todo for current user.
    - Update (`_method=PUT`): fields: `_method=PUT`, `id` (int), `task` (string), `completed` (string 'true'/'false'). Updates task text and completed flag.
    - Mark completed (`_method=PATCH`): fields: `_method=PATCH`, `id` (int). Sets `completed`=true.
    - Delete (`_method=DELETE`): fields: `_method=DELETE`, `id` (int). Deletes the todo for the user.
  - Response: always redirects to `/dashboard` (HTTP 302 via Flask's `redirect`).
  - Frontend requirements: send correct form fields and allow redirects or handle the redirect manually. Ensure CSRF protections if you add them.
  - Example (create): form with `task`

- **`POST /logout`**: Logout
  - Purpose: Clear session and redirect to `/`.
  - Request: none required; just POST (browser will send cookies).
  - Response: redirect to `/`.


**Data shapes (as used by the backend)**
- `users` table (used in `login`): at minimum `id`, `username`, `password`.
- `todos` table: used fields are `id`, `task`, `user_id`, `completed`.


**Errors and status handling**
- Login failure returns plain text `Invalid username or password` (HTTP 200) — frontend should handle this string.
- Routes redirect to pages on success; no JSON error objects are returned.


**Recommended JSON API (if frontend is SPA / JS-heavy)**
If the frontend team prefers JSON endpoints, add parallel endpoints returning JSON instead of rendered HTML. Example sketches:

- `POST /api/login` → returns `{ "ok": true, "user_id": 42 }` or `{ "ok": false, "error": "Invalid credentials" }`
- `GET /api/todos` → returns `{ "todos": [{"id":1,"task":"...","completed":false}] }`
- `POST /api/todos` → returns created todo JSON
- `PUT /api/todos/:id` → returns updated todo JSON
- `DELETE /api/todos/:id` → returns `{ "ok": true }`

If you want, I can add `docs/examples.md` with ready-to-copy `fetch` examples and create a Postman collection.
