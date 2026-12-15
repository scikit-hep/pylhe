"""Converting named LHE3 event weights to positional weights."""

import xml.etree.ElementTree as ET

import pytest

import pylhe


@pytest.fixture
def lhe():
    return pylhe.LHEFile.fromstring(
        """<LesHouchesEvents version="3.0">
<header><initrwgt>
 <weight id="b">second</weight>
 <weightgroup name="scale">
  <weight id="a">first</weight>
  <weight id="c">third</weight>
 </weightgroup>
</initrwgt></header>
<init>
 2212 2212 6500 6500 0 0 0 0 3 1
 1.0 0.0 1.0 1
</init>
<event>
 0 1 1.0 100.0 0.01 0.1
 <rwgt>
  <wgt id="c">3</wgt>
  <wgt id="a">1</wgt>
  <wgt id="b">2</wgt>
 </rwgt>
</event>
</LesHouchesEvents>""",
        generator=False,
    )


@pytest.mark.parametrize("lheformat", [pylhe.WEIGHTS_FORMAT, pylhe.RWGT_FORMAT])
def test_weights_follow_header_order(lhe, lheformat):
    event = lhe.events[0]

    output = lhe.tolhe(lheformat=lheformat)
    result = next(pylhe.LHEFile.fromstring(output).events)
    assert list(result.weights.items()) == [("b", 2), ("a", 1), ("c", 3)]
    assert list(event.weights) == ["c", "a", "b"]
    assert event.tolhe(lheformat, initrwgt=lhe.header.initrwgt) in output


def test_standalone_event_keeps_input_order(lhe):
    event = lhe.events[0]
    named = ET.fromstring(event.tolhe(pylhe.RWGT_FORMAT))
    assert [w.attrib["id"] for w in named.findall("rwgt/wgt")] == ["c", "a", "b"]
    compact = ET.fromstring(event.tolhe(pylhe.WEIGHTS_FORMAT))
    assert [float(v) for v in compact.findtext("weights").split()] == [3, 1, 2]


@pytest.mark.parametrize(
    "weights",
    [
        {"b": 2, "a": 1},
        {"b": 2, "c": 3},
        {"x": 4, "a": 1, "b": 2},
        {"x": 4, "a": 1, "b": 2, "c": 3},
    ],
)
def test_only_compact_weights_require_matching_ids(lhe, weights):
    lhe.events[0].weights = weights

    with pytest.raises(ValueError, match="initrwgt"):
        lhe.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)

    named = lhe.tolhe(lheformat=pylhe.RWGT_FORMAT)
    result = next(pylhe.LHEFile.fromstring(named).events)
    assert result.weights == weights
    if "x" in weights:
        assert list(result.weights)[-1] == "x"


def test_compact_weights_need_a_header(lhe):
    lhe.header = None
    with pytest.raises(ValueError, match="initrwgt"):
        lhe.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)


def test_compact_weights_need_unique_ids(lhe):
    entries = lhe.header.initrwgt.entries
    entries.append(entries[0])
    with pytest.raises(ValueError, match="initrwgt"):
        lhe.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)


def test_absent_weight_block_is_allowed(lhe):
    lhe.events[0].weights.clear()
    assert "<weights>" not in lhe.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)
