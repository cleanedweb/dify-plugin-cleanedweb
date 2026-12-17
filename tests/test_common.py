import pytest
from cleanedweb.exceptions import InvalidRequestError
from cleanedweb.models import CatalogApi, CategoryFilters, EndpointContract, RunChanges

from tools.common import (
    InputError,
    describe_changes,
    describe_endpoint,
    describe_filters,
    error_text,
    json_object,
    positive_int,
    rank,
    split_list,
    watched_events,
)


def api(api_id, name, key_fields=(), domain="example.com"):
    return CatalogApi.from_dict(
        {"api_id": api_id, "name": name, "key_fields": list(key_fields), "site": {"domain": domain}}
    )


def test_rank_by_words_then_fields():
    apis = [
        api("a", "Used Cars"),
        api("b", "GitHub Topic Repositories", ["title"]),
        api("c", "GitHub Repository Search", ["title", "stargazer_count"]),
    ]
    assert [a.api_id for a in rank(apis, "github repositories", ["stargazer_count"])] == ["c", "b"]
    assert [a.api_id for a in rank(apis, "", [])] == ["a", "b", "c"]
    assert rank(apis, "zzqx", []) == []


def test_inputs_are_checked_before_any_request():
    assert json_object('{"search": "rails"}', "input") == {"search": "rails"}
    assert json_object("", "input") == {}
    with pytest.raises(InputError):
        json_object("[1]", "input")
    with pytest.raises(InputError):
        json_object("{bad", "input")
    assert positive_int(None, "max_items", 20) == 20
    assert positive_int("70", "limit", 10, 50) == 50
    with pytest.raises(InputError):
        positive_int("0", "max_items", 20)
    assert split_list(" title, price ,,") == ["title", "price"]


def test_describe_endpoint_lists_inputs_outputs_and_short_samples():
    endpoint = EndpointContract.from_dict(
        {
            "endpoint_id": "e",
            "input_schema": {
                "properties": {"search": {"anyOf": [{"type": "string"}, {"type": "array"}], "default": "rails"}},
                "required": [],
            },
            "output_schema": {"properties": {"title": {"type": "string"}}, "required": ["title"]},
            "examples": [{"records": [{"title": "x" * 400}] * 5}],
        }
    )
    described = describe_endpoint(endpoint)
    assert described["inputs"] == [{"name": "search", "type": "string or array", "required": False, "default": "rails"}]
    assert described["output_fields"] == [{"name": "title", "type": "string", "required": True}]
    assert len(described["sample_records"]) == 3
    assert described["sample_records"][0]["title"].endswith("…")


def test_error_text_carries_valid_keys_from_a_refusal():
    refusal = InvalidRequestError(
        "unknown filter", status_code=422, code="unknown_filter", detail={"details": {"valid_keys": ["brand", "price"]}}
    )
    assert "valid_keys" in error_text(refusal) and "brand" in error_text(refusal)
    assert error_text(InvalidRequestError("bad", status_code=422)) == "CleanedWeb error: HTTP 422: bad"


def test_describe_filters_caps_values_and_flags_dependent_filters():
    result = CategoryFilters.from_dict(
        {
            "category": {"value": "cameras", "label": "Cameras", "children": [{"value": "slr", "label": "SLR", "count": 4}]},
            "filters": [
                {"key": "brand", "label": "Brand", "kind": "list", "multiple": True,
                 "values": [{"value": f"b{i}", "label": f"B{i}", "count": i} for i in range(80)], "values_total": 80},
                {"key": "model", "label": "Model", "kind": "list", "depends_on": ["brand"]},
                {"key": "price", "kind": "range", "range": {"min": 0, "max": 900, "unit": "USD"}},
            ],
            "total": 120,
            "as_of": "2026-12-17T10:00:00Z",
        }
    )
    out = describe_filters(result)
    brand, model, price = out["filters"]
    assert len(brand["values"]) == 50 and brand["values_total"] == 80
    assert brand["values"][0] == {"value": "b0", "label": "B0", "count": 0}
    assert "values" not in model and "brand" in model["note"]
    assert price["range"] == {"min": 0, "max": 900, "unit": "USD"}
    assert out["category"]["children"][0]["value"] == "slr"
    assert out["total"] == 120


def test_describe_changes_baseline_and_events():
    baseline = describe_changes(RunChanges.from_dict({"run_id": "r2", "baseline": True}))
    assert baseline["baseline"] is True and "events" not in baseline and "baseline" in baseline["note"]
    changes = RunChanges.from_dict(
        {
            "run_id": "r2",
            "against": "r1",
            "counts": {"new": 1, "changed": 1},
            "events": [
                {"type": "new", "key": {"id": "1"}, "title": "A", "record": {"id": "1"}},
                {"type": "changed", "key": {"id": "2"}, "changes": [{"field": "price", "before": 5, "after": 4}]},
            ],
        }
    )
    out = describe_changes(changes)
    assert out["baseline"] is False and out["against"] == "r1" and out["counts"]["new"] == 1
    assert out["events"][1]["changes"] == [{"field": "price", "before": 5, "after": 4}]


def test_event_types_are_checked_before_any_request():
    assert watched_events("New, removed") == ["new", "removed"]
    assert watched_events("") == []
    with pytest.raises(InputError):
        watched_events("deleted")
