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
