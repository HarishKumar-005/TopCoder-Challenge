import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_perfect_input():
    """
    Test Case 1: Clean, structured input with all required fields.
    
    Expected: 200 status code with valid SanitizedUser object.
    """
    payload = {
        "raw_text": "user_id: usr_001, user_name: Alice Smith, email: alice.smith@example.com, is_active: true, user_level: 3"
    }
    
    response = client.post("/sanitize", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == "usr_001"
    assert data["user_name"] == "Alice Smith"
    assert data["email"] == "alice.smith@example.com"
    assert data["is_active"] is True
    assert data["user_level"] == 3


def test_messy_but_complete_input():
    """
    Test Case 2: Messy, conversational text with all required data present.
    
    This tests the robustness of the extraction logic against real-world,
    unstructured input with extra words, typos, and informal language.
    
    Expected: 200 status code with valid SanitizedUser object.
    """
    payload = {
        "raw_text": "hey the user id is usr_123 and their name is definitely John Doe, email: john.doe@example.com. their level is 5 and they are active"
    }
    
    response = client.post("/sanitize", json=payload)
    
    assert response.status_code == 200
    data = response.json()
    assert data["user_id"] == "usr_123"
    assert data["user_name"] == "John Doe"
    assert data["email"] == "john.doe@example.com"
    assert data["is_active"] is True
    assert data["user_level"] == 5


def test_missing_email():
    """
    Test Case 3: Input missing the required email field.
    
    Expected: 400 status code with error message indicating missing email.
    """
    payload = {
        "raw_text": "user_id: usr_456, user_name: Bob Johnson, user_level: 2, is_active: false"
    }
    
    response = client.post("/sanitize", json=payload)
    
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "email" in data["detail"].lower()


def test_invalid_user_level():
    """
    Test Case 4: Input with invalid user_level (0 or negative).
    
    The user_level must be >= 1 according to the SanitizedUser model.
    
    Expected: 400 status code with validation error.
    """
    payload = {
        "raw_text": "user_id: usr_789, user_name: Charlie Brown, email: charlie@example.com, user_level: 0, is_active: true"
    }
    
    response = client.post("/sanitize", json=payload)
    
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    # Check that the error mentions user_level validation failure
    assert "user_level" in data["detail"].lower() or "greater than or equal to 1" in data["detail"].lower()


def test_completely_irrelevant_input():
    """
    Test Case 5: Completely irrelevant text with no user data.
    
    Expected: 400 status code indicating inability to extract valid user data.
    """
    payload = {
        "raw_text": "The weather today is sunny with a high of 75 degrees. Don't forget your sunscreen!"
    }
    
    response = client.post("/sanitize", json=payload)
    
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data


def test_id_and_name_only():
    """
    Test Case 6: Input with only user_id and user_name, missing email.
    
    Since email is a required field in SanitizedUser, this should fail.
    
    Expected: 400 status code with error about missing required fields.
    """
    payload = {
        "raw_text": "user_id: usr_999, user_name: Diana Prince"
    }
    
    response = client.post("/sanitize", json=payload)
    
    assert response.status_code == 400
    data = response.json()
    assert "detail" in data
    assert "email" in data["detail"].lower()
