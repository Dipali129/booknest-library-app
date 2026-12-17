"""BN-4 Reserve a book - reservation service."""

MAX_ACTIVE_RESERVATIONS = 5
PICKUP_DAYS = 3


class NoCopiesLeft(Exception):
    pass


class ReservationLimitReached(Exception):
    pass


def reserve_book(db, member_id, book_id):
    """Reserve one available copy, locking the row so two members cannot take the same copy."""
    if db.count_active_reservations(member_id) >= MAX_ACTIVE_RESERVATIONS:
        raise ReservationLimitReached()
    with db.transaction():
        copy = db.lock_first_available_copy(book_id)
        if copy is None:
            raise NoCopiesLeft()
        return db.create_reservation(member_id, copy.id, pickup_days=PICKUP_DAYS)
