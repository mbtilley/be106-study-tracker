# Planned API

The user-owned core resource is a study session. A user logs the language,
date, duration, activity and optional notes, then views or manages their own
practice history.

| Method and path | Access | Success | Errors |
| --- | --- | --- | --- |
| POST /auth/register | Public | 201 | 400, 409 |
| POST /auth/login | Public | 200 | 400, 401 |
| GET /auth/profile | Authenticated | 200 | 401, 404 |
| GET /study-sessions | Authenticated, own records | 200 | 401 |
| POST /study-sessions | Authenticated | 201 | 400, 401 |
| GET /study-sessions/{id} | Owner | 200 | 401, 403, 404 |
| PATCH /study-sessions/{id} | Owner | 200 | 400, 401, 403, 404 |
| DELETE /study-sessions/{id} | Owner | 204 | 401, 403, 404 |

These routes are the planned contract for later course units.
