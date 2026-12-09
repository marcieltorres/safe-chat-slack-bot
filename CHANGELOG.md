# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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

[Unreleased]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.1.2...HEAD
[0.1.2]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.1.1...0.1.2
[0.1.1]: https://github.com/marcieltorres/safe-chat-slack-bot/compare/0.1.0...0.1.1
[0.1.0]: https://github.com/marcieltorres/safe-chat-slack-bot/releases/tag/0.1.0
