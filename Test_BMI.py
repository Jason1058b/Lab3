import Lab3.Lab2.bmi as bmi


def test_bmi_normal_weight():
    result = bmi.calculate_bmi(weight="57", height="1.73")
    assert result >= 18.5 and result <= 25.0


def test_bmi_over_weight():
    result = bmi.calculate_bmi(weight="80", height="1.70")
    assert result > 25.0


def test_bmi_under_weight():
    result = bmi.calculate_bmi(weight="45", height="1.70")
    assert result < 18.5

test_bmi_normal_weight()
test_bmi_over_weight()
test_bmi_under_weight()