# =============================================================================
# Stage 1 — Builder
# Installs dependencies into an isolated prefix so only the needed artifacts
# are copied to the final image.
# =============================================================================
FROM python:3.12-slim AS builder

# Keeps Python from buffering stdout/stderr and from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /install

# Copy only the dependency manifest first to leverage layer caching
COPY requirements.txt .

# Install all dependencies into a separate prefix for easy copying
RUN pip install --upgrade pip \
 && pip install --prefix=/runtime --no-cache-dir -r requirements.txt


# =============================================================================
# Stage 2 — Runtime
# Minimal image that only contains the application and its installed packages.
# =============================================================================
FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    # Prepend the custom install prefix so packages are discoverable
    PYTHONPATH="/runtime/lib/python3.12/site-packages"

# Create a non-root user for security
RUN addgroup --system appgroup \
 && adduser --system --ingroup appgroup --no-create-home appuser

WORKDIR /app

# Pull in only the installed packages from the builder stage
COPY --from=builder /runtime /runtime

# Copy application source
COPY . .

# Drop to non-root user
USER appuser

EXPOSE 8000

# Use exec form so uvicorn receives OS signals directly (graceful shutdown)
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
