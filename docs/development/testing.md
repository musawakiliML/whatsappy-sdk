# Testing and contributing

From the repository root:

```bash
poetry install --with dev
poetry run pytest
poetry run pytest --cov=src/whatsappy --cov-report=term-missing
```

Existing test modules cover configuration, exceptions, HTTP client behavior and the messages resource. The text-message tests use HTTPX MockTransport to inspect request payloads and simulate API responses, including malformed responses. They do not require live credentials for their mocked requests.

Run the quality checks used by CI:

```bash
poetry run ruff check .
poetry run ruff format --check .
poetry run mypy src
poetry run mkdocs build --strict
```

Preview documentation using `poetry run mkdocs serve`.

## Adding a feature

1. Define the public method and validation rules.
2. Implement the smallest useful behavior.
3. Add tests for a successful request, invalid inputs, API errors and unexpected responses where relevant.
4. Add a guide example and update the API reference.
5. Record the change in the changelog.
6. Run local checks, then submit a pull request.

Perform manual integration tests using authorized recipients and your own Meta app; never commit credentials, secrets or personal message data.

See the repository's [contribution guide](https://github.com/musawakiliML/whatsappy-sdk/blob/main/CONTRIBUTING.md).
