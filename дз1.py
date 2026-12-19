from datetime import datetime
def get_days_from_today(date: str) -> int:
    target_date = datetime.strptime(date, "%Y-%m-%d").date()
    current_date = datetime.today().date()
    delta = current_date - target_date
    return delta.days
print(get_days_from_today("2020-10-09"))