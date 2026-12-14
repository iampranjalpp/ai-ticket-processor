import csv
import json
import os
from pathlib import Path
from dotenv import load_dotenv
from SupportTicket import SupportTicket
from analyzer import TicketAnalyzer

load_dotenv()


def load_tickets(filename="tickets.json"):
    path = Path(filename)

    if not path.exists():
        print(f"Error: The file '{filename}' was not found.")
        return None

    suffix = path.suffix.lower()

    try:
        if suffix == ".json":
            with path.open("r", encoding="utf-8") as file:
                tickets = json.load(file)
                if not isinstance(tickets, list):
                    print(f"Error: '{filename}' must contain a JSON list of tickets.")
                    return None
                return tickets

        if suffix == ".csv":
            with path.open("r", encoding="utf-8", newline="") as file:
                reader = csv.DictReader(file)
                return [dict(row) for row in reader]

        print(f"Error: Unsupported file format '{suffix}'. Expected .json or .csv.")
        return None

    except json.JSONDecodeError:
        print(f"Error: The file '{filename}' is not a valid JSON file.")
        return None
    except csv.Error as e:
        print(f"Error: Failed to parse CSV file '{filename}': {e}")
        return None


def summary_tickets(tickets):
    analyzer = TicketAnalyzer()
    lines = []

    for i, item in enumerate(tickets, start=1):
        item_with_fallback = {**item, "id": item.get("id") or f"ticket_{i}"}
        ticket_obj = SupportTicket.from_dict(item_with_fallback)

        try:
            # Replace the old classify + separate summary calls with this single structured call
            analysis = analyzer.analyze_ticket(ticket_obj)
            line = (
                f"Ticket {ticket_obj.id} | AI Priority: {analysis['priority']} "
                f"| Summary: {analysis['summary']}"
            )
            print(line)
            lines.append(line)
        except Exception as e:
            error_line = f"Ticket {ticket_obj.id}: Error analyzing ticket: {e}"
            print(error_line)
            lines.append(error_line)

    return lines

def main(filename="tickets.json"):
    if not os.getenv("GEMINI_API_KEY"):
        print("Error: GEMINI_API_KEY environment variable is not set.")
        return

    tickets = load_tickets(filename)

    if tickets is None:
        print("No tickets to summarize.")
        return

    report_lines = summary_tickets(tickets)

    try:
        with open("summary_report.txt", "w", encoding="utf-8") as out:
            out.write("\n".join(report_lines) + "\n")
        print("Summary report written to 'summary_report.txt'.")
    except OSError as e:
        print(f"Error writing summary report: {e}")


if __name__ == "__main__":
    main("tickets.csv")
