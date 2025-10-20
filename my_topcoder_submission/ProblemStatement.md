# The Unstructured Data Sanitizer API

**Difficulty:** Hard  
**Technology:** Python (FastAPI)  
**Time Limit:** 2 hours

---

## Problem Overview

In modern data pipelines, information often arrives in unstructured formats—support tickets, chat logs, emails, or voice transcriptions. Your task is to build a **robust API endpoint** that can intelligently parse messy, real-world text and extract structured user data with strict validation.

This is not a simple "extract and return" task. Your solution must handle conversational language, typos, missing data, and invalid inputs while maintaining **deterministic and reliable** behavior.

---

## Challenge Description

You are provided with a partially implemented FastAPI application in `main.py`. Your task is to **replace the logic** in the `/sanitize` endpoint to create a production-ready data sanitization service.

### Endpoint Specification

**Route:** `POST /sanitize`

**Request Body:**
```json
{
  "raw_text": "string containing unstructured user data"
}
```

**Success Response (200 OK):**
```json
{
  "user_id": "usr_123",
  "user_name": "John Doe",
  "email": "john.doe@example.com",
  "is_active": true,
  "user_level": 3
}
```

**Error Response (400 Bad Request):**
```json
{
  "detail": "Clear error message explaining what went wrong"
}
```

---

## Requirements

### 1. Data Extraction

Your endpoint must parse the `raw_text` field and extract the following information to construct a `SanitizedUser` object (defined in `models.py`):

- **`user_id`** (string, required): A unique user identifier
- **`user_name`** (string, required): The user's full name
- **`email`** (string, required): A valid email address (must pass RFC 5322 validation)
- **`is_active`** (boolean, defaults to `false` if not specified)
- **`user_level`** (integer, required): Must be greater than or equal to 1

### 2. Handling Messy Input

The `raw_text` will **not** be clean or structured. It may contain:

- Conversational language and filler words (e.g., "hey, so the user is...")
- Typos and grammatical errors
- Irrelevant information mixed with valid data
- Informal phrasing (e.g., "their email is probably john@example.com")

**Your solution must reliably extract the correct data despite these challenges.**

### 3. Validation and Error Handling

Your endpoint **must** return a `400 Bad Request` status in the following scenarios:

- Any **required field** is missing from the extracted data
- The **email** is not in a valid format
- The **`user_level`** is less than 1 (e.g., 0 or negative)
- The text contains **no extractable user data** (e.g., completely irrelevant content)

The error response must include a `detail` key with a **clear, descriptive error message** explaining what went wrong.

### 4. Robustness and Determinism

This is a **Hard** difficulty challenge because:

- Simple regex or keyword matching will **not** be sufficient
- Your solution must be **deterministic**—the same input should always produce the same output
- Edge cases and adversarial inputs are intentionally included in the test suite
- A "best guess" approach will fail most test cases

---

## What You're Given

### Files Provided:

1. **`pyproject.toml`**: Project dependencies (FastAPI, Pydantic, Pytest, Uvicorn)
2. **`models.py`**: The `SanitizedUser` Pydantic model with strict validation rules
3. **`main.py`**: A stub FastAPI application with an empty `/sanitize` endpoint (**you must implement this**)
4. **`test_main.py`**: A comprehensive test suite (**read this carefully!**)

### What You Must Do:

- **Implement the logic** in the `/sanitize` endpoint in `main.py`
- Ensure your implementation passes **all tests** in `test_main.py`
- Your solution should be production-ready, not a prototype

---

## Critical Success Factors

### ⚠️ Read the Test Suite Carefully

The test suite in `test_main.py` is your **specification**. It contains:

- Clean, perfect inputs (baseline)
- Messy, conversational inputs with typos
- Missing required fields
- Invalid data (e.g., `user_level: 0`)
- Completely irrelevant text

**Your solution must handle all these scenarios correctly.** Do not assume the input will be well-formatted.

### ⚠️ Use the Pydantic Model

The `SanitizedUser` model in `models.py` already enforces validation rules (email format, `user_level >= 1`, etc.). Use it to your advantage—but remember, you must **first extract** the data before you can validate it.

### ⚠️ Think About Edge Cases

Ask yourself:
- What if the text mentions two users? (Extract only the first one)
- What if a field is mentioned but has no value?
- What if the email looks valid but isn't (e.g., "user@invalid")?
- What if a required field is completely absent?

---

## Evaluation Criteria

Your submission will be evaluated on:

1. **Correctness**: Does your solution pass all test cases in `test_main.py`?
2. **Robustness**: Does it handle messy, real-world inputs gracefully?
3. **Error Handling**: Are error messages clear and informative?
4. **Code Quality**: Is your code clean, readable, and maintainable?

---

## How to Test Your Solution

Run the test suite locally:

```bash
pytest test_main.py -v
```

All tests must pass for your solution to be considered complete.

---

## Tips for Success

1. **Start by understanding the test cases**—they define the exact behavior expected
2. **Don't overthink the parsing logic**—modern tools and techniques can handle unstructured text effectively
3. **Leverage Pydantic's validation**—let the model do the heavy lifting for validation
4. **Test incrementally**—get one test passing at a time
5. **Handle errors gracefully**—return meaningful error messages, not stack traces

---

## Submission

Submit your completed `main.py` file. It should contain a fully functional `/sanitize` endpoint that passes all tests in `test_main.py`.

**Good luck, and may your code be robust and deterministic!**
