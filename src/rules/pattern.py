from re import Pattern as PatternCompiled
from re import compile, fullmatch
from typing import Callable, List, Optional, Tuple

from src.rules.constants import (
    CNH_REGEX_PATTERN,
    CPF_REGEX_PATTERN,
    CREDIT_CARD_REGEX_PATTERN,
    EMAIL_REGEX_PATTERN,
    PHONE_REGEX_PATTERN,
    PIS_REGEX_PATTERN,
    RG_REGEX_PATTERN,
)
from src.rules.validators import is_valid_cnh, is_valid_cpf, is_valid_credit_card, is_valid_pis


class Pattern:
    __slots__ = ['compiled_pattern', 'rules']
    compiled_pattern: PatternCompiled
    rules: List[Tuple[str, Optional[Callable[[str], bool]]]]

    def __init__(self) -> None:
        # Order matters: the rules are joined with "|", so longer numbers
        # must come first or the CPF regex consumes their first 11 digits.
        # RG has no national format or check digit, so it only counts after
        # an "RG" or "identidade" keyword and comes first to claim the number.
        self.rules = []
        self.rules.append((RG_REGEX_PATTERN, None))
        self.rules.append((CREDIT_CARD_REGEX_PATTERN, is_valid_credit_card))
        self.rules.append((PIS_REGEX_PATTERN, is_valid_pis))
        self.rules.append((CNH_REGEX_PATTERN, is_valid_cnh))
        self.rules.append((CPF_REGEX_PATTERN, is_valid_cpf))
        self.rules.append((EMAIL_REGEX_PATTERN, None))
        self.rules.append((PHONE_REGEX_PATTERN, None))
        self.compile_all_rules()

    def compile_all_rules(self) -> PatternCompiled:
        self.compiled_pattern = compile(r'|'.join(regex for regex, _ in self.rules))

    def find_all(self, text) -> int:
        count = 0
        for match in self.compiled_pattern.finditer(text):
            matched = match.group(0)
            # The regexes are only a first pass: a match counts if any rule
            # it fully matches accepts it. A CPF-shaped sequence that fails
            # the check digits still counts when it is also a valid phone
            # number (e.g. 11999999999); otherwise it is ignored.
            if any(
                fullmatch(regex, matched) and (validator is None or validator(matched))
                for regex, validator in self.rules
            ):
                count += 1
        return count


pattern = Pattern()
