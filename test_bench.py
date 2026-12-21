import pytest

from bench import PowerSupply


@pytest.fixture
def psu():
    return PowerSupply("PSU_1", 15.0)


def test_new_psu_is_off_with_zero_voltage(psu):
    assert not psu.on
    assert psu.voltage == 0.0


def test_power_on_sets_on_true(psu):
    psu.power_on()
    assert psu.on


def test_set_voltage_while_off_raises(psu):
    assert not psu.on
    with pytest.raises(ValueError, match="turned off"):
        psu.set_voltage(10)


def test_power_off_resets_voltage(psu):
    psu.power_on()
    assert psu.on
    psu.set_voltage(12)
    psu.power_off()
    assert psu.read_voltage() == 0.0


@pytest.mark.parametrize(
    "v, message",
    [
        pytest.param(-0.1, "negative", id="just_below_zero"),
        pytest.param(15.1, "exceeds max", id="just_above_max"),
    ],
)
def test_set_voltage_invalid_raises(psu, v, message):
    psu.power_on()
    with pytest.raises(ValueError, match=message):
        psu.set_voltage(v)


# Values INSIDE the valid range: set_voltage must accept them
@pytest.mark.parametrize(
    "v",
    [
        pytest.param(0.0, id="zero_edge"),
        pytest.param(12.0, id="nominal"),
        pytest.param(15.0, id="max_edge"),
    ],
)
def test_set_voltage_valid(psu, v):
    psu.power_on()
    psu.set_voltage(v)
    assert psu.read_voltage() == v
