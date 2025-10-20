# Multi-stage Dockerfile for Data Sanitizer API
# This build strategy separates the build environment from the runtime environment
# for a smaller, more secure final image.
# ============================================
# Stage 1: Builder - Install Dependencies
# ============================================
FROM python:3.10 as builder

# Set working directory for dependency installation
WORKDIR /install

# Copy dependency specification from project_files
COPY project_files/pyproject.toml .

# Create virtual environment and install dependencies
# This keeps dependencies isolated and makes them easy to copy
RUN python -m venv /install/venv && \
    /install/venv/bin/pip install --upgrade pip && \
    /install/venv/bin/pip install -e ".[dev]"

# ============================================
# Stage 2: Runtime - Slim Final Image
# ============================================
FROM python:3.10-slim

# Copy the virtual environment from builder stage
# This includes all installed dependencies without build tools
COPY --from=builder /install/venv /install/venv

# Set working directory for the application
WORKDIR /app

# Copy application files from project_files directory
COPY project_files/models.py .
COPY project_files/main.py .
COPY project_files/test_main.py .

# Add virtual environment to PATH so installed packages are available
ENV PATH="/install/venv/bin:$PATH"

# Run the test suite
# This validates the implementation when the container runs
CMD ["pytest", "test_main.py", "-v"]
