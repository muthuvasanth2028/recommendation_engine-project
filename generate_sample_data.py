import csv, random, time

users  = [f"user_{i:04d}"    for i in range(1, 101)]
items  = [f"product_{i:04d}" for i in range(1, 201)]
events = ["purchase", "view", "click", "add_to_cart"]
base_time = int(time.time()) - (90 * 24 * 3600)

rows = []
for _ in range(2000):
    rows.append({
        "USER_ID":     random.choice(users),
        "ITEM_ID":     random.choice(items),
        "TIMESTAMP":   base_time + random.randint(0, 90 * 24 * 3600),
        "EVENT_TYPE":  random.choice(events),
        "EVENT_VALUE": round(random.uniform(1,5),1) if random.random() > 0.7 else ""
    })

with open("interactions.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["USER_ID","ITEM_ID","TIMESTAMP","EVENT_TYPE","EVENT_VALUE"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} interactions — interactions.csv is ready")