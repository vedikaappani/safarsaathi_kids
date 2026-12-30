# SafarSaathi Kids - Schedule-Based Route & Cluster Matcher (Round 1 Prototype)

def match_pool(children_schedules, max_pool_size=4):
    """Groups nearby children with compatible school/tuition/sports time windows."""
    pools = []
    for child in children_schedules:
        placed = False
        for pool in pools:
            if (
                len(pool) < max_pool_size
                and pool[0]["zone"] == child["zone"]
                and abs(pool[0]["pickup_hour"] - child["pickup_hour"]) <= 0.5
            ):
                pool.append(child)
                placed = True
                break
        if not placed:
            pools.append([child])
    return pools

if __name__ == "__main__":
    sample_kids = [
        {"name": "Aarav", "zone": "Kothrud", "pickup_hour": 16.0, "activity": "Tuition"},
        {"name": "Diya", "zone": "Kothrud", "pickup_hour": 16.25, "activity": "Football"},
        {"name": "Kabir", "zone": "Viman Nagar", "pickup_hour": 16.0, "activity": "Tuition"},
    ]
    print("Matched Ride Pools:", match_pool(sample_kids))
