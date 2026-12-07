"""Week 15 entry point for the registered prospective publication compiler."""
from functools import partial

from cfb_week14_publication import bootstrap_check as _bootstrap_check
from cfb_week14_publication import compile as _compile
from cfb_week14_publication import opening_rows

PROFILE = "WEEK15"
bootstrap_check = partial(_bootstrap_check, profile=PROFILE)
compile = partial(_compile, profile=PROFILE)
