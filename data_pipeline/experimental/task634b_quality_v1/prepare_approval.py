"""Emit unsigned canonical bytes only; never manufacture a signature or identity."""
import argparse
from datetime import datetime
from .common import *
from .migration import PLAN,SCOPE
from .guard import verify
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--independent-seal',required=True);p.add_argument('--reviewer',required=True);p.add_argument('--review-timestamp',required=True);a=p.parse_args()
    verify(a.independent_seal)
    if not a.reviewer.strip() or datetime.fromisoformat(a.review_timestamp.replace('Z','+00:00')).tzinfo is None:raise ContractError('actual identity/time required')
    body={'scope':SCOPE,'plan_digest':digest(read(PLAN)),'extension_seal_digest':a.independent_seal,'reviewer':a.reviewer,'review_timestamp':a.review_timestamp,'grants_training_authority':False}
    import sys
    sys.stdout.buffer.write(canonical(body))
