# utm-builder

Build UTM-tagged campaign URLs from the command line. Existing `utm_*` parameters on the base URL are replaced, other query parameters are kept.

## Usage

```bash
python utm.py https://example.com/landing \
  --source newsletter --medium email --campaign spring_sale --content hero
# https://example.com/landing?utm_source=newsletter&utm_medium=email&utm_campaign=spring_sale&utm_content=hero
```

Standard library only; Python 3.10+.

## Contributing

Issues and pull requests are welcome.

## License

MIT. See [LICENSE](LICENSE).
