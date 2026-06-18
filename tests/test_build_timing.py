#!/usr/bin/env python3
"""Tests for build timing report."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from build import run_with_timing, ModuleTiming


def test_run_with_timing():
    code, elapsed, started, finished = run_with_timing(["echo", "hello"])
    assert code == 0
    assert elapsed >= 0
    assert started is not None
    assert finished is not None
    print("✅ run_with_timing test passed")


def test_run_with_timing_failure():
    code, elapsed, started, finished = run_with_timing(["false"])
    assert code != 0
    print("✅ run_with_timing failure test passed")


if __name__ == "__main__":
    test_run_with_timing()
    test_run_with_timing_failure()
    print("\nAll tests passed!")
