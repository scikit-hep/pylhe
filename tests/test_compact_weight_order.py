"""File-level round trips for positional LHE3 weights."""

import pytest

import pylhe

SOURCE = """<LesHouchesEvents version="3.0">
<header>
<initrwgt>
 <weight id="a">first</weight>
 <weightgroup name="scale">
  <weight id="b">second</weight>
  <weight id="c">third</weight>
 </weightgroup>
</initrwgt>
</header>
<init>
 2212 2212 6500 6500 0 0 0 0 3 1
 1.0 0.0 1.0 1
</init>
<event>
 0 1 1.0 100.0 0.01 0.1
<rwgt>
 <wgt id="c">0.75</wgt>
 <wgt id="b">2.5</wgt>
 <wgt id="a">-1.25</wgt>
</rwgt>
</event>
</LesHouchesEvents>"""


def test_compact_weights_follow_header_order():
    """Use header order even when weights were inserted in reverse."""
    source = pylhe.LHEFile.fromstring(SOURCE, with_attributes=True)
    event = next(iter(source.events))
    source.events = [event]

    output = source.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)
    result = pylhe.LHEFile.fromstring(output, with_attributes=True)
    assert next(iter(result.events)).weights == {"a": -1.25, "b": 2.5, "c": 0.75}
    assert list(event.weights) == ["c", "b", "a"]


@pytest.mark.parametrize(
    "weights",
    [
        {"a": -1.25, "b": 2.5},
        {"a": -1.25, "c": 0.75},
        {"a": -1.25, "b": 2.5, "unknown": 0.75},
    ],
    ids=["missing-trailing", "missing-interior", "undeclared-id"],
)
def test_compact_weights_require_all_declared_ids(weights):
    """Reject an incomplete or mismatched compact block."""
    source = pylhe.LHEFile.fromstring(SOURCE, with_attributes=True)
    event = next(iter(source.events))
    event.weights = weights
    source.events = [event]

    with pytest.raises(ValueError, match="must match all <initrwgt> weight IDs"):
        source.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)

    named = source.tolhe(lheformat=pylhe.RWGT_FORMAT)
    result = pylhe.LHEFile.fromstring(named, with_attributes=True)
    assert next(iter(result.events)).weights == weights


def test_event_optional_header_order():
    """Use explicit order in both formats without changing legacy direct calls."""
    source = pylhe.LHEFile.fromstring(SOURCE, with_attributes=True)
    assert source.header is not None
    event = next(iter(source.events))
    header = source.header.initrwgt

    def named_ids(xml):
        return [line.split("'")[1] for line in xml.splitlines() if "<wgt id=" in line]

    def compact_values(xml):
        return [
            float(value)
            for value in xml.split("<weights>")[1].split("</weights>")[0].split()
        ]

    assert named_ids(event.tolhe(pylhe.RWGT_FORMAT)) == ["c", "b", "a"]
    assert named_ids(event.tolhe(pylhe.RWGT_FORMAT, initrwgt=header)) == ["a", "b", "c"]
    assert compact_values(event.tolhe(pylhe.WEIGHTS_FORMAT)) == [0.75, 2.5, -1.25]
    assert compact_values(event.tolhe(pylhe.WEIGHTS_FORMAT, initrwgt=header)) == [
        -1.25,
        2.5,
        0.75,
    ]
    assert list(event.weights) == ["c", "b", "a"]

    source.events = [event]
    source.header = None
    with pytest.raises(ValueError, match="must match all <initrwgt> weight IDs"):
        source.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)


@pytest.mark.parametrize("lheformat", [pylhe.RWGT_FORMAT, pylhe.WEIGHTS_FORMAT])
def test_file_prepares_weight_order_once(monkeypatch, lheformat):
    """Reuse the serialized header's order for every event in a stream."""
    source = pylhe.LHEFile.fromstring(SOURCE, with_attributes=True)
    event = next(iter(source.events))
    source.events = iter([event, event, event])
    original = pylhe.LHEInitRWGT.list_weights_ids
    calls = []

    def count_header_walk(header):
        calls.append(header)
        return original(header)

    with monkeypatch.context() as patch:
        patch.setattr(pylhe.LHEInitRWGT, "list_weights_ids", count_header_walk)
        output = source.tolhe(lheformat=lheformat)
    assert len(calls) == 1
    events = pylhe.LHEFile.fromstring(output, with_attributes=True).events
    assert [list(item.weights.items()) for item in events] == [
        [("a", -1.25), ("b", 2.5), ("c", 0.75)]
    ] * 3
    assert list(event.weights) == ["c", "b", "a"]


def test_compact_rejects_duplicate_header_ids():
    """A positional block needs a unique ID for every position."""
    source = pylhe.LHEFile.fromstring(SOURCE.replace('id="c">third', 'id="b">third'))
    assert source.header is not None
    event = next(iter(source.events))
    with pytest.raises(ValueError, match="must match all <initrwgt> weight IDs"):
        event.tolhe(pylhe.WEIGHTS_FORMAT, initrwgt=source.header.initrwgt)


def test_named_weights_append_undeclared_ids():
    """Preserve undeclared named weights after the declared IDs."""
    source = pylhe.LHEFile.fromstring(SOURCE, with_attributes=True)
    event = next(iter(source.events))
    event.weights = {"extra-z": 3.0, "b": 2.5, "a": -1.25, "extra-a": 4.0}
    source.events = [event]
    output = source.tolhe(lheformat=pylhe.RWGT_FORMAT)
    reread = pylhe.LHEFile.fromstring(output, with_attributes=True)
    assert list(next(iter(reread.events)).weights.items()) == [
        ("a", -1.25),
        ("b", 2.5),
        ("extra-z", 3.0),
        ("extra-a", 4.0),
    ]


def test_compact_file_allows_an_event_without_a_weight_block():
    """An absent optional block does not contain a partial positional list."""
    source = pylhe.LHEFile.fromstring(SOURCE, with_attributes=True)
    event = next(iter(source.events))
    event.weights.clear()
    source.events = [event]
    output = source.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)
    assert "<weights>" not in output
    reread = pylhe.LHEFile.fromstring(output, with_attributes=True)
    assert not next(iter(reread.events)).weights
