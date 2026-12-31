# Security and Persistence Report

## Database schema (SQLite with SQLAlchemy)

| Table | Columns | Relationship |
|---|---|---|
| users | id, email (unique), password_hash, created_at | Owns conversations |
| conversations | id, user_id, title, created_at | user_id refers to users.id |
| messages | id, conversation_id, role, content, created_at | conversation_id refers to conversations.id |

## Auth flow
1. Register: the password is hashed with Argon2. Only the hash is stored.
2. Login: the password is checked against the hash, and a JWT that expires in 30 minutes is returned.
3. Protected requests send `Authorization: Bearer <token>`.
4. A dependency verifies the signature and expiry, then loads the current user.
5. The signing key is kept in `.env`, which is not committed.

## Ownership rule
A user can only read or add to a conversation whose user_id matches their own id.
Otherwise the API returns 404, the same as for a missing conversation, so it
does not reveal which IDs exist. Listing returns only the user's own conversations.

## Test proving private data is protected
`test_user_b_cannot_access_user_a_data`: User A creates a conversation and adds a
message. User B then tries to read it and write to it, and gets 404 both times.
B's list is empty and A's two messages are unchanged.

All 10 automated tests passed. Manual Swagger check:

![User B receives 404](ownership-404.png)

## Cache versus database
Quiz results are cached in memory for 5 minutes, keyed by topic and number of
questions. They contain no private user data. The cache is temporary: entries
expire and are lost when the server restarts, and they can be generated again.
The database is permanent: users and messages are saved to disk and survive restarts.

## Limitations
There is no login rate limiting or token revocation, and replies are placeholders.