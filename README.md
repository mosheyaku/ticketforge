# TicketForge CLI

A Python command-line application for managing tickets through the TicketForge REST API.

## Features

- **Setup:** Configure API credentials through an interactive setup process.
- **Create Tickets:** Create tickets with a title and description.
- **List Tickets:** Retrieve and display tickets in a formatted terminal table.
- **Update Tickets:** Modify ticket titles, descriptions, and statuses.
- **Authentication:** HTTP Basic Authentication.
- **Error Handling:** Handle HTTP errors and connection failures.
- **Terminal UI:** Colorful and readable terminal output using Rich.
- Support for ticket dependencies, allowing users to link tickets to one or more existing tickets.

## Technologies

- Python 3
- Requests – HTTP communication with the REST API.
- Rich – Terminal formatting and tables.
- Pytest – Automated unit testing.

## Project Structure

```text
ticketforge/
├── api.py
├── config.py
├── main.py
├── requirements.txt
└── tests/
    └── test_api.py
```

- `main.py` – CLI menu and user interaction.
- `api.py` – TicketForge API client.
- `config.py` – Configuration setup and loading.
- `tests/` – Automated tests for API operations.

## Installation

Clone the repository:

```bash
git clone https://github.com/mosheyaku/ticketforge.git
cd ticketforge
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Run the application:

```bash
python main.py
```

Select the Setup option and enter your TicketForge username and password.

Credentials are stored locally in `config.json`. Password input is hidden in the terminal.

**Security:** Do not commit `config.json` or share your credentials.

## Usage

Start the application:

```bash
python main.py
```

The interactive menu provides the following operations:

1. Setup – Configure your credentials.
2. Create Ticket – Create a new ticket.
3. List Tickets – Display your tickets.
4. Update Ticket – Select and update an existing ticket.
5. Exit – Close the application.

## Testing

Run the automated tests:

```bash
python -m pytest -q
```

The tests use mocked HTTP responses to verify ticket creation, listing, and updating without making real API requests.

## Assumptions and Limitations

- The application uses the TicketForge API endpoints discovered by inspecting browser network requests.
- Ticket status values are sent using the API's expected values: `open`, `in_progress`, `review`, and `closed`.
- Ticket listing currently requests up to 50 tickets per API call. Full pagination navigation is not implemented.
- Credentials are stored locally in `config.json`. The file should be excluded from version control.

## AI Disclosure

AI tools were used as development assistance for implementation guidance, debugging, test creation, and documentation.

The code was reviewed and tested during development.
