#!/usr/bin/env python3
"""Tests for module selection validation in build.py."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from build import parse_module_names, validate_module_names, Module, ROOT


# Create test modules
TEST_MODULES = [
    Module(name="backend", language="Rust", dir=ROOT / "backend", build_cmd=["cargo", "build"], clean_cmd=["cargo", "clean"]),
    Module(name="frontend", language="TypeScript", dir=ROOT / "frontend", build_cmd=["npm", "run", "build"], clean_cmd=["rm", "-rf", "node_modules", "dist"]),
    Module(name="market", language="Go", dir=ROOT / "market", build_cmd=["go", "build"], clean_cmd=["rm", "-f", "market"]),
]


def test_parse_module_names():
    assert parse_module_names("backend") == ["backend"]
    assert parse_module_names("backend, frontend") == ["backend", "frontend"]
    assert parse_module_names("backend , frontend , market") == ["backend", "frontend", "market"]
    assert parse_module_names("all") == ["all"]
    assert parse_module_names("") == ["all"]
    assert parse_module_names("  backend  ") == ["backend"]
    print("✅ parse_module_names tests passed")


def test_validate_module_names_valid():
    selected, invalid = validate_module_names(["backend"], TEST_MODULES)
    assert len(selected) == 1
    assert selected[0].name == "backend"
    assert invalid == set()
    
    selected, invalid = validate_module_names(["backend", "frontend"], TEST_MODULES)
    assert len(selected) == 2
    assert invalid == set()
    
    selected, invalid = validate_module_names(["all"], TEST_MODULES)
    assert len(selected) == 3
    assert invalid == set()
    print("✅ validate_module_names (valid) tests passed")


def test_validate_module_names_invalid():
    selected, invalid = validate_module_names(["nonexistent"], TEST_MODULES)
    assert len(selected) == 0
    assert invalid == {"nonexistent"}
    
    selected, invalid = validate_module_names(["backend", "nonexistent"], TEST_MODULES)
    assert len(selected) == 1
    assert invalid == {"nonexistent"}
    print("✅ validate_module_names (invalid) tests passed")


def test_validate_module_names_mixed():
    selected, invalid = validate_module_names(["backend", "invalid1", "frontend", "invalid2"], TEST_MODULES)
    assert len(selected) == 2
    assert invalid == {"invalid1", "invalid2"}
    print("✅ validate_module_names (mixed) tests passed")


if __name__ == "__main__":
    test_parse_module_names()
    test_validate_module_names_valid()
    test_validate_module_names_invalid()
    test_validate_module_names_mixed()
    print("\nAll tests passed!")
