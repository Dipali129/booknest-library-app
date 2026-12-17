"""BN-7 View my loans - list a member's loans, soonest due first."""
from datetime import date


def get_my_loans(db, member_id, today=None):
    today = today or date.today()
    loans = sorted(db.active_loans(member_id), key=lambda l: l.due_date)
    result = []
    for loan in loans:
        days_overdue = max(0, (today - loan.due_date).days)
        result.append({"title": loan.title, "due_date": loan.due_date.isoformat(),
                       "overdue": days_overdue > 0, "days_overdue": days_overdue})
    return result
