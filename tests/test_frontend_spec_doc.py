import os


def test_frontend_spec_exists():
    here = os.path.dirname(__file__)
    path = os.path.normpath(os.path.join(here, '..', 'docs', 'frontend-spec.md'))
    assert os.path.exists(path), f"Missing frontend spec at {path}"
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()
    assert 'Header (fixed, narrow)' in content
    assert 'Chat area (center)' in content
