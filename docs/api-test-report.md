# API Test Report

## Manual tests (Swagger UI, POST /quiz)

| Test | Body | Expected | Actual |
|---|---|---|---|
| Valid | topic "Diodes", num_questions 3 | 200, 3 questions | 200, 3 questions |
| Invalid | topic "Diodes", num_questions 50 | 422 | 422: Input should be less than or equal to 10 |

![Valid request](quiz-valid.png)
![Invalid request](quiz-invalid.png)

## Automated tests (pytest): 6 passed

| Endpoint | Test | Expected |
|---|---|---|
| GET /health | Status check | 200 with status, version, timestamp |
| POST /chat | Valid message | 200 with answer |
| POST /chat | Blank message | 422 |
| POST /quiz | 3 questions | 200 with 3 questions |
| POST /quiz | 50 questions | 422 |
| POST /summarise | 2 bullets | 200 with bullet_count 2 |

## Validation rules (invalid input returns 422)

- message: 1 to 2000 characters
- topic: 2 to 100 characters
- num_questions: 1 to 10
- text: 20 to 10000 characters
- max_bullets: 1 to 10