def convert_minutes(minutes):
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours} hr{'' if hours == 1 else 's'} {mins} minute{'' if mins == 1 else 's'}"

# Example usage:
print(convert_minutes(130))  # Output: 2 hrs 10 minutes
print(convert_minutes(110))  # Output: 1 hr 50 minutes
