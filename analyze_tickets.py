import json

with open('tickets.json', 'r') as f:
    data = json.load(f)

    print(f"Total tickets: {len(data)}")

    open_count = 0
    closed_count = 0


for customer in data:
    if customer['status'] == 'open':
        open_count += 1
    elif customer['status'] == 'closed':
        closed_count += 1

print(f"Open tickets: {open_count}")
print(f"Closed tickets: {closed_count}")