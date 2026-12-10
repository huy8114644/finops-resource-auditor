import pytest

from finops_auditor.pricing import ebs_estimate, ecr_estimate, lb_estimate


def test_ebs_estimate_known_types():
    assert ebs_estimate("gp3", 200) == 16.0
    assert ebs_estimate("gp2", 100) == 10.0
    assert ebs_estimate("sc1", 1000) == 15.0
    assert ebs_estimate("gp3", 0) == 0.0


def test_ebs_estimate_unknown_type_returns_none():
    assert ebs_estimate("unknown", 100) is None


def test_ebs_estimate_negative_size_raises():
    with pytest.raises(ValueError, match="size_gib must be non-negative"):
        ebs_estimate("gp3", -1)


def test_lb_estimate():
    assert lb_estimate("application") == 16.43
    assert lb_estimate("network") == 16.43
    assert lb_estimate("gateway") is None


def test_ecr_estimate():
    assert ecr_estimate(2**30) == 0.1
    assert ecr_estimate(0) == 0.0


def test_ecr_estimate_negative_size_raises():
    with pytest.raises(ValueError, match="size_bytes must be non-negative"):
        ecr_estimate(-1)
