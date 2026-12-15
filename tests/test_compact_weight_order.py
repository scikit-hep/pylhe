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
    assert next(iter(result.events)).weights == {"a": -1.25, "b": 2.5}
    assert list(event.weights) == ["b", "a"]


def test_compact_weights_reject_missing_position():
    """A later weight must not be shifted into a missing position."""
    source = pylhe.LHEFile.fromstring(SOURCE.replace('id="b">2.5', 'id="c">2.5'))
    with pytest.raises(ValueError, match="prefix of the <initrwgt> weight IDs"):
        source.tolhe(lheformat=pylhe.WEIGHTS_FORMAT)
