import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Compute ideal rocket-equation delta-v from mass ratio and effective exhaust velocity.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
