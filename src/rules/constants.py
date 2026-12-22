CNH_REGEX_PATTERN = "(?<![0-9])[0-9]{11}(?![0-9])"
CPF_REGEX_PATTERN = "([0-9]{3}[.]?[0-9]{3}[.]?[0-9]{3}[-]?[0-9]{2})+"
CREDIT_CARD_REGEX_PATTERN = (
    "(?<![0-9])"
    "([0-9]{13,19}|[0-9]{4}([ .-]+[0-9]{3,6}){2,4})"
    "(?![0-9])"
)
EMAIL_REGEX_PATTERN = "([0-9a-zA-z]+@[0-9a-zA-z]+[.]?[0-9a-zA-z])+"
PHONE_REGEX_PATTERN = r"(\(?\d{2}\)?\s?)?(9?\d{4})[-\s.]?\d{4}"
