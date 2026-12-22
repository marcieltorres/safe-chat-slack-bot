from unittest import TestCase

from src.rules.pattern import Pattern


class PatternTest(TestCase):
    def setUp(self) -> None:
        self.pattern = Pattern()

    def test_if_text_can_be_a_cpf_with_success(self):
        self.assertEqual(self.pattern.find_all("11144477735"), 1)

    def test_if_text_can_be_a_cpf_formatted_with_success(self):
        self.assertEqual(self.pattern.find_all("111.444.777-35"), 1)

    def test_if_text_with_invalid_cpf_check_digits_is_ignored(self):
        self.assertEqual(self.pattern.find_all("12345678901"), 0)

    def test_if_text_with_repeated_digit_cpf_is_ignored(self):
        self.assertEqual(self.pattern.find_all("00000000000"), 0)
        self.assertEqual(self.pattern.find_all("000.000.000-00"), 0)
        self.assertEqual(self.pattern.find_all("11111111111"), 0)
        self.assertEqual(self.pattern.find_all("111.111.111-11"), 0)

    def test_if_text_with_invalid_cpf_that_is_a_phone_still_counts(self):
        self.assertEqual(self.pattern.find_all("11999999999"), 1)

    def test_if_text_can_be_a_credit_card_with_success(self):
        self.assertEqual(self.pattern.find_all("4111111111111111"), 1)
        self.assertEqual(self.pattern.find_all("4222222222222"), 1)

    def test_if_text_can_be_a_credit_card_formatted_with_success(self):
        self.assertEqual(self.pattern.find_all("5555 5555 5555 4444"), 1)
        self.assertEqual(self.pattern.find_all("6011-0009-9013-9424"), 1)

    def test_if_text_can_be_an_amex_card_formatted_with_success(self):
        self.assertEqual(self.pattern.find_all("3782 822463 10005"), 1)

    def test_if_text_can_be_a_credit_card_with_any_grouping_with_success(self):
        self.assertEqual(self.pattern.find_all("4111.1111.1111.1111"), 1)
        self.assertEqual(self.pattern.find_all("4111  1111  1111  1111"), 1)
        self.assertEqual(self.pattern.find_all("3056 930902 5904"), 1)
        self.assertEqual(self.pattern.find_all("6062 8262 2222 2222 222"), 1)

    def test_if_text_with_invalid_credit_card_check_digit_is_ignored(self):
        self.assertEqual(self.pattern.find_all("4111111111111112"), 0)
        self.assertEqual(self.pattern.find_all("4111 1111 1111 1112"), 0)

    def test_if_text_with_repeated_digit_credit_card_is_ignored(self):
        self.assertEqual(self.pattern.find_all("0000000000000000"), 0)
        self.assertEqual(self.pattern.find_all("0000 0000 0000 0000"), 0)

    def test_if_text_with_cpf_and_phone_separated_by_space_still_counts_both(self):
        self.assertEqual(self.pattern.find_all("11144477735 11999999999"), 2)
        self.assertEqual(self.pattern.find_all("11144477735 99999999"), 2)
        self.assertEqual(self.pattern.find_all("111.444.777-35 9999-9999"), 2)

    def test_if_text_contains_credit_card_cpf_and_email_with_success(self):
        random_text = """
            Cartao 4111 1111 1111 1111, titular 111.444.777-35,
            recibo para financeiro@empresa.com
        """
        self.assertEqual(self.pattern.find_all(random_text), 3)

    def test_if_text_can_be_a_cnh_with_success(self):
        self.assertEqual(self.pattern.find_all("25551257552"), 1)

    def test_if_text_can_be_a_cnh_with_a_first_check_digit_reset_with_success(self):
        self.assertEqual(self.pattern.find_all("68619418605"), 1)

    def test_if_text_can_be_a_cnh_with_a_second_check_digit_reset_with_success(self):
        self.assertEqual(self.pattern.find_all("14004041090"), 1)

    def test_if_text_with_invalid_cnh_check_digits_is_ignored(self):
        self.assertEqual(self.pattern.find_all("25551257553"), 0)
        self.assertEqual(self.pattern.find_all("25551257562"), 0)

    def test_if_text_with_invalid_cnh_check_digit_after_a_reset_is_ignored(self):
        self.assertEqual(self.pattern.find_all("68619418600"), 0)

    def test_if_text_contains_cnh_and_email_with_success(self):
        random_text = """
            Segue a CNH do motorista 25551257552
            e o contato motorista@transportadora.com
        """
        self.assertEqual(self.pattern.find_all(random_text), 2)

    def test_if_text_can_be_a_pis_formatted_with_success(self):
        self.assertEqual(self.pattern.find_all("697.03097.01-3"), 1)

    def test_if_text_can_be_a_pis_with_zero_check_digit_with_success(self):
        self.assertEqual(self.pattern.find_all("535.39895.44-0"), 1)

    def test_if_text_with_invalid_pis_check_digit_is_ignored(self):
        self.assertEqual(self.pattern.find_all("697.03097.01-4"), 0)

    def test_if_text_with_repeated_digit_pis_is_ignored(self):
        self.assertEqual(self.pattern.find_all("111.11111.11-1"), 0)

    def test_if_text_with_unformatted_pis_is_ignored(self):
        # A single check digit lets 1 in 10 random 11-digit sequences
        # pass, so only the formatted PIS is matched.
        self.assertEqual(self.pattern.find_all("69703097013"), 0)

    def test_if_text_contains_pis_and_cpf_with_success(self):
        random_text = """
            PIS 697.03097.01-3 e CPF 111.444.777-35 do colaborador
        """
        self.assertEqual(self.pattern.find_all(random_text), 2)

    def test_if_text_can_be_a_rg_after_the_keyword_with_success(self):
        self.assertEqual(self.pattern.find_all("RG 12.345.678-9"), 1)
        self.assertEqual(self.pattern.find_all("RG: 123456789"), 1)
        self.assertEqual(self.pattern.find_all("rg 12.345.678-X"), 1)
        self.assertEqual(self.pattern.find_all("identidade nº 1.234.567"), 1)
        self.assertEqual(self.pattern.find_all("Meu RG é 12.345.678-9"), 1)

    def test_if_text_with_a_rg_number_without_the_keyword_is_ignored(self):
        self.assertEqual(self.pattern.find_all("12.345.678-9"), 0)
        self.assertEqual(self.pattern.find_all("RG\n12.345.678-9"), 0)

    def test_if_text_with_the_keyword_but_no_rg_number_is_ignored(self):
        self.assertEqual(self.pattern.find_all("o RG ficou pronto"), 0)
        self.assertEqual(self.pattern.find_all("identidade visual 2024"), 0)
        self.assertEqual(self.pattern.find_all("ORG 1234567"), 0)

    def test_if_text_contains_rg_and_cpf_with_success(self):
        random_text = """
            RG 12.345.678-9 e CPF 111.444.777-35 do colaborador
        """
        self.assertEqual(self.pattern.find_all(random_text), 2)

    def test_if_text_can_be_an_email_with_success(self):
        self.assertEqual(self.pattern.find_all("teste@teste.com"), 1)

    def test_if_text_contains_emails_and_cpfs_with_success(self):
        random_text = """
            Lorem Ipsum is simply dummy text 00000000000 of the printing and
            typesetting industry. Lorem Ipsum bla@blablabla.com has been the industry's
            standard 111.111.111-11 dummy text ever since the 1500s 11111111111
        """
        # Only the email counts: all three digit sequences fail the
        # CPF check digits and are not valid phone numbers either.
        self.assertEqual(self.pattern.find_all(random_text), 1)

    def test_if_text_no_contains_emails_and_cpfs_with_success(self):
        random_text = """
            Lorem Ipsum is simply dummy text of the printing and
            typesetting industry. Lorem Ipsum has been the industry's
            standard1 dummy text ever since the 1500s
        """
        self.assertEqual(self.pattern.find_all(random_text), 0)

    def test_if_text_can_be_a_phone_with_success(self):
        self.assertEqual(self.pattern.find_all("11999999999"), 1)

    def test_if_text_can_be_a_phone_formatted_with_success(self):
        self.assertEqual(self.pattern.find_all("(11) 99999-9999"), 1)

    def test_if_text_can_be_a_phone_with_spaces(self):
        self.assertEqual(self.pattern.find_all("11 99999 9999"), 1)
