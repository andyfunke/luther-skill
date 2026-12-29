"""Validate the active definition catalogue against the exported wiki."""
import json
import sys
from pathlib import Path
ref = Path(__file__).resolve().parents[1]/'skills/luther/references'
def records(root):
    result = {}
    for file in root.rglob('*.json'):
        row = json.loads(file.read_bytes())
        t = row['topic']
        key = t['key'] + '@' + t['revision']
        if key in result:
            raise ValueError(key)
        result[key] = (t['id'], t['title'], t['status'], t['definition'], row['sources'])
    return result
if __name__ == '__main__':
    local = records(ref)
    wiki = records(Path(sys.argv[1])/'agent/topics')
    if len(local) != 29 or local != wiki:
        raise SystemExit('Definition editions differ. Review changed pins before admission.')
    print('29 definitions and their sources agree')
