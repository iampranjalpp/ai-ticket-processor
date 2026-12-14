class SupportTicket:
    def __init__(self, ticket_id, customer, message, priority="Medium"):
        self.id = ticket_id
        self.customer = customer
        self.message = message
        self.priority = priority

    def format_ticket(self):
        return (
            f"Ticket ID: {self.id}\n"
            f"Customer: {self.customer}\n"
            f"Message: {self.message}\n"
            f"Priority: {self.priority}"
        )

    @classmethod
    def from_dict(cls, data):
        return cls(
            ticket_id=data.get("id", "N/A"),
            customer=data.get("customer", "Unknown"),
            message=data.get("message") or data.get("description") or data.get("issue", ""),
            priority=data.get("priority", "Medium"),
        )


if __name__ == "__main__":
    t1 = SupportTicket("101", "Aarav", "Login OTP not arriving on mobile", "High")
    t2 = SupportTicket("102", "Priya", "Need invoice PDF for October", "Medium")
    print(t1.format_ticket())
    print("-" * 40)
    print(t2.format_ticket())


