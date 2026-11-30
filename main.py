from config import setup, load_config
from api import TicketForgeAPI
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def show_success(message):
    console.print(f"[bold green]✓ {message}[/bold green]")


def show_error(message):
    console.print(f"[bold red]✗ {message}[/bold red]")


def get_api():
    """Load configuration and initialize the API client."""

    config = load_config()
    return TicketForgeAPI(config)


def create_ticket(api):
    print("\n=== Create New Ticket ===")

    title = input("Title: ").strip()
    description = input("Description: ").strip()

    if not title:
        show_error("Title cannot be empty.")
        return

    dependencies = input(
        "Depends on which tickets? Enter references separated by commas (or press Enter to skip): "
    ).strip()

    depends_on = (
        [ref.strip() for ref in dependencies.split(",") if ref.strip()]
        if dependencies
        else None
    )

    result = api.create_ticket(
        title=title, description=description, depends_on=depends_on
    )

    ticket = result["workitem"]

    show_success("Ticket created successfully!")
    print(f"Reference: {ticket['ref']}")
    print(f"Title: {ticket['title']}")
    print(f"Status: {ticket['stage']}")

    if depends_on:
        print(f"Depends on: {', '.join(depends_on)}")


def list_tickets(api):
    console.print("\n[bold cyan]My Tickets[/bold cyan]")

    result = api.list_tickets(limit=50)
    tickets = result.get("workitems", [])

    if not tickets:
        console.print("[yellow]No tickets found.[/yellow]")
        return []

    table = Table(title="Your Tickets", show_lines=True)
    table.add_column("#", style="dim", justify="right")
    table.add_column("Reference", style="cyan")
    table.add_column("Title", style="bold")
    table.add_column("Description", max_width=45)
    table.add_column("Status", style="green")

    for index, ticket in enumerate(tickets, start=1):
        table.add_row(
            str(index),
            ticket.get("ref", ""),
            ticket.get("title", ""),
            ticket.get("description", ""),
            ticket.get("stage", "unknown"),
        )

    console.print(table)

    pagination = result.get("pagination", {})
    if pagination.get("hasMore"):
        console.print("[yellow]More tickets are available.[/yellow]")

    return tickets


def update_ticket(api):
    console.print("\n[bold cyan]Update Ticket[/bold cyan]")

    tickets = list_tickets(api)

    if not tickets:
        return

    choice = input("\nSelect ticket number to update: ").strip()

    if not choice.isdigit():
        show_error("Invalid selection.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(tickets):
        show_error("Ticket number does not exist.")
        return

    ticket = tickets[index]

    console.print(f"\nUpdating [cyan]{ticket['ref']}[/cyan]")
    console.print("Press Enter to keep the current value.")

    title = input(f"Title [{ticket['title']}]: ").strip()
    description = input(f"Description [{ticket.get('description', '')}]: ").strip()

    stage_options = {
        "Open": "open",
        "In Progress": "in_progress",
        "Review": "review",
        "Closed": "closed",
    }

    reverse_stage_options = {value: name for name, value in stage_options.items()}

    current_stage = ticket.get("stage", "open")

    console.print("\nAvailable stages:")

    for index, stage_name in enumerate(stage_options, start=1):
        console.print(f"{index}. {stage_name}")

    current_stage_name = reverse_stage_options.get(current_stage, current_stage)

    while True:
        stage_choice = input(f"Stage [{current_stage_name}]: ").strip()

        if not stage_choice:
            stage = current_stage
            break

        if stage_choice.isdigit() and 1 <= int(stage_choice) <= len(stage_options):
            stage_name = list(stage_options.keys())[int(stage_choice) - 1]
            stage = stage_options[stage_name]
            break

        show_error("Invalid selection. Please choose 1-4.")

    title = title or ticket["title"]
    description = description or ticket.get("description", "")

    result = api.update_ticket(
        ref=ticket["ref"], title=title, description=description, stage=stage
    )

    updated = result["workitem"]

    show_success("Ticket updated successfully!")
    console.print(f"Reference: {updated['ref']}")
    console.print(f"Title: {updated['title']}")
    console.print(f"Status: {updated['stage']}")


def main():
    print("\n================================")
    print("       TICKETFORGE CLI")
    print("================================")

    while True:
        print("\n1. Setup / Configure")
        print("2. Create Ticket")
        print("3. List My Tickets")
        print("4. Update Ticket")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        try:
            if choice == "1":
                setup()

            elif choice == "2":
                api = get_api()
                create_ticket(api)

            elif choice == "3":
                api = get_api()
                list_tickets(api)

            elif choice == "4":
                api = get_api()
                update_ticket(api)

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid option. Please choose 1-5.")

        except (RuntimeError, FileNotFoundError, KeyError, ValueError) as error:
            show_error(str(error))


if __name__ == "__main__":
    main()
