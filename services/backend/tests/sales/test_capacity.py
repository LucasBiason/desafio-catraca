from concurrent.futures import ThreadPoolExecutor
from threading import Barrier

import pytest
from sqlalchemy.orm import Session

from catraca.database import engine
from catraca.sales.controllers.purchase import buy
from catraca.sales.repositories.availability import availability
from catraca.sales.schemas.purchase import PartnerBuyer, SaleError


@pytest.mark.parametrize(("capacity", "count"), [(1, 2), (5, 30), (5, 30)])
def test_competing_buyers(make_event, participant, capacity, count):
    event_id = make_event(capacity=capacity)
    start = Barrier(count)

    def purchase(index):
        buyer = participant if index % 2 else PartnerBuyer("partner@example.org")
        start.wait(timeout=15)
        try:
            with Session(engine()) as db, db.begin():
                return buy(db, event_id, buyer, "0" * 15 + "1")["status"]
        except SaleError as exc:
            return exc.code

    with ThreadPoolExecutor(max_workers=count) as pool:
        results = list(pool.map(purchase, range(count)))
    assert results.count("pending") == capacity
    assert results.count("sold_out") == count - capacity
    with Session(engine()) as db:
        assert availability(db, event_id) == 0
