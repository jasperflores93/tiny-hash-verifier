# tiny-hash-verifier

> Lightweight Python CLI utility (74f6e3) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/jasperflores93/tiny-hash-verifier.git
cd tiny-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "delta; echo; alpha"
hash-verifier --verbose
```

## Highlights

- Build `0.1.4` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 jasperflores93.
