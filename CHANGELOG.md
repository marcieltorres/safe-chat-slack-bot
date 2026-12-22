# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.5.0] - 2026-12-22

### Added

- Detection of Brazilian RG (ID card) numbers, 7 to 9 digits with optional dots, hyphen and `X` check character, only when the word `RG` or `identidade` comes right before the number. RG has no national format, so a bare number is not matched.

### Changed

- The warning message now mentions RG.

## [0.4.0] - 2026-12-22

### Added

- Detection of PIS/NIS/NIT in the `000.00000.00-0` format, with check-digit validation. Unformatted numbers are not matched: with a single check digit, about 1 in 10 random 11-digit sequences would pass.

### Changed

- The warning message now mentions PIS/NIS.

## [0.3.0] - 2026-12-21

### Added

- Detection of Brazilian CNH (driver's license) numbers, 11 digits. A CNH-shaped number only counts when its check digits are valid; an 11-digit number still counts if it is a valid CPF or a phone number.

### Changed

- The warning message now mentions CNH.

## [0.2.1] - 2026-12-10

### Fixed

- Credit card numbers are now detected with any grouping: 13 to 19 digits split in groups of 3 to 6 by spaces, hyphens or dots, including double spaces and 19-digit numbers. Before, only `0000 0000 0000 0000` and the Amex `0000 000000 00000` layout were recognised.

## [0.2.0] - 2026-12-09

### Added

- Detection of credit card numbers: 13 to 19 digits, unformatted or grouped as `0000 0000 0000 0000` or `0000 000000 00000` with spaces or hyphens. A card-shaped number only counts when it passes the Luhn check.
- README section listing every detected data type.

### Changed

- The warning message now mentions credit card numbers.

## [0.1.2] - 2026-12-09

### Fixed

- New messages now go through the same check-digit validation as edited messages. Before, a new message with a CPF-shaped number that fails the check digits still triggered a sensitive-data reply.

## [0.1.1] - 2026-11-01

### Fixed

- CPF-shaped sequences with invalid check digits or repeated digits no longer trigger a sensitive-data reply. A CPF-shaped match that is also a valid phone number still counts.

## [0.1.0] - 2026-08-08

### Added

- Detection of Brazilian CPF, email addresses and Brazilian phone numbers in channel messages.
- In-thread reply asking the author not to share sensitive data.
- Support for edited messages (`message_changed` subtype).
- Internationalization via gettext (`en`, `pt_BR`).

[Unreleased]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.5.0...HEAD
[0.5.0]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.4.0...0.5.0
[0.4.0]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.3.0...0.4.0
[0.3.0]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.2.1...0.3.0
[0.2.1]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.2.0...0.2.1
[0.2.0]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.1.2...0.2.0
[0.1.2]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.1.1...0.1.2
[0.1.1]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.1.0...0.1.1
[0.1.0]: https://github.com/marcieltorres/safe-chat-slack-bot/releases/tag/0.1.0
