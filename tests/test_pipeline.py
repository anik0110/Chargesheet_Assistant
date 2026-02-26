from main import run_pipeline

def test_pipeline():
    sample_text = "FIR No 123/2024 IPC 379 थाना साकची..."
    result = run_pipeline(sample_text)
    assert "summary" in result