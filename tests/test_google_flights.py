import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from scraper import google_flights
from scraper.common import SourceFailed
from scraper.google_flights import Itinerary, SearchFailed

FIXTURES = Path(__file__).parent / "fixtures"
TODAY = date(2026, 11, 3)
CONFIG = {
    "routes": ["FRA-JFK", "MUC-BER"],
    "min_lead_days": 1,
    "max_lead_days": 2,
    "currency": "EUR",
    "delay_seconds": 0,
    "passes": 3,
    "pass_cooldown_seconds": 90,
    "blocked_retries": 2,
    "blocked_cooldown_seconds": 60,
    "max_consecutive_failures": 2,
    "time_budget_minutes": 25,
}


@pytest.fixture(autouse=True)
def search_every_day_in_range(monkeypatch):
    """Which departures get tracked is tested in test_common.py."""
    monkeypatch.setattr(
        google_flights,
        "tracked_departures",
        lambda route, today, low, high: [today + timedelta(days=lead) for lead in range(low, high + 1)],
    )


def no_sleep(_):
    pass


def load(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def page(payload):
    data = json.dumps(payload)
    return f"""<html><script class="ds:1" nonce="x">AF_initDataCallback({{key: 'ds:1', hash: '2', data:{data}, sideChannel: {{}}}});</script></html>"""


def itinerary(price, airlines=("Lufthansa",), stops=0):
    return Itinerary(
        price=price,
        airlines=list(airlines),
        stops=stops,
        departure_date="2026-12-03",
        departure_time="09:05",
    )


def row_from(name, origin, destination):
    parsed = google_flights.parse_html(page(load(name)))
    return google_flights.cheapest_row(parsed, origin, destination, "EUR", TODAY)


def test_finds_a_cheaper_fare_in_the_best_flights_section():
    # Real response: fast-flights read only "other flights" and reported 149 here.
    row = row_from("google_fra_lhr_2026_12_03.json", "FRA", "LHR")
    assert row == {
        "snapshot_date": "2026-11-03",
        "source": "google_flights",
        "origin": "FRA",
        "destination": "LHR",
        "departure_date": "2026-12-03",
        "departure_time": "07:20",
        "airline": "British Airways",
        "flight_number": "BA911",
        "stops": 0,
        "price": 102,
        "currency": "EUR",
        "arrival_at": "2026-12-03T08:20",
    }


def test_reads_flight_numbers_arrival_duration_via_and_section_of_a_connection():
    parsed = google_flights.parse_payload(load("google_muc_ber_2026_11_10.json"))
    cheapest = min(parsed, key=lambda item: item.price)
    assert cheapest.flight_numbers == ["DE4065", "DE4000"]
    assert cheapest.via == ["FRA"]
    assert cheapest.arrival_at == "2026-11-10T21:20"
    assert cheapest.duration_min == 275
    assert cheapest.section == "other"
    assert {item.section for item in parsed} == {"best", "other"}


def test_a_leg_without_a_flight_number_leaves_the_whole_list_empty():
    payload = load("google_muc_ber_2026_11_10.json")
    cheapest_entry = next(e for sec in (2, 3) for e in (payload[sec][0] if payload[sec] else []) if e[1][0] and e[1][0][1] == 183)
    cheapest_entry[0][2][1][22] = None
    parsed = google_flights.parse_payload(payload)
    assert next(item for item in parsed if item.price == 183).flight_numbers == []


def test_broken_extra_details_do_not_lose_the_fare():
    payload = load("google_muc_ber_2026_11_10.json")
    entry = next(e for sec in (2, 3) for e in (payload[sec][0] if payload[sec] else []) if e[1][0] and e[1][0][1] == 183)
    entry[0][9] = "n/a"
    entry[0][2][-1][21] = None
    parsed = next(item for item in google_flights.parse_payload(payload) if item.price == 183)
    assert (parsed.duration_min, parsed.arrival_at) == (None, "")


def test_itinerary_without_a_price_does_not_lose_the_search():
    # Real response: an entry with an empty price made fast-flights raise IndexError.
    payload = load("google_muc_ber_2026_11_10.json")
    assert payload[3][0][-1][1][0] == []
    row = row_from("google_muc_ber_2026_11_10.json", "MUC", "BER")
    assert (row["price"], row["airline"], row["stops"]) == (183, "Condor", 1)


def test_reads_every_priced_itinerary_from_both_sections():
    parsed = google_flights.parse_payload(load("google_muc_ber_2026_11_10.json"))
    assert [item.price for item in parsed] == [220, 220, 220, 183, 220, 230]


@pytest.mark.parametrize(
    "value, expected",
    [([8], "08:00"), ([None, 31], "00:31"), ([17, 5], "17:05"), (None, "00:00"), ([], "00:00")],
)
def test_time_with_omitted_components(value, expected):
    assert google_flights._parse_time(value) == expected


def test_missing_section_is_tolerated():
    payload = load("google_fra_lhr_2026_12_03.json")
    payload[3] = None
    assert [item.price for item in google_flights.parse_payload(payload)] == [102, 119, 149]
    payload = load("google_fra_lhr_2026_12_03.json")
    payload[2] = [None]
    assert [item.price for item in google_flights.parse_payload(payload)] == [149, 149, 149]


def test_malformed_itinerary_is_skipped_and_logged(caplog):
    payload = load("google_fra_lhr_2026_12_03.json")
    payload[2][0][0] = [[], [[None, 1]]]
    parsed = google_flights.parse_payload(payload)
    assert min(item.price for item in parsed) == 119
    assert "malformed" in caplog.text


def test_no_priced_itineraries_is_a_failed_search():
    with pytest.raises(SearchFailed):
        google_flights.parse_payload([None, None, [None], [None]])


def test_google_error_page_is_a_failed_search():
    html = """<script class="ds:1">AF_initDataCallback({key: 'ds:1', hash: '2', data:function(){return []}, errorHasStatus: true, sideChannel: {}});</script>"""
    with pytest.raises(SearchFailed, match="reported an error"):
        google_flights.parse_html(html)


def test_consent_page_is_reported_as_blocked():
    with pytest.raises(google_flights.Blocked, match="consent"):
        google_flights.parse_html('<a href="https://consent.google.com/save">Before you continue</a>')


def test_page_without_flight_data_is_reported_as_blocked():
    with pytest.raises(google_flights.Blocked, match="no flight data"):
        google_flights.parse_html("<html>unusual traffic</html>")


def test_keeps_the_cheapest_itinerary_and_joins_airlines():
    options = [itinerary(500), itinerary(320, ("Condor", "United"), stops=1), itinerary(410)]
    row = google_flights.cheapest_row(options, "FRA", "JFK", "EUR", TODAY)
    assert (row["price"], row["airline"], row["stops"]) == (320, "Condor + United", 1)


def test_tied_price_prefers_fewer_stops():
    options = [itinerary(149, ("KLM",), stops=1), itinerary(149, ("Lufthansa",), stops=0)]
    assert google_flights.cheapest_row(options, "FRA", "LHR", "EUR", TODAY)["airline"] == "Lufthansa"


def test_searches_every_tracked_departure_on_every_route():
    calls = []

    def run_search(origin, destination, when, currency):
        calls.append((origin, destination, when))
        return [itinerary(100)]

    rows, _ = google_flights.collect(CONFIG, TODAY, run_search=run_search, sleep=no_sleep)
    assert len(rows) == 4
    assert ("MUC", "BER", date(2026, 11, 5)) in calls


def test_keeps_every_itinerary_as_well_as_the_cheapest():
    options = [itinerary(500), itinerary(320, ("Condor", "United"), stops=1), itinerary(410)]
    config = {**CONFIG, "routes": ["FRA-JFK"], "max_lead_days": 1}

    rows, itineraries = google_flights.collect(
        config, TODAY, run_search=lambda *args: options, sleep=no_sleep
    )

    assert [row["price"] for row in rows] == [320]
    assert [row["price"] for row in itineraries] == [500, 320, 410]
    assert itineraries[1] == {
        "snapshot_date": "2026-11-03",
        "source": "google_flights",
        "origin": "FRA",
        "destination": "JFK",
        "departure_date": "2026-12-03",
        "departure_time": "09:05",
        "airline": "Condor + United",
        "stops": 1,
        "price": 320,
        "currency": "EUR",
        "flight_numbers": "",
        "arrival_at": "",
        "duration_min": "",
        "via": "",
        "section": "",
    }


def scripted(outcomes):
    """A run_search that plays back results per departure date, and records every call."""
    calls = []

    def run_search(origin, destination, when, currency):
        calls.append((origin, destination, when))
        queue = outcomes.get(when, [])
        result = queue.pop(0) if queue else [itinerary(100)]
        if isinstance(result, Exception):
            raise result
        return result

    run_search.calls = calls
    return run_search


ERROR = SearchFailed("Google's page reported an error")
ONE_ROUTE = {**CONFIG, "routes": ["FRA-JFK"]}


def test_failed_search_keeps_no_itineraries_for_it():
    config = {**ONE_ROUTE, "passes": 1}
    run_search = scripted({TODAY + timedelta(days=2): [ERROR]})

    rows, itineraries = google_flights.collect(config, TODAY, run_search=run_search, sleep=no_sleep)

    assert [row["departure_date"] for row in rows] == ["2026-12-03"]
    assert len(itineraries) == 1


def test_a_run_where_every_search_failed_is_a_failure():
    config = {**ONE_ROUTE, "passes": 1, "max_consecutive_failures": 5}
    outcomes = {TODAY + timedelta(days=lead): [ERROR] for lead in (1, 2)}
    with pytest.raises(SourceFailed, match="no fares"):
        google_flights.collect(config, TODAY, run_search=scripted(outcomes), sleep=no_sleep)


def test_blocked_stops_immediately():
    run_search = lambda *args: (_ for _ in ()).throw(google_flights.Blocked("Google returned its consent page"))
    calls = []

    def counting(*args):
        calls.append(args)
        return run_search(*args)

    with pytest.raises(SourceFailed, match="consent"):
        google_flights.collect(CONFIG, TODAY, run_search=counting, sleep=no_sleep)
    assert len(calls) == 1


def test_failed_search_is_tried_again_in_a_later_pass_after_a_pause():
    first = TODAY + timedelta(days=1)
    run_search = scripted({first: [ERROR]})
    sleeps = []

    rows, itineraries = google_flights.collect(ONE_ROUTE, TODAY, run_search=run_search, sleep=sleeps.append)

    assert [row["departure_date"] for row in rows] == ["2026-12-03"] * 2
    assert len(itineraries) == 2
    # Day 1 failed in pass 1, then the second pass waited before retrying only that search.
    assert [call[2] for call in run_search.calls] == [first, first + timedelta(days=1), first]
    assert 90 in sleeps


def test_search_that_never_recovers_is_tried_once_per_pass_and_counted_as_failed(caplog):
    first = TODAY + timedelta(days=1)
    run_search = scripted({first: [ERROR, ERROR, ERROR, ERROR]})

    with caplog.at_level("INFO"):
        rows, _ = google_flights.collect(ONE_ROUTE, TODAY, run_search=run_search, sleep=no_sleep)

    assert len(rows) == 1
    assert [call[2] for call in run_search.calls].count(first) == 3
    assert "1 of 2 searches gave a fare, 1 failed" in caplog.text


def test_a_bad_stretch_does_not_stop_a_run_that_has_worked():
    config = {**ONE_ROUTE, "max_lead_days": 6}
    outcomes = {TODAY + timedelta(days=lead): [ERROR] for lead in range(2, 7)}

    rows, _ = google_flights.collect(config, TODAY, run_search=scripted(outcomes), sleep=no_sleep)

    # Five failed in a row, more than the limit of 2, but one had worked and the rest recovered.
    assert len(rows) == 6


def test_repeated_errors_before_anything_has_worked_stop_the_source():
    calls = []

    def run_search(*args):
        calls.append(args)
        raise IndexError("layout changed")

    with pytest.raises(SourceFailed, match="none has worked") as stopped:
        google_flights.collect(CONFIG, TODAY, run_search=run_search, sleep=no_sleep)
    assert len(calls) == 2
    assert stopped.value.partial is None


def test_being_blocked_part_way_keeps_what_was_collected():
    first = TODAY + timedelta(days=1)
    run_search = scripted({first + timedelta(days=1): [google_flights.Blocked("Google returned its consent page")]})

    with pytest.raises(SourceFailed, match="consent") as stopped:
        google_flights.collect(ONE_ROUTE, TODAY, run_search=run_search, sleep=no_sleep)

    rows, itineraries = stopped.value.partial
    assert [row["departure_date"] for row in rows] == ["2026-12-03"]
    assert len(itineraries) == 1


def test_running_out_of_time_keeps_what_was_collected():
    ticks = iter(range(0, 100000, 600))  # every look at the clock is ten minutes later

    with pytest.raises(SourceFailed, match="out of time after 25 minutes") as stopped:
        google_flights.collect(
            {**ONE_ROUTE, "max_lead_days": 5}, TODAY, run_search=scripted({}), sleep=no_sleep, clock=lambda: next(ticks)
        )

    rows, _ = stopped.value.partial
    assert len(rows) == 2


def test_running_out_of_time_with_nothing_collected_has_no_partial_result():
    with pytest.raises(SourceFailed) as stopped:
        google_flights.collect(
            ONE_ROUTE, TODAY, run_search=scripted({}), sleep=no_sleep, clock=iter([0, 99999]).__next__
        )
    assert stopped.value.partial is None


class FakeSession:
    """Stands in for a primp client, counting how many are made and what they are asked for."""

    created = []

    def __init__(self, **options):
        self.options = options
        self.requests = []
        FakeSession.created.append(self)

    def get(self, url, params):
        self.requests.append((url, params))

        class Response:
            text = page(load("google_fra_lhr_2026_12_03.json"))

        return Response()


def test_one_session_is_reused_for_every_search_in_a_run(monkeypatch):
    FakeSession.created = []
    monkeypatch.setattr(google_flights.primp, "Client", FakeSession)

    rows, _ = google_flights.collect(CONFIG, TODAY, sleep=no_sleep)

    assert len(rows) == 4
    assert len(FakeSession.created) == 1
    session = FakeSession.created[0]
    assert len(session.requests) == 4
    assert session.options["cookie_store"] is True
    url, params = session.requests[0]
    assert url == "https://www.google.com/travel/flights"
    assert set(params) == {"tfs", "hl", "curr"} and params["curr"] == "EUR"


def test_a_new_run_starts_a_new_session(monkeypatch):
    FakeSession.created = []
    monkeypatch.setattr(google_flights.primp, "Client", FakeSession)
    for _ in range(2):
        google_flights.collect({**CONFIG, "routes": ["FRA-JFK"]}, TODAY, sleep=no_sleep)
    assert len(FakeSession.created) == 2


def test_error_response_reports_google_error_code():
    html = """<script class="ds:1">AF_initDataCallback({key: 'ds:1',  data:[13,null,[["type.googleapis.com/travel.frontend.flights.ErrorResponse",[[null]]]]],errorHasStatus: true,});</script>"""
    with pytest.raises(SearchFailed, match=r"error \(code 13\)"):
        google_flights.parse_html(html)


NO_DATA = google_flights.NoFlightData("Google returned a page with no flight data")


def test_a_page_with_no_data_is_tried_again_after_a_pause():
    first = TODAY + timedelta(days=1)
    run_search = scripted({first: [NO_DATA, NO_DATA]})
    sleeps = []

    rows, _ = google_flights.collect(ONE_ROUTE, TODAY, run_search=run_search, sleep=sleeps.append)

    assert len(rows) == 2
    assert [call[2] for call in run_search.calls][:3] == [first, first, first]
    assert sleeps.count(60) == 2


def test_a_page_with_no_data_that_keeps_coming_stops_the_run_after_the_retries():
    run_search = lambda *args: (_ for _ in ()).throw(NO_DATA)
    calls = []

    def counting(*args):
        calls.append(args)
        return run_search(*args)

    with pytest.raises(SourceFailed, match="no flight data"):
        google_flights.collect(CONFIG, TODAY, run_search=counting, sleep=no_sleep)
    assert len(calls) == 3  # the first try and two retries


def test_the_consent_page_is_not_retried():
    calls = []

    def run_search(*args):
        calls.append(args)
        raise google_flights.Blocked("Google returned its consent page")

    with pytest.raises(SourceFailed, match="consent"):
        google_flights.collect(CONFIG, TODAY, run_search=run_search, sleep=no_sleep)
    assert len(calls) == 1
