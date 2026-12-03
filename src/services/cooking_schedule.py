def get_schedule(day):
    schedule = {
        "Monday": ["Alice", "Bob"],
        "Tuesday": ["John", "David"]
    }

    return schedule.get(day, [])