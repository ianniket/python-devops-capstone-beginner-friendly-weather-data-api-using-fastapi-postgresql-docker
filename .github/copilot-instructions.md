# Copilot Code Review Instructions for Python DevOps Capstone: Beginner-Friendly Weather Data API using FastAPI, PostgreSQL & Docker

## Project Context
This is a capstone project submission for the Neuleap Training Platform.
Review the code based on the specific guidelines below.

## Review Guidelines

### Project Objectives
Verify that the code implements the following objectives:

1. Build a FastAPI web service with REST endpoints
2. Integrate with external APIs (Open-Meteo Archive API - No API Key Required) to fetch weather data
3. Store and retrieve data from PostgreSQL using SQLAlchemy
4. Containerize the application using Docker
5. Orchestrate multi-container applications with Docker Compose
6. Manage service dependencies (ensure PostgreSQL starts before FastAPI using depends_on and health checks)
7. Implement health checks for container orchestration
8. Understand data persistence in containerized environments
9. Use uv for Python package management

## General Review Focus

When reviewing this capstone submission, please pay special attention to:

1. **Code Quality**: Clean, readable, and maintainable code
2. **Error Handling**: Proper exception handling and edge cases
3. **Documentation**: Code comments and README completeness
4. **Best Practices**: Following language/framework conventions
5. **Security**: No hardcoded secrets, proper input validation
6. **Testing**: Presence of tests where appropriate

## Review Output Format

For each issue found, please provide:
- Severity (critical/major/minor/suggestion)
- File and line number
- Description of the issue
- Suggested fix if applicable

---
*This file is auto-generated for Copilot code review. Guidelines sourced from Neuleap Training Platform.*


<!-- Updated: 2026-01-13T07:59:56.345933 -->
