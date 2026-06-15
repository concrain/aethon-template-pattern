# Changelog

All notable changes to aethon-template-pattern will be documented in this file.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project uses [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] -- 2026-06-14

### Added
- `TemplateMethod` ABC -- sync template method with setup/execute/teardown guarantee
- `AsyncTemplateMethod` ABC -- async variant with the same contract
- `py.typed` marker for PEP 561 type checking support
- 28 unit tests covering both sync and async variants (100% coverage)
- Edge-case tests: setup-raises, teardown-raises, both-raise exception semantics
- Wired into `aethon-chassis` as a re-exported dependency
- Pinned in `canonical.yaml` as `==0.1.0`

### Fixed
- README error handling table corrected: teardown exception propagates when both execute and teardown raise (not the execute exception as previously documented)
