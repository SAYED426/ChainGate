# ChainGate

A small Python tool for inspecting an Ethereum address through JSON-RPC. It answers three questions:

- Is it an EOA, an EIP-7702 delegated EOA, or a contract?
- How large is the deployed bytecode?
- What compiler metadata is embedded in it (solc version, IPFS hash, Swarm hash)?

Fetched bytecode is cached in `cache/` by address, so repeat lookups are free.

## Install

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `RPC_URL` in `.env` to any Ethereum JSON-RPC endpoint:

```
RPC_URL=https://mainnet.infura.io/v3/<your-project-key>
```

Infura is only an example — a public endpoint works too. `.env` is gitignored and is never committed.

## Use

```bash
python3 main.py 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2
```

```
CACHE MISS
address : 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2
type    : contract
bytecode: 3124 bytes
metadata: {'bzzr0': True}
```

A contract with a readable solc version:

```bash
python3 main.py 0x1F98431c8aD98523631AE4a59f267346ea31F984
```

```
address : 0x1F98431c8aD98523631AE4a59f267346ea31F984
type    : contract
bytecode: 24535 bytes
metadata: {'solc': '0.7.6'}
```

Add `--no-metadata` to skip the metadata parser.

## Tests

The tests are offline — they use synthetic bytecode and need no RPC key.

```bash
python3 -m unittest discover -s tests -v
```

## Layout

| File | Purpose |
|---|---|
| `address.py` | Validate `0x`-prefixed addresses |
| `rpc.py` | Minimal JSON-RPC client over `requests` |
| `contract.py` | Fetch bytecode, classify the address, cache results |
| `metadata.py` | Decode the CBOR metadata trailer |
| `main.py` | CLI entry point |
| `tests/` | Offline unit tests |

## License

MIT — see [LICENSE](LICENSE).
