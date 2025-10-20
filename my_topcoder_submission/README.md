# Topcoder AI Challenge: The Unstructured Data Sanitizer API

## Submission Package Overview

This is a **Hard difficulty** coding challenge designed for the Topcoder AI Problem Writing Challenge. The problem tests competitors' ability to build robust data extraction APIs that handle messy, real-world unstructured text.

---

## 📦 Package Structure

```
my_topcoder_submission/
├── Dockerfile                    # Multi-stage production build configuration
├── ProblemStatement.md           # Complete competitor-facing instructions
├── README.md                     # This file
└── project_files/                # Starter code for competitors
    ├── __init__.py               # Python package marker
    ├── pyproject.toml            # Project dependencies
    ├── models.py                 # Pydantic data model (given to competitors)
    ├── main.py                   # FastAPI stub (competitors implement this)
    └── test_main.py              # Comprehensive test suite (the "challenge")
```

---

## 🎯 Challenge Design Philosophy

### The "Trojan Horse" Strategy

**What Competitors See:** A simple API endpoint that extracts user data from text.

**What They Actually Face:** A ruthless test suite that validates:
- ✅ Clean, perfect inputs (baseline)
- ✅ Messy conversational text with typos and filler words
- ✅ Missing required fields (must return 400 errors)
- ✅ Invalid data (e.g., `user_level: 0`, invalid emails)
- ✅ Completely irrelevant text (weather forecasts, etc.)
- ✅ Edge cases (partial data, multiple users)

### Why This is "Hard" Difficulty

- **Lazy "vibe coding" prompts WILL FAIL** (e.g., "extract the data from this text")
- **Requires advanced AI prompt engineering** with explicit edge case handling
- **Demands deterministic, production-ready code** with proper error handling
- **Tests real-world robustness**, not toy examples

---

## 🛠️ Technical Specifications

### Technology Stack

- **Language:** Python 3.10+
- **Web Framework:** FastAPI (modern, async, high-performance)
- **Validation:** Pydantic v2 (strict data modeling with EmailStr, Field constraints)
- **Testing:** Pytest (industry-standard test framework)
- **Containerization:** Docker (multi-stage build for production optimization)

### Data Model (SanitizedUser)

```python
class SanitizedUser(BaseModel):
    user_id: str                      # Required
    user_name: str                    # Required
    email: EmailStr                   # Required, RFC 5322 validated
    is_active: bool = False           # Optional, defaults to False
    user_level: int = Field(..., ge=1)  # Required, must be >= 1
```

### API Endpoint Specification

**Route:** `POST /sanitize`

**Request:**
```json
{
  "raw_text": "hey the user id is usr_123 and their name is John Doe..."
}
```

**Success Response (200):**
```json
{
  "user_id": "usr_123",
  "user_name": "John Doe",
  "email": "john@example.com",
  "is_active": true,
  "user_level": 5
}
```

**Error Response (400):**
```json
{
  "detail": "Validation error message here"
}
```

---

## 🧪 Test Suite Breakdown

### Test Cases (6 Total)

1. **`test_perfect_input`**: Clean, structured text → expect 200 OK
2. **`test_messy_but_complete_input`**: Conversational text with typos → expect 200 OK
3. **`test_missing_email`**: Missing required field → expect 400 error
4. **`test_invalid_user_level`**: `user_level: 0` → expect 400 error
5. **`test_completely_irrelevant_input`**: Weather text → expect 400 error
6. **`test_id_and_name_only`**: Partial data without email → expect 400 error

### Running Tests

```bash
cd project_files
pytest test_main.py -v
```

---

## 🐳 Docker Build Strategy

### Multi-Stage Build Architecture

**Stage 1: Builder (python:3.10)**
- Full image with build tools
- Creates virtual environment
- Installs all dependencies from `pyproject.toml`

**Stage 2: Runtime (python:3.10-slim)**
- Minimal slim image (~60% smaller)
- Copies only the compiled venv (no build tools)
- Includes application files
- Runs pytest on container start

### Building and Running

```bash
# Build the Docker image
docker build -t data-sanitizer-challenge .

# Run tests in container
docker run data-sanitizer-challenge
```

**Benefits:**
- ✅ Smaller final image size
- ✅ Improved security (reduced attack surface)
- ✅ Professional-grade containerization
- ✅ Automatic test validation

---

## 💡 Solution Approach Hints

### What WON'T Work

❌ Generic prompts: "Extract user data from text"  
❌ Simple regex without validation  
❌ Keyword-only matching  
❌ No error handling  
❌ Assuming clean, structured input

### What WILL Work

✅ **Explicit regex patterns** for each field with multiple variations  
✅ **Pydantic model validation** to catch invalid emails, levels, etc.  
✅ **Try-except blocks** around model instantiation  
✅ **HTTPException** with proper 400 status codes  
✅ **Case-insensitive, flexible extraction** logic  
✅ **Careful reading of the test suite** to understand all edge cases

---

## 📊 Evaluation Criteria

Submissions will be judged on:

1. **Correctness** (40%): All 6 tests must pass
2. **Robustness** (30%): Handles messy, real-world inputs gracefully
3. **Error Handling** (15%): Returns meaningful error messages
4. **Code Quality** (15%): Clean, maintainable, professional code

---

## 🚀 Competitive Advantages

### Why This Submission Stands Out

1. **Novel Problem Type**: Not a typical CRUD API or algorithm challenge
2. **Real-World Relevance**: Actual business need (sanitizing support tickets, logs, etc.)
3. **AI Engineering Test**: Specifically designed to test prompt engineering mastery
4. **Clear Pass/Fail**: No ambiguity—tests either pass or they don't
5. **Professional Presentation**: Multi-stage Docker, modern Python packaging, comprehensive docs

### Strategic Differentiation

| Most Topcoder Submissions | This Submission |
|---------------------------|-----------------|
| Simple function challenges | Production API with validation |
| Algorithmic puzzles | Real-world data engineering |
| Clean input assumptions | Adversarial, messy inputs |
| Basic test coverage | Ruthless edge case testing |
| Standard Dockerfile | Multi-stage production build |

---

## 📝 Files Explained

### For Competitors

- **`ProblemStatement.md`**: Complete instructions and specifications
- **`models.py`**: Pre-defined Pydantic model (DO NOT MODIFY)
- **`main.py`**: Starter code with empty endpoint (MUST IMPLEMENT)
- **`test_main.py`**: Test suite to validate solution (READ CAREFULLY)
- **`pyproject.toml`**: Dependencies already configured

### For Judges

- **`Dockerfile`**: Shows advanced containerization knowledge
- **`README.md`**: Demonstrates thorough planning and professionalism
- Complete package ready for immediate deployment on Topcoder platform

---

## 🎓 Educational Value

### Skills This Challenge Teaches

- Parsing unstructured text with regex
- Pydantic model validation and error handling
- FastAPI endpoint implementation
- Production-ready error responses
- Test-driven development
- Edge case consideration
- AI-assisted code generation with precise prompts

---

## ⚖️ License & Usage

This challenge package is submitted to the Topcoder AI Problem Writing Challenge.

**Author:** Harish Kumar S P
**Difficulty:** Hard  
**Category:** API Development, Data Engineering, AI Prompt Engineering  
**Estimated Completion Time:** 1-2 hours for advanced developers

---

## 📞 Support

For questions about this challenge submission, please refer to the Topcoder challenge forum or contact the submission author.

**Good luck to all competitors!** 🚀
