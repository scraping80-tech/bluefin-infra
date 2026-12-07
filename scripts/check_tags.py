""" Every resource must carry an Environment tag and an Onwer tag."""
import sys
from pathlib import  Path
import hcl2
REQUIRED = ("Environment", "Owner")
def bare(raw):
  return raw.strip('"')
TF_FILE = Path("infra/main.tf")
violations = []
for block in hcl2.loads(TF_FILE.read_text()).get("resource", []):
  for raw_kind, named in block.items():
    kind = bare(raw_kind)
    for raw_name, body in named.items():
      name = bare(raw_name)
      tags = body.get("tags") or {}
      missing = [tag for tag in REQUIRED if tag not in tags]
      if missing: 
        violations.append(f"{kind}.{name}: missing {', '.join(missing)}")
        
if violations:
    print("Tag violations:")
  for violation in violations:
    print(f"-{violations}")
  sys.exit(1)
print("Al resources carry the required tags")
