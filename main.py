
from config import setup, load_config
from api import TicketForgeAPI


def get_api():
    """Load configuration and initialize the API client."""

    config = load_config()
    return TicketForgeAPI(config)


def create_ticket(api):
    print("\n=== Create New Ticket ===")

    title = input("Title: ").strip()
    description = input("Description: ").strip()

    if not title:
        print("Title cannot be empty.")
        return

    result = api.create_ticket(title, description)
    ticket = result["workitem"]

    print("\nTicket created successfully!")
    print(f"Reference: {ticket['ref']}")
    print(f"Title: {ticket['title']}")
    print(f"Status: {ticket['stage']}")


def list_tickets(api):
    print("\n=== My Tickets ===")

    result = api.list_tickets(limit=50)
    tickets = result.get("workitems", [])

    if not tickets:
        print("No tickets found.")
        return []

    for index, ticket in enumerate(tickets, start=1):
        print(f"\n{index}. {ticket['ref']} - {ticket['title']}")
        print(f"   Description: {ticket.get('description', '')}")
        print(f"   Status: {ticket.get('stage', 'unknown')}")

    pagination = result.get("pagination", {})
    if pagination.get("hasMore"):
        print("\nMore tickets are available. Increase the limit to retrieve more.")

    return tickets


def update_ticket(api):
    print("\n=== Update Ticket ===")

    tickets = list_tickets(api)

    if not tickets:
        return

    choice = input("\nSelect ticket number to update: ").strip()

    if not choice.isdigit():
        print("Invalid selection.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(tickets):
        print("Ticket number does not exist.")
        return

    ticket = tickets[index]

    print(f"\nUpdating {ticket['ref']}")
    print("Press Enter to keep the current value.")

    title = input(f"Title [{ticket['title']}]: ").strip()
    description = input(
        f"Description [{ticket.get('description', '')}]: "
    ).strip()
    stage = input(
        f"Stage [{ticket.get('stage', 'open')}]: "
    ).strip()

    title = title or ticket["title"]
    description = description or ticket.get("description", "")
    stage = stage or ticket.get("stage", "open")

    result = api.update_ticket(
        ref=ticket["ref"],
        title=title,
        description=description,
        stage=stage
    )

    updated = result["workitem"]

    print("\nTicket updated successfully!")
    print(f"Reference: {updated['ref']}")
    print(f"Title: {updated['title']}")
    print(f"Status: {updated['stage']}")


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
            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
