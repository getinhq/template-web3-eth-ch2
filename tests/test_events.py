import json
from pathlib import Path
from src.events import parse_transfer_logs

def test_parse():
    logs = json.loads((Path(__file__).parents[1] / 'data/logs.json').read_text())
    out = parse_transfer_logs(logs)
    assert out[0]['from'] == '0x1'
